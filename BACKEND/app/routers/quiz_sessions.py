import json
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.deps import get_current_user
from app.models.course import Course
from app.models.question import Question
from app.models.quiz_answer import QuizAnswer
from app.models.quiz_attempt import QuizAttempt
from app.models.user import User
from app.redis_client import redis_client
from app.schemas.attempt import AnswerResultOut, AttemptResultOut
from app.schemas.quiz_session import (
    QuizAnswerIn,
    QuizSessionOut,
    QuizSessionStartIn,
    QuizSessionStateOut,
)
from app.schemas.question import QuestionPublic

router = APIRouter(prefix="/api/quiz/sessions", tags=["quiz-sessions"])

REDIS_KEY_PREFIX = "quiz_session:"


def _redis_key(session_id: str) -> str:
    return f"{REDIS_KEY_PREFIX}{session_id}"


def _load_session(session_id: str, current_user: User) -> dict:
    raw = redis_client.get(_redis_key(session_id))
    if raw is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sesi kuis tidak ditemukan atau sudah kedaluwarsa")

    data = json.loads(raw)
    if data["user_id"] != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Sesi ini bukan milik Anda")

    return data


def _save_session(session_id: str, data: dict) -> None:
    redis_client.set(_redis_key(session_id), json.dumps(data), ex=settings.quiz_session_ttl_seconds)


@router.post("", response_model=QuizSessionOut, status_code=status.HTTP_201_CREATED)
def start_session(
    payload: QuizSessionStartIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    course = db.get(Course, payload.course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

    questions = (
        db.query(Question)
        .filter(Question.course_id == payload.course_id)
        .order_by(Question.order)
        .all()
    )
    if not questions:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course has no questions")

    session_id = uuid.uuid4().hex
    data = {
        "user_id": current_user.id,
        "course_id": course.id,
        "question_ids": [q.id for q in questions],
        "answers": {},
        "started_at": datetime.now(timezone.utc).isoformat(),
    }
    _save_session(session_id, data)

    return QuizSessionOut(
        session_id=session_id,
        course_id=course.id,
        questions=[QuestionPublic.model_validate(q) for q in questions],
        expires_in_seconds=settings.quiz_session_ttl_seconds,
    )


@router.get("/{session_id}", response_model=QuizSessionStateOut)
def get_session(
    session_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = _load_session(session_id, current_user)
    questions = db.query(Question).filter(Question.id.in_(data["question_ids"])).all()
    questions_by_id = {q.id: q for q in questions}
    ordered = [questions_by_id[qid] for qid in data["question_ids"] if qid in questions_by_id]

    return QuizSessionStateOut(
        session_id=session_id,
        course_id=data["course_id"],
        answers=data["answers"],
        questions=[QuestionPublic.model_validate(q) for q in ordered],
    )


@router.put("/{session_id}/answer", response_model=QuizSessionStateOut)
def save_answer(
    session_id: str,
    payload: QuizAnswerIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = _load_session(session_id, current_user)
    if payload.question_id not in data["question_ids"]:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Question does not belong to this session")

    data["answers"][str(payload.question_id)] = payload.selected_option
    _save_session(session_id, data)

    questions = db.query(Question).filter(Question.id.in_(data["question_ids"])).all()
    questions_by_id = {q.id: q for q in questions}
    ordered = [questions_by_id[qid] for qid in data["question_ids"] if qid in questions_by_id]

    return QuizSessionStateOut(
        session_id=session_id,
        course_id=data["course_id"],
        answers=data["answers"],
        questions=[QuestionPublic.model_validate(q) for q in ordered],
    )


@router.post("/{session_id}/submit", response_model=AttemptResultOut, status_code=status.HTTP_201_CREATED)
def submit_session(
    session_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    data = _load_session(session_id, current_user)

    questions = db.query(Question).filter(Question.id.in_(data["question_ids"])).all()
    questions_by_id = {q.id: q for q in questions}
    answers_by_question = {int(qid): letter for qid, letter in data["answers"].items()}

    correct_count = 0
    quiz_answers: list[QuizAnswer] = []
    for qid in data["question_ids"]:
        question = questions_by_id[qid]
        selected = answers_by_question.get(qid)
        is_correct = selected is not None and selected == question.correct_option
        if is_correct:
            correct_count += 1
        quiz_answers.append(
            QuizAnswer(question_id=question.id, selected_option=selected, is_correct=is_correct)
        )

    total_questions = len(data["question_ids"])
    score = round((correct_count / total_questions) * 100, 2)

    attempt = QuizAttempt(
        user_id=current_user.id,
        course_id=data["course_id"],
        score=score,
        correct_count=correct_count,
        total_questions=total_questions,
        answers=quiz_answers,
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    redis_client.delete(_redis_key(session_id))

    results = []
    for answer in attempt.answers:
        question = questions_by_id[answer.question_id]
        results.append(
            AnswerResultOut(
                question_id=question.id,
                prompt=question.prompt,
                option_a=question.option_a,
                option_b=question.option_b,
                option_c=question.option_c,
                option_d=question.option_d,
                option_e=question.option_e,
                selected_option=answer.selected_option,
                correct_option=question.correct_option,
                is_correct=answer.is_correct,
                explanation=question.explanation,
            )
        )

    return AttemptResultOut(
        attempt_id=attempt.id,
        course_id=attempt.course_id,
        score=attempt.score,
        correct_count=attempt.correct_count,
        total_questions=attempt.total_questions,
        submitted_at=attempt.submitted_at,
        results=results,
    )

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models.course import Course
from app.models.question import Question
from app.models.quiz_answer import QuizAnswer
from app.models.quiz_attempt import QuizAttempt
from app.models.user import User
from app.schemas.attempt import (
    AnswerResultOut,
    AttemptResultOut,
    AttemptSubmitIn,
    AttemptSummaryOut,
)

router = APIRouter(prefix="/api/attempts", tags=["attempts"])


def _build_result(attempt: QuizAttempt, questions_by_id: dict[int, Question]) -> AttemptResultOut:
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


@router.post("", response_model=AttemptResultOut, status_code=status.HTTP_201_CREATED)
def submit_attempt(
    payload: AttemptSubmitIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    course = db.get(Course, payload.course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

    questions = db.query(Question).filter(Question.course_id == payload.course_id).all()
    questions_by_id = {q.id: q for q in questions}
    if not questions_by_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course has no questions")

    answers_by_question = {a.question_id: a.selected_option for a in payload.answers}

    correct_count = 0
    quiz_answers: list[QuizAnswer] = []
    for question in questions:
        selected = answers_by_question.get(question.id)
        is_correct = selected is not None and selected == question.correct_option
        if is_correct:
            correct_count += 1
        quiz_answers.append(
            QuizAnswer(question_id=question.id, selected_option=selected, is_correct=is_correct)
        )

    total_questions = len(questions)
    score = round((correct_count / total_questions) * 100, 2)

    attempt = QuizAttempt(
        user_id=current_user.id,
        course_id=course.id,
        score=score,
        correct_count=correct_count,
        total_questions=total_questions,
        answers=quiz_answers,
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return _build_result(attempt, questions_by_id)


@router.get("", response_model=list[AttemptSummaryOut])
def list_my_attempts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == current_user.id)
        .order_by(QuizAttempt.submitted_at.desc())
        .all()
    )
    return [
        AttemptSummaryOut(
            id=a.id,
            course_id=a.course_id,
            course_title=a.course.title,
            score=a.score,
            correct_count=a.correct_count,
            total_questions=a.total_questions,
            submitted_at=a.submitted_at,
        )
        for a in attempts
    ]


@router.get("/{attempt_id}", response_model=AttemptResultOut)
def get_attempt(
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    attempt = db.get(QuizAttempt, attempt_id)
    if not attempt or attempt.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Attempt not found")

    question_ids = [a.question_id for a in attempt.answers]
    questions = db.query(Question).filter(Question.id.in_(question_ids)).all()
    questions_by_id = {q.id: q for q in questions}

    return _build_result(attempt, questions_by_id)

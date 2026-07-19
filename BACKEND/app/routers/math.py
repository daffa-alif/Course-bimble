from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.math_grade import MathGrade
from app.models.math_topic import MathTopic
from app.schemas.math import (
    BookRefOut,
    MathGradeOut,
    MathProblemOut,
    MathTopicDetailOut,
    MathTopicOut,
)

router = APIRouter(prefix="/api/math", tags=["math"])


@router.get("/grades", response_model=list[MathGradeOut])
def list_grades(db: Session = Depends(get_db)):
    return db.query(MathGrade).order_by(MathGrade.order).all()


@router.get("/grades/{grade_code}/topics", response_model=list[MathTopicOut])
def list_topics(grade_code: str, db: Session = Depends(get_db)):
    grade = db.query(MathGrade).filter(MathGrade.code == grade_code).first()
    if not grade:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Grade not found")

    topics = (
        db.query(MathTopic)
        .filter(MathTopic.grade_id == grade.id)
        .order_by(MathTopic.order)
        .all()
    )
    return [
        MathTopicOut(
            id=t.id,
            grade_id=t.grade_id,
            title=t.title,
            chapter_label=t.chapter_label,
            summary=t.summary,
            formula=t.formula,
            problem_count=len(t.problems),
        )
        for t in topics
    ]


@router.get("/topics/{topic_id}", response_model=MathTopicDetailOut)
def get_topic(topic_id: int, db: Session = Depends(get_db)):
    topic = db.get(MathTopic, topic_id)
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found")

    problems = sorted(topic.problems, key=lambda p: p.order)
    book_ref = (
        BookRefOut(id=topic.book.id, title=topic.book.title, author=topic.book.author, file_url=f"/subjects/{topic.book.file_path}")
        if topic.book
        else None
    )

    return MathTopicDetailOut(
        id=topic.id,
        grade=topic.grade,
        title=topic.title,
        chapter_label=topic.chapter_label,
        summary=topic.summary,
        formula=topic.formula,
        source_excerpt=topic.source_excerpt,
        source_page=topic.source_page,
        book=book_ref,
        problems=[
            MathProblemOut(
                id=p.id,
                prompt=p.prompt,
                solution_steps=p.solution_steps.split("\n"),
                final_answer=p.final_answer,
            )
            for p in problems
        ],
    )

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.course import Course
from app.models.question import Question
from app.models.subject import Subject
from app.schemas.course import CourseDetailOut, CourseOut
from app.schemas.question import QuestionPublic

router = APIRouter(prefix="/api/courses", tags=["courses"])


def _to_course_out(course: Course) -> CourseOut:
    return CourseOut(
        id=course.id,
        subject_id=course.subject_id,
        title=course.title,
        description=course.description,
        question_count=len(course.questions),
    )


@router.get("", response_model=list[CourseOut])
def list_courses(
    level_id: int | None = None,
    subject_id: int | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Course).join(Subject)
    if level_id is not None:
        query = query.filter(Subject.level_id == level_id)
    if subject_id is not None:
        query = query.filter(Course.subject_id == subject_id)
    courses = query.order_by(Course.order).all()
    return [_to_course_out(c) for c in courses]


@router.get("/{course_id}", response_model=CourseDetailOut)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.get(Course, course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

    return CourseDetailOut(
        id=course.id,
        title=course.title,
        description=course.description,
        question_count=len(course.questions),
        subject=course.subject,
        level=course.subject.level,
    )


@router.get("/{course_id}/questions", response_model=list[QuestionPublic])
def get_course_questions(course_id: int, db: Session = Depends(get_db)):
    course = db.get(Course, course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

    questions = (
        db.query(Question)
        .filter(Question.course_id == course_id)
        .order_by(Question.order)
        .all()
    )
    return questions

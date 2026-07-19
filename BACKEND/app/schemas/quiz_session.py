from pydantic import BaseModel, Field

from app.schemas.question import QuestionPublic


class QuizSessionStartIn(BaseModel):
    course_id: int


class QuizSessionOut(BaseModel):
    session_id: str
    course_id: int
    questions: list[QuestionPublic]
    expires_in_seconds: int


class QuizAnswerIn(BaseModel):
    question_id: int
    selected_option: str | None = Field(default=None, pattern="^[A-E]$")


class QuizSessionStateOut(BaseModel):
    session_id: str
    course_id: int
    answers: dict[str, str | None]
    questions: list[QuestionPublic]

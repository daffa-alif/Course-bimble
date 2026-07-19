from datetime import datetime

from pydantic import BaseModel, Field


class AnswerIn(BaseModel):
    question_id: int
    selected_option: str | None = Field(default=None, pattern="^[A-E]$")


class AttemptSubmitIn(BaseModel):
    course_id: int
    answers: list[AnswerIn]


class AnswerResultOut(BaseModel):
    question_id: int
    prompt: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    option_e: str | None
    selected_option: str | None
    correct_option: str
    is_correct: bool
    explanation: str


class AttemptResultOut(BaseModel):
    attempt_id: int
    course_id: int
    score: float
    correct_count: int
    total_questions: int
    submitted_at: datetime
    results: list[AnswerResultOut]


class AttemptSummaryOut(BaseModel):
    id: int
    course_id: int
    course_title: str
    score: float
    correct_count: int
    total_questions: int
    submitted_at: datetime

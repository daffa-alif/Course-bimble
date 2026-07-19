from pydantic import BaseModel


class MathGradeOut(BaseModel):
    id: int
    code: str
    name: str
    order: int

    model_config = {"from_attributes": True}


class MathTopicOut(BaseModel):
    id: int
    grade_id: int
    title: str
    chapter_label: str
    summary: str
    formula: str
    problem_count: int

    model_config = {"from_attributes": True}


class MathProblemOut(BaseModel):
    id: int
    prompt: str
    solution_steps: list[str]
    final_answer: str


class BookRefOut(BaseModel):
    """Minimal book reference nested inside a topic -- kept here (rather than
    imported from schemas.book) to avoid a circular import, since BookOut
    itself nests MathGradeOut."""

    id: int
    title: str
    author: str
    file_url: str


class MathTopicDetailOut(BaseModel):
    id: int
    grade: MathGradeOut
    title: str
    chapter_label: str
    summary: str
    formula: str
    source_excerpt: str
    source_page: str
    book: BookRefOut | None
    problems: list[MathProblemOut]

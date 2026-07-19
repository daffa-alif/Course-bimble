from pydantic import BaseModel

from app.schemas.math import MathGradeOut


class BookOut(BaseModel):
    id: int
    code: str
    subject_code: str
    grade: MathGradeOut | None
    title: str
    author: str
    description: str
    book_type: str
    file_url: str
    file_size_mb: float
    is_installed: bool

    model_config = {"from_attributes": True}


class BookInstallOut(BaseModel):
    installed: bool

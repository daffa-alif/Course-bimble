from pydantic import BaseModel

from app.schemas.level import LevelOut
from app.schemas.subject import SubjectOut


class CourseOut(BaseModel):
    id: int
    subject_id: int
    title: str
    description: str
    question_count: int

    model_config = {"from_attributes": True}


class CourseDetailOut(BaseModel):
    id: int
    title: str
    description: str
    question_count: int
    subject: SubjectOut
    level: LevelOut

    model_config = {"from_attributes": True}

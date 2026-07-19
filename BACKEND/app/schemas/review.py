from datetime import datetime

from pydantic import BaseModel, Field


class ReviewOut(BaseModel):
    id: int
    course_id: int
    author_name: str
    rating: int
    comment: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ReviewCreateIn(BaseModel):
    rating: int = Field(ge=1, le=5)
    comment: str = Field(min_length=1, max_length=2000)

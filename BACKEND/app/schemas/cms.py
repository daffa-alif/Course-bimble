from datetime import datetime

from pydantic import BaseModel, Field


class ContentItemOut(BaseModel):
    id: int
    title: str
    description: str
    content_type: str
    video_path: str
    thumbnail_url: str
    is_published: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class ContentItemCreateIn(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str = ""
    content_type: str = "video"
    video_path: str = ""
    thumbnail_url: str = ""
    is_published: bool = True

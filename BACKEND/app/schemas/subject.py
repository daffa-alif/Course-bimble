from pydantic import BaseModel


class SubjectOut(BaseModel):
    id: int
    level_id: int
    code: str
    name: str
    description: str

    model_config = {"from_attributes": True}

from pydantic import BaseModel


class LevelOut(BaseModel):
    id: int
    code: str
    name: str
    description: str
    order: int

    model_config = {"from_attributes": True}

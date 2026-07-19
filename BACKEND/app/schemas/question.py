from pydantic import BaseModel


class QuestionPublic(BaseModel):
    """Question shape sent to clients BEFORE grading — never includes the answer key."""

    id: int
    prompt: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    option_e: str | None

    model_config = {"from_attributes": True}

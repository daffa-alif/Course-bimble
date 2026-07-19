from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class MathProblem(Base):
    __tablename__ = "math_problems"

    id: Mapped[int] = mapped_column(primary_key=True)
    topic_id: Mapped[int] = mapped_column(ForeignKey("math_topics.id"), nullable=False)
    prompt: Mapped[str] = mapped_column(Text, nullable=False)
    solution_steps: Mapped[str] = mapped_column(Text, nullable=False)
    """Newline-separated step-by-step working (\"cara pengerjaan\"), split into a list at the API layer."""
    final_answer: Mapped[str] = mapped_column(String(500), nullable=False)
    order: Mapped[int] = mapped_column(Integer, default=0)

    topic: Mapped["MathTopic"] = relationship(back_populates="problems")

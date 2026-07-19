from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class MathTopic(Base):
    __tablename__ = "math_topics"

    id: Mapped[int] = mapped_column(primary_key=True)
    grade_id: Mapped[int] = mapped_column(ForeignKey("math_grades.id"), nullable=False)
    book_id: Mapped[int | None] = mapped_column(ForeignKey("books.id"), nullable=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    chapter_label: Mapped[str] = mapped_column(String(100), nullable=False, default="")
    summary: Mapped[str] = mapped_column(Text, nullable=False, default="")
    formula: Mapped[str] = mapped_column(Text, nullable=False, default="")
    source_excerpt: Mapped[str] = mapped_column(Text, nullable=False, default="")
    """Real paragraph(s) transcribed from the source book's materi (not a summary I wrote)."""
    source_page: Mapped[str] = mapped_column(String(50), nullable=False, default="")
    order: Mapped[int] = mapped_column(Integer, default=0)

    grade: Mapped["MathGrade"] = relationship(back_populates="topics")
    problems: Mapped[list["MathProblem"]] = relationship(back_populates="topic")
    book: Mapped["Book"] = relationship()

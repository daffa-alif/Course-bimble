from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Book(Base):
    """A reference textbook under BACKEND/subjects/<subject>/... that users can
    browse and install into their personal library. `file_path` is relative
    to the subjects/ root (e.g. "Math/Kelas 7/Matematika-BS-KLS-VII.pdf")."""

    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    subject_code: Mapped[str] = mapped_column(String(20), nullable=False, default="MATH")
    grade_id: Mapped[int | None] = mapped_column(ForeignKey("math_grades.id"), nullable=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    author: Mapped[str] = mapped_column(String(255), nullable=False, default="Kemdikbud")
    description: Mapped[str] = mapped_column(Text, nullable=False, default="")
    book_type: Mapped[str] = mapped_column(String(20), nullable=False, default="siswa")
    file_path: Mapped[str] = mapped_column(String(500), nullable=False)
    order: Mapped[int] = mapped_column(Integer, default=0)

    grade: Mapped["MathGrade"] = relationship()

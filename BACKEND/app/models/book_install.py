from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class BookInstall(Base):
    """A user's personal library entry -- installing a book is a bookmark,
    not an access grant; book files are already publicly downloadable."""

    __tablename__ = "book_installs"
    __table_args__ = (UniqueConstraint("user_id", "book_id", name="uq_book_install_user_book"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id"), nullable=False)
    installed_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    user: Mapped["User"] = relationship()
    book: Mapped["Book"] = relationship()

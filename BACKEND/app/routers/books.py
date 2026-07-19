from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user, get_current_user_optional
from app.models.book import Book
from app.models.book_install import BookInstall
from app.models.user import User
from app.schemas.book import BookInstallOut, BookOut

router = APIRouter(prefix="/api/books", tags=["books"])

SUBJECTS_DIR = Path(__file__).resolve().parent.parent.parent / "subjects"


def _to_book_out(book: Book, installed_book_ids: set[int]) -> BookOut:
    full_path = SUBJECTS_DIR / book.file_path
    size_mb = round(full_path.stat().st_size / (1024 * 1024), 1) if full_path.exists() else 0.0

    return BookOut(
        id=book.id,
        code=book.code,
        subject_code=book.subject_code,
        grade=book.grade,
        title=book.title,
        author=book.author,
        description=book.description,
        book_type=book.book_type,
        file_url=f"/subjects/{book.file_path}",
        file_size_mb=size_mb,
        is_installed=book.id in installed_book_ids,
    )


def _installed_ids(db: Session, user: User | None) -> set[int]:
    if not user:
        return set()
    rows = db.query(BookInstall.book_id).filter(BookInstall.user_id == user.id).all()
    return {r[0] for r in rows}


@router.get("", response_model=list[BookOut])
def list_books(
    grade_id: int | None = None,
    subject_code: str | None = None,
    db: Session = Depends(get_db),
    current_user: User | None = Depends(get_current_user_optional),
):
    query = db.query(Book)
    if grade_id is not None:
        query = query.filter(Book.grade_id == grade_id)
    if subject_code is not None:
        query = query.filter(Book.subject_code == subject_code)

    books = query.order_by(Book.order).all()
    installed = _installed_ids(db, current_user)
    return [_to_book_out(b, installed) for b in books]


@router.get("/installed", response_model=list[BookOut])
def list_installed_books(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    rows = (
        db.query(Book)
        .join(BookInstall, BookInstall.book_id == Book.id)
        .filter(BookInstall.user_id == current_user.id)
        .order_by(BookInstall.installed_at.desc())
        .all()
    )
    installed = _installed_ids(db, current_user)
    return [_to_book_out(b, installed) for b in rows]


@router.get("/{book_id}", response_model=BookOut)
def get_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User | None = Depends(get_current_user_optional),
):
    book = db.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return _to_book_out(book, _installed_ids(db, current_user))


@router.post("/{book_id}/install", response_model=BookInstallOut)
def install_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    book = db.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

    existing = (
        db.query(BookInstall)
        .filter(BookInstall.user_id == current_user.id, BookInstall.book_id == book_id)
        .first()
    )
    if not existing:
        db.add(BookInstall(user_id=current_user.id, book_id=book_id))
        db.commit()

    return BookInstallOut(installed=True)


@router.delete("/{book_id}/install", response_model=BookInstallOut)
def uninstall_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db.query(BookInstall).filter(
        BookInstall.user_id == current_user.id, BookInstall.book_id == book_id
    ).delete()
    db.commit()
    return BookInstallOut(installed=False)

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.subject import Subject
from app.schemas.subject import SubjectOut

router = APIRouter(prefix="/api/subjects", tags=["subjects"])


@router.get("", response_model=list[SubjectOut])
def list_subjects(level_id: int | None = None, db: Session = Depends(get_db)):
    query = db.query(Subject)
    if level_id is not None:
        query = query.filter(Subject.level_id == level_id)
    return query.order_by(Subject.order).all()

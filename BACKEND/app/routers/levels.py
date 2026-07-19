from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.education_level import EducationLevel
from app.schemas.level import LevelOut

router = APIRouter(prefix="/api/levels", tags=["levels"])


@router.get("", response_model=list[LevelOut])
def list_levels(db: Session = Depends(get_db)):
    return db.query(EducationLevel).order_by(EducationLevel.order).all()

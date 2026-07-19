from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models.user import User
from app.schemas.account import CheckoutIn
from app.schemas.auth import UserOut

router = APIRouter(prefix="/api/account", tags=["account"])


@router.post("/upgrade-plus", response_model=UserOut)
def upgrade_plus(
    payload: CheckoutIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    current_user.is_plus = True
    db.commit()
    db.refresh(current_user)
    return current_user


@router.post("/downgrade-plus", response_model=UserOut)
def downgrade_plus(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    current_user.is_plus = False
    db.commit()
    db.refresh(current_user)
    return current_user

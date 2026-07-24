from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_admin, get_current_user
from app.models.content_item import ContentItem
from app.models.user import User
from app.schemas.cms import ContentItemCreateIn, ContentItemOut

router = APIRouter(prefix="/api/cms/content", tags=["cms"])


@router.get("", response_model=list[ContentItemOut])
def list_content(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return (
        db.query(ContentItem)
        .filter(ContentItem.is_published.is_(True))
        .order_by(ContentItem.created_at.desc())
        .all()
    )


@router.post("", response_model=ContentItemOut, status_code=status.HTTP_201_CREATED)
def create_content(
    payload: ContentItemCreateIn,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin),
):
    item = ContentItem(**payload.model_dump(), created_by_id=admin.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{content_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_content(
    content_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin),
):
    item = db.get(ContentItem, content_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Content not found")
    db.delete(item)
    db.commit()

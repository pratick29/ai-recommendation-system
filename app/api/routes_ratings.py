from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.rating_schema import RatingCreate
from app.services.rating_service import create_rating
from app.db.database import get_db

router = APIRouter()


@router.post("/")
def add_rating(rating: RatingCreate, db: Session = Depends(get_db)):

    new_rating = create_rating(db, rating)

    return {
        "id": new_rating.id,
        "user_id": new_rating.user_id,
        "item_id": new_rating.item_id,
        "rating": new_rating.rating
    }
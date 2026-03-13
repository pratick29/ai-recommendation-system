from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.rating import Rating
from app.models.user import User
from app.models.item import Item
from app.schemas.rating_schema import RatingCreate


def create_rating(db: Session, rating: RatingCreate):

    user = db.query(User).filter(User.id == rating.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    item = db.query(Item).filter(Item.id == rating.item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    db_rating = Rating(
        user_id=rating.user_id,
        item_id=rating.item_id,
        rating=rating.rating
    )

    db.add(db_rating)
    db.commit()
    db.refresh(db_rating)

    return db_rating
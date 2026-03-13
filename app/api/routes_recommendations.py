from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.ml.recommender import get_recommendations

router = APIRouter()


@router.get("/{user_id}")
def recommend(user_id: int, db: Session = Depends(get_db)):

    recommendations = get_recommendations(user_id, db)

    return {
        "user_id": user_id,
        "recommended_items": recommendations
    }
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.user_schema import UserCreate
from app.services.user_service import create_user
from app.db.database import get_db

router = APIRouter()


@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    new_user = create_user(db, user)

    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email
    }
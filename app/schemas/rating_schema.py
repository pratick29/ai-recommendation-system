from pydantic import BaseModel


class RatingCreate(BaseModel):
    user_id: int
    item_id: int
    rating: int
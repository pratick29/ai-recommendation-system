import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy.orm import Session
from app.models.rating import Rating


def get_recommendations(user_id: int, db: Session):

    ratings = db.query(Rating).all()

    if not ratings:
        return []

    data = [{
        "user_id": r.user_id,
        "item_id": r.item_id,
        "rating": r.rating
    } for r in ratings]

    df = pd.DataFrame(data)

    user_item_matrix = df.pivot_table(
        index="user_id",
        columns="item_id",
        values="rating"
    ).fillna(0)

    similarity = cosine_similarity(user_item_matrix)

    similarity_df = pd.DataFrame(
        similarity,
        index=user_item_matrix.index,
        columns=user_item_matrix.index
    )

    similar_users = similarity_df[user_id].sort_values(ascending=False)[1:3]

    recommended_items = []

    for similar_user in similar_users.index:
        items = df[df["user_id"] == similar_user]["item_id"].tolist()
        recommended_items.extend(items)

    user_items = df[df["user_id"] == user_id]["item_id"].tolist()

    recommendations = list(set(recommended_items) - set(user_items))

    return recommendations
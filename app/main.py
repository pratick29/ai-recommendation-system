from fastapi import FastAPI
from app.db.database import engine, Base
from app.api import routes_users, routes_ratings, routes_recommendations
from app.models import user, item, rating
app = FastAPI(
    title="AI Recommendation System",
    version="1.0"
)

Base.metadata.create_all(bind=engine)


app.include_router(routes_users.router, prefix="/users")
app.include_router(routes_ratings.router, prefix="/ratings")
app.include_router(routes_recommendations.router, prefix="/recommendations")

@app.get("/")
def root():
    return {"message": "Recommendation System API running"}
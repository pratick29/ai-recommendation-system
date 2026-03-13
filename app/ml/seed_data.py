import random
from faker import Faker
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.models.user import User
from app.models.item import Item
from app.models.rating import Rating

fake = Faker()


def seed_users(db: Session, n=100):
    users = []
    for _ in range(n):
        user = User(
            username=fake.user_name(),
            email=fake.email()
        )
        users.append(user)

    db.add_all(users)
    db.commit()


def seed_items(db: Session, n=200):
    items = []
    for i in range(n):
        item = Item(
            name=f"Movie {i+1}"
        )
        items.append(item)

    db.add_all(items)
    db.commit()


def seed_ratings(db: Session, n=2000):

    users = db.query(User).all()
    items = db.query(Item).all()

    ratings = []

    for _ in range(n):
        rating = Rating(
            user_id=random.choice(users).id,
            item_id=random.choice(items).id,
            rating=random.randint(1, 5)
        )
        ratings.append(rating)

    db.add_all(ratings)
    db.commit()


def run_seed():

    db = SessionLocal()

    print("Seeding users...")
    seed_users(db)

    print("Seeding items...")
    seed_items(db)

    print("Seeding ratings...")
    seed_ratings(db)

    db.close()

    print("Database seeded successfully!")


if __name__ == "__main__":
    run_seed()
# AI Recommendation System

Production-style AI recommendation system built with FastAPI and PostgreSQL.

## Features

- User signup
- Item catalog
- Rating system
- Collaborative filtering recommendations
- PostgreSQL database
- Docker deployment

## Tech Stack

Backend: FastAPI  
Database: PostgreSQL  
ML: Scikit-learn collaborative filtering  
Containerization: Docker  

## Architecture

User → FastAPI → SQLAlchemy → PostgreSQL → ML Recommender

## Running the Project

### Install dependencies

pip install -r requirements.txt

### Start server

uvicorn app.main:app --reload

### Open API docs

http://127.0.0.1:8000/docs

## Docker

docker-compose up --build

## Dataset Seeder

python -m app.ml.seed_data

## Example API Flow

1. Create user
2. Create items
3. Add ratings
4. Get recommendations

GET /recommendations/{user_id}
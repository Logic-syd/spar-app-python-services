# main.py
from fastapi import FastAPI
from api import health_check # <- 确保是这样

app = FastAPI(
    title="Sparfuchs AI & Scraper Service",
    description="This service handles all the scraping and AI-related tasks.",
    version="0.1.0",
)

app.include_router(health_check.router, tags=["System"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Sparfuchs AI & Scraper Service!"}
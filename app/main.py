import logging
from dotenv import load_dotenv
from fastapi import FastAPI
from app.routes.issue_routes import router as issue_router

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

app = FastAPI(title="Claude Day 1 Issue Analyzer")

app.include_router(issue_router)

@app.get("/")
def health_check():
    return {"status": "running"}

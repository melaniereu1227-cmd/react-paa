import json
from fastapi import APIRouter
from app.core.config import QUIZ_FILE

router = APIRouter(prefix="/quiz-questions", tags=["quiz"])

@router.get("/")
def get_quiz_questions():
    with open(QUIZ_FILE, encoding="utf-8") as f:
        return json.load(f)
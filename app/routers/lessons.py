import json
from fastapi import APIRouter
from app.core.config import LESSONS_FILE

router = APIRouter(prefix="/lessons", tags=["lessons"])

@router.get("/")
def get_lessons():
    with open(LESSONS_FILE, encoding="utf-8") as f:
        return json.load(f)
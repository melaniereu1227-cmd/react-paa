from fastapi import APIRouter, HTTPException

from app.core.config import LESSONS_FILE
from app.models.lessons import Lesson
from app.services.file_service import read_json

router = APIRouter(prefix="/lessons", tags=["lessons"])

@router.get("/", response_model=list[Lesson])
def get_lessons():
    return read_json(LESSONS_FILE)

@router.get("/{lesson_id}", response_model=Lesson)
def get_lesson(lesson_id: str):
    lessons = read_json(LESSONS_FILE)
    lesson = next((lesson for lesson in lessons if lesson["id"] == lesson_id), None)

    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")

    return lesson
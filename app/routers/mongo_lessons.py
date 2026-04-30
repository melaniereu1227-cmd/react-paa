from fastapi import APIRouter
from app.core.database import db

router = APIRouter(prefix="/mongo/lessons", tags=["mongo"])

@router.get("/")
async def get_lessons():
    lessons = []
    async for lesson in db.lessons.find({}, {"_id": 0}):
        lessons.append(lesson)
    return lessons

from fastapi import APIRouter

from app.core.config import PROGRESS_FILE
from app.models.progress import Progress
from app.services.file_service import read_json, write_json

router = APIRouter(prefix="/progress", tags=["progress"])

@router.get("/", response_model=Progress)
def get_progress():
    return read_json(PROGRESS_FILE)

@router.post("/", response_model=Progress)
def save_progress(progress: Progress):
    data = progress.model_dump()
    write_json(PROGRESS_FILE, data)
    return data

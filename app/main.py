from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import FRONTEND_ORIGIN
from app.routers import lessons, quiz, progress, mongo_lessons

app = FastAPI(title="ReactQuest API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(lessons.router)
app.include_router(quiz.router)
app.include_router(progress.router)
app.include_router(mongo_lessons.router)

@app.get("/")
def read_root():
    return {"message": "ReactQuest API is running"}

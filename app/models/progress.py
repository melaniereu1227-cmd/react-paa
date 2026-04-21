from pydantic import BaseModel

class Progress(BaseModel):
    score: int
    answeredCount: int
    currentQuestionIndex: int
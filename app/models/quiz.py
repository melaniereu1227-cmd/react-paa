from pydantic import BaseModel, Field

class AnswerOption(BaseModel):
    id: str
    text: str
    isCorrect: bool = Field(default=False)

class QuizQuestion(BaseModel):
    id: str
    question: str
    answers: list[AnswerOption]
    explanation: str
from pydantic import BaseModel, Field
from typing import List, Optional, Any

class SessionCreateResponse(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    ability: float
    questions_answered: List[str]
    score: int
    completed: bool

class AnswerSubmitRequest(BaseModel):
    session_id: str
    question_id: str
    answer: str

class AnswerSubmitResponse(BaseModel):
    correct: bool
    new_ability: float

class StudyPlanRequest(BaseModel):
    session_id: str

class StudyPlanResponse(BaseModel):
    plan: str

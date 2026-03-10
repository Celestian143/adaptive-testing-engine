from fastapi import APIRouter, HTTPException
from app.database import sessions_collection
from app.services.adaptive_engine import get_next_question
from app.models.question import QuestionResponse
from bson import ObjectId

router = APIRouter()

@router.get("/next-question/{session_id}", response_model=QuestionResponse)
def next_question(session_id: str):
    try:
        obj_id = ObjectId(session_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid session ID format")

    session = sessions_collection.find_one({"_id": obj_id})
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    if session.get("completed"):
        raise HTTPException(status_code=400, detail="Session is completed")

    ability = session.get("ability", 0.5)

    question = get_next_question(ability, session.get("questions_answered", []))
    if not question:
        raise HTTPException(status_code=404, detail="No more questions available")

    # Save the current question in the session so submit_answer can verify it
    sessions_collection.update_one(
        {"_id": obj_id},
        {"$set": {"current_question": question}}
    )

    question["id"] = question["_id"]
    return question
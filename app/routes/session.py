from fastapi import APIRouter, HTTPException
from app.database import sessions_collection
from app.utils.irt import update_ability
from app.services.ai_plan import generate_study_plan
from app.models.session import SessionCreateResponse, AnswerSubmitRequest, AnswerSubmitResponse, StudyPlanRequest
from bson import ObjectId
import uuid

router = APIRouter()

@router.post("/start-session", response_model=SessionCreateResponse)
def start_session():

    session = {
        "user_id": str(uuid.uuid4()),
        "ability": 0.5,
        "questions_answered": [],
        "score": 0,
        "completed": False,
        "missed_topics": []
    }

    result = sessions_collection.insert_one(session)
    session["_id"] = str(result.inserted_id)

    return session

@router.post("/submit-answer", response_model=AnswerSubmitResponse)
def submit_answer(request: AnswerSubmitRequest):
    try:
        obj_id = ObjectId(request.session_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid session ID")

    session = sessions_collection.find_one({"_id": obj_id})
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
        
    if session.get("completed"):
        raise HTTPException(status_code=400, detail="Session already completed")

    question = session.get("current_question")
    if not question:
        raise HTTPException(status_code=400, detail="No current question in session")

    if str(question.get("_id")) != request.question_id:
        raise HTTPException(status_code=400, detail="Submitted question_id does not match the current question")


    correct = request.answer == question["correct_answer"]

    new_theta = update_ability(
        session["ability"],
        question["difficulty"],
        correct
    )

    update_doc = {
        "$set": {
            "ability": new_theta,
            "current_question": None
        },
        "$push": {
            "questions_answered": str(question["_id"])
        }
    }

    if correct:
        update_doc["$inc"] = {"score": 1}
    else:
        update_doc["$push"]["missed_topics"] = question.get("topic", "General")

    sessions_collection.update_one(
        {"_id": obj_id},
        update_doc
    )

    return {"correct": correct, "new_ability": new_theta}

@router.post("/generate-study-plan")
def submit_generate_study_plan(request: StudyPlanRequest):
    try:
        obj_id = ObjectId(request.session_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid session ID")

    session = sessions_collection.find_one({"_id": obj_id})
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    missed = list(set(session.get("missed_topics", [])))
    ability = session.get("ability", 0.5)

    data = {
        "topics": ", ".join(missed) if missed else "None",
        "ability": ability,
        "correct_answers": session.get("score", 0)
    }

    plan = generate_study_plan(data)

    sessions_collection.update_one(
        {"_id": obj_id},
        {"$set": {"completed": True}}
    )

    return {"study_plan": plan}

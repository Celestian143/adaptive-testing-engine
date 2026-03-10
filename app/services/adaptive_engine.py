from app.database import questions_collection
from bson import ObjectId

def get_next_question(ability: float, answered_ids: list):
    # Convert string IDs back to ObjectId
    answered_obj_ids = [ObjectId(qid) for qid in answered_ids]

    # Find a question with difficulty closest to the user's ability which hasn't been answered yet
    # Try an exact match +/- 0.1 first
    filter_query = {
        "_id": {"$nin": answered_obj_ids},
        "difficulty": {"$gte": ability - 0.2, "$lte": ability + 0.2}
    }
    
    question = questions_collection.find_one(filter_query)

    # fallback to any available question if none found in that range
    if not question:
        question = questions_collection.find_one({"_id": {"$nin": answered_obj_ids}})

    if question:
        question["_id"] = str(question["_id"])

    return question
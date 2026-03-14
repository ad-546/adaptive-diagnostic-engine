from fastapi import APIRouter
from bson import ObjectId
from .database import questions_collection, sessions_collection
from .adaptive import update_ability, choose_question
from .ai_plan import generate_plan
router = APIRouter()


@router.post("/start-session")
def start_session():

    session = {
        "ability_score": 0.5,
        "questions_answered": [],
        "topics_wrong": []
    }

    result = sessions_collection.insert_one(session)

    questions = list(questions_collection.find())

    first_question = choose_question(0.5, questions)
    first_question["_id"] = str(first_question["_id"])
    del first_question["correct_answer"]

    return {
        "session_id": str(result.inserted_id),
        "question": first_question
    }


@router.post("/submit-answer")
def submit_answer(session_id: str, question_id: str, answer: str):

    session = sessions_collection.find_one(
        {"_id": ObjectId(session_id)}
    )

    question = questions_collection.find_one(
        {"_id": ObjectId(question_id)}
    )

    correct = answer == question["correct_answer"]

    new_ability = update_ability(
        session["ability_score"],
        correct
    )

    if not correct:
        session["topics_wrong"].append(question["topic"])

    session["questions_answered"].append(question_id)

    sessions_collection.update_one(
        {"_id": ObjectId(session_id)},
        {"$set": {
            "ability_score": new_ability,
            "topics_wrong": session["topics_wrong"],
            "questions_answered": session["questions_answered"]
        }}
    )
    if len(session["questions_answered"]) >= 10:

     plan = generate_plan(session["topics_wrong"], new_ability)

     return {
        "message": "Test completed",
        "ability": new_ability,
        "study_plan": plan
     }

    questions = list(questions_collection.find())

    next_question = choose_question(new_ability, questions)
    next_question["_id"] = str(next_question["_id"])

    return {
        "correct": correct,
        "ability": new_ability,
        "next_question": next_question
    }
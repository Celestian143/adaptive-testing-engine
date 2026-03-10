import math
from typing import List, Dict, Optional

def update_ability(current_theta: float, question_difficulty: float, is_correct: bool, learning_rate: float = 0.1) -> float:
    # P(θ) = 1 / (1 + e^-(θ - b))
    probability = 1.0 / (1.0 + math.exp(-(current_theta - question_difficulty)))
    
    if is_correct:
        new_theta = current_theta + learning_rate * (1.0 - probability)
    else:
        new_theta = current_theta - learning_rate * probability
        
    return max(0.1, min(new_theta, 1.0))

def select_next_question(ability: float, question_bank: List[Dict], answered_ids: List[str]) -> Optional[Dict]:
    available_questions = [q for q in question_bank if q.get("id") not in answered_ids]
    
    if not available_questions:
        return None
        
    available_questions.sort(key=lambda q: abs(q["difficulty"] - ability))
    return available_questions[0]

# --- Testing the implementation ---
if __name__ == "__main__":
    questions = [
        {"id": "q1", "difficulty": 0.2, "question": "2 + 2 = ?"},
        {"id": "q2", "difficulty": 0.5, "question": "Solve for x: 3x - 4 = 11"},
        {"id": "q3", "difficulty": 0.8, "question": "Probability of sum 7 with 2 dice?"}
    ]

    answered = []
    student_ability = 0.5

    print("--- Initial State ---")
    print(f"Student Ability: {student_ability:.3f}")

    print("\n--- Question 1 ---")
    current_question = select_next_question(student_ability, questions, answered)
    print(f"Selected Question: {current_question['id']} | Difficulty: {current_question['difficulty']}")

    correct = False
    print(f"Student Answers: {'Correct' if correct else 'Incorrect'}")

    answered.append(current_question["id"])
    student_ability = update_ability(student_ability, current_question["difficulty"], correct)
    print(f"New Ability Score: {student_ability:.3f}")

    print("\n--- Question 2 ---")
    next_question = select_next_question(student_ability, questions, answered)
    print(f"Selected Question: {next_question['id']} | Difficulty: {next_question['difficulty']}")

    correct = True
    print(f"Student Answers: {'Correct' if correct else 'Incorrect'}")
    
    answered.append(next_question["id"])
    student_ability = update_ability(student_ability, next_question["difficulty"], correct)
    print(f"New Ability Score: {student_ability:.3f}")

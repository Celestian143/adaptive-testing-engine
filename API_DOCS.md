# API Documentation: Adaptive Testing Engine

Base URL: `http://localhost:8000` (or your deployed domain)

This document provides detailed usage information for the API endpoints that power the 1-Dimensional IRT Computerized Adaptive Testing system.

---

## 1. Start a Testing Session

Initializes a brand-new testing session. The user starts with a baseline ability score (`θ = 0.5`). 

**Endpoint:** `POST /start-session`

### Request Example
*No request body required.*
```http
POST /start-session
Content-Type: application/json
```

### Response Example
```json
{
  "_id": "65e8a211c4d77b4d1a2f3e99",
  "user_id": "8f2a4b81-3c7d-4b92-81e5-7c3d1f8a9b2c",
  "ability": 0.5,
  "questions_answered": [],
  "score": 0,
  "completed": false
}
```

---

## 2. Get Next Adaptive Question

Retrieves the most optimal unanswered question from the database. The engine dynamically searches for a question whose difficulty uniquely matches the user's current estimated ability score.

**Endpoint:** `GET /next-question/{session_id}`

### Request Example
```http
GET /next-question/65e8a211c4d77b4d1a2f3e99
```

### Response Example
```json
{
  "id": "65e8a1b2c9e77b4d1a2f3e4c",
  "question": "If 3x - 4 = 11, what is the value of x^2?",
  "options": [
    "9",
    "16",
    "25",
    "36"
  ],
  "difficulty": 0.5,
  "topic": "Algebra",
  "tags": [
    "quant",
    "linear-equations"
  ]
}
```
*Note: This query automatically updates the tracked `current_question` in the database for validation.*

---

## 3. Submit an Answer

Verifies the user's answer against the active session's tracked `current_question`. Recalculates the user's exact ability score (`θ`) and overall test score using the IRT algorithm, and marks the question as answered.

**Endpoint:** `POST /submit-answer`

### Request Example
```json
{
  "session_id": "65e8a211c4d77b4d1a2f3e99",
  "question_id": "65e8a1b2c9e77b4d1a2f3e4c",
  "answer": "25"
}
```

### Response Example
```json
{
  "correct": true,
  "new_ability": 0.55
}
```
*If `correct` is `false`, the question's `topic` is logged internally under `missed_topics` for study plan generation, and `new_ability` drops.*

---

## 4. Generate AI Study Plan

Gracefully terminates the testing session (`completed: true`) and bundles the user's performance telemetry. This data is shipped to the OpenAI backend, generating a specialized 3-step action plan designed strictly around the subject matter they failed.

**Endpoint:** `POST /generate-study-plan`

### Request Example
```json
{
  "session_id": "65e8a211c4d77b4d1a2f3e99"
}
```

### Response Example
```json
{
  "study_plan": "1. Review Algebra fundamentals, particularly linear equations and exponents, as this was a primary area of difficulty.\n2. Practice 15-20 targeted equations evaluating absolute values to improve accuracy and speed.\n3. Complete a 10-question mixed quantitative quiz to solidify the mathematical concepts before moving forward."
}
```

# AI-Driven Adaptive Diagnostic Engine

## 1. Project Overview

The **AI-Driven Adaptive Diagnostic Engine** is a robust backend prototype designed to deliver pinpoint computerized educational testing. The system dynamically adjusts the difficulty of each successive question based on real-time student performance, ensuring a highly accurate estimation of the user's proficiency while reducing test fatigue.

Following the completion of an adaptive session, the engine leverages generative AI (OpenAI) to analyze the student's telemetry—calculating their final proficiency score, the number of correct answers, and specifically evaluating missed topics—to instantly assemble a highly targeted and actionable 3-step study plan.

## 2. System Architecture

Built on a modern micro-backend architecture ensuring crisp separation of concerns and high scalability:

- **Framework:** FastAPI (Python) for asynchronous, type-safe API routing.
- **Database:** MongoDB (Atlas-compatible) operating as the persistence layer for question banks and user session telemetry.
- **Validation:** Pydantic models extensively define inbound and outbound schemas (`/models`).
- **Domain Logic:** 
  - `routes/`: Expresses HTTP endpoints.
  - `services/`: Encapsulates business capabilities (Adaptive Question Parsing, OpenAI generation).
  - `utils/`: Hosts pure functional logic like Item Response Theory calculations.

## 3. Adaptive Testing Algorithm Explanation

The core adaptation logic is powered by a simplified **1-Dimensional Item Response Theory (IRT)** logistic model:

`P(θ) = 1 / (1 + e^-(θ - b))`

- `P(θ)`: The calculated probability of a correct response.
- `θ (Theta)`: The student's estimated current ability score.
- `b`: The inherent difficulty of the testing question.

**Behavior Checklist:**
- Every user starts with baseline `θ = 0.5`.
- **Correct Responses:** The user's `θ` increases. The degree of increase is proportional to the unlikelihood of answering correctly (i.e., answering a much harder question yields a larger boost).
- **Incorrect Responses:** The user's `θ` decreases proportionally to their expectation of getting it right.
- The Adaptive Service constantly queries MongoDB for the next unanswered question whose difficulty `b` most closely maps to the student's dynamic ability `θ` (bound between `0.1` and `1.0`).

## 4. MongoDB Schema Design

The non-relational database employs precise indices to provide immediate read queries during testing loops.

### `questions` Collection
Stores the adaptive test bank.
```json
{
  "_id": "ObjectId('65e8a1b2c...')",
  "question": "If 3x - 4 = 11, what is the value of x^2?",
  "options": ["9", "16", "25", "36"],
  "correct_answer": "25",
  "difficulty": 0.2, // Between 0.1 and 1.0
  "topic": "Algebra",
  "tags": ["quant", "linear-equations"]
}
```
*Index Strategy:* A single-field Ascending index on `{"difficulty": 1}` enables the algorithm to effortlessly slide up or down the bounding range queries `{"difficulty": {"$gte": ability - 0.2}}` to pluck the next question.

### `sessions` Collection
Maintains real-time user testing state and history.
```json
{
  "_id": "ObjectId('65e8a211c...')",
  "user_id": "usr_73849102",
  "ability": 0.494,
  "score": 4, 
  "questions_answered": ["65e8a1b2c..."], // Tracked to prevent repeating items
  "current_question": {"..."}, // Validated target for the upcoming /submit-answer
  "missed_topics": ["Algebra"], 
  "completed": false
}
```

## 5. API Documentation

Test these easily via interactive Swagger Docs by navigating to `/docs` once the server is alive.

* **`POST /start-session`** 
  * Initializes a user testing payload. Stores initial `ability: 0.5` state. Returns the `session_id`.
* **`GET /next-question/{session_id}`**
  * Parses IRT, selects an appropriate unattempted question. Tags the session with it as the `current_question`.
* **`POST /submit-answer`**
  * **Payload:** `{"session_id": "...", "question_id": "...", "answer": "..."}`
  * Validates the answer, updates the IRT ability score tracking natively, appends points/missed_topics, and nullifies the `current_question` flag.
* **`POST /generate-study-plan`**
  * **Payload:** `{"session_id": "..."}`
  * Seals the session (`completed: true`) and synchronously engages OpenAI using the collected telemetry to produce a 3-step action layout.

## 6. Setup Instructions

1. **Clone & Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. **Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Environment Keys (`.env`):**
   ```env
   MONGO_URI=mongodb://localhost:27017/
   OPENAI_API_KEY=your_api_key_here
   ```
4. **Seed Database:**
   *(Load the system with 20 GRE-style quantitative and verbal questions)*
   ```bash
   python app/seed_data.py
   ```
5. **Launch Application (Server & Browser):**
   *(This starts the backend and automatically opens the visual dashboard)*
   ```bash
   python run.py
   ```

## 7. AI Usage Log

Generative AI (OpenAI API - `gpt-4o-mini`) handles closing analytics. The `/generate-study-plan` service securely builds a structured prompt consisting of the computed `ability` metric (0.1 - 1.0), the integer tally of `correct_answers`, and the `topics_missed` array. System instructions limit output tokens and demand a highly actionable, concise 3-step numbered bullet list format to minimize cognitive load on the student.

## 8. Future Improvements

- **Multidimensional IRT:** Expand ability parameters beyond a 1D scale, allowing the engine to track `θ` for specific subjects natively (e.g., strong in Algebra | weak in Geography).
- **Bayesian Prior Integration:** Introduce pre-test polling allowing initial `θ` placement to begin at intelligent estimations instead of a fixed `0.5` center.
- **Exposure Control Methods:** Implement Sympson-Hetter algorithms to prevent test over-exposure of specific items during synchronous wide-scale testing events.

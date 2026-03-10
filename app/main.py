from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import session, questions

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(session.router)
app.include_router(questions.router)

@app.get("/")
def root():
    return {"message": "Welcome to AI Adaptive Diagnostic Engine API"}
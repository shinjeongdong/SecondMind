from backend.app.services.gemini_service import summarize
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend.app.database import engine
from backend.app.models import Base
from sqlalchemy.orm import Session
from backend.app.database import SessionLocal
from fastapi import Depends
from backend.app.schemas.note import NoteRequest, NoteResponse
from backend.app.services.note_service import (create_note_service, get_notes_service, get_note_by_id_service, delete_note_service)
from typing import List
from backend.app.schemas.question import (
    QuestionRequest,
    QuestionResponse,
)
from backend.app.services.question_service import (
    ask_question_service,
)
from backend.app.chroma import get_all_embeddings

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/test")
def test():

    return get_all_embeddings()

@app.get("/")
def root():
    return {"message":"Welcome"}

@app.get("/hello")
def hello(name: str):
    return {
        "message": f"안녕하세요 {name}님!"
    }

@app.post("/summarize")
def summarize_note(note: NoteRequest): #인자값은 docs에서 request body에 담긴 데이터
    result = summarize(note.content)

    return result

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/notes",response_model = NoteResponse)
def create_note(
    note: NoteRequest,
    db: Session = Depends(get_db),
):
    return create_note_service(
        db=db,
        content=note.content,
    )

@app.get("/notes",response_model = list[NoteResponse])
def create_note(
    db: Session = Depends(get_db),
):
    return get_notes_service(db)


@app.get(
    "/notes/{note_id}",
    response_model=NoteResponse,
)
def get_note(
    note_id: int,
    db: Session = Depends(get_db),
):
    return get_note_by_id_service(
        db=db,
        note_id=note_id,
    )


@app.get(
    "/notes/{note_id}"
)
def get_note(
    note_id: int,
    db: Session = Depends(get_db),
):
    return get_note_by_id_service(
        db=db,
        note_id=note_id,
    )

@app.delete(
    "/notes/{note_id}",
    status_code=204,
)
def delete_note_endpoint(
    note_id: int,
    db: Session = Depends(get_db),
):
    delete_note_service(
        db=db,
        note_id=note_id,
    )

@app.post(
    "/ask",
    response_model=QuestionResponse,
)
def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db),
):
    return ask_question_service(
        db=db,
        question=request.question,
    )
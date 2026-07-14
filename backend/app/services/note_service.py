#왜 만드나?: "유저가 보낸 메모를 1. AI한테 보내서 요약하고, 2. 그 결과를 DB에 저장한다"라는 
# 비즈니스 흐름(시나리오)을 코드로 구현하는 곳입니다.

# 원리: 카운터(main.py)가 넘겨준 메모 알맹이를 받아 먼저 summarize()로 AI 뇌를 거친 뒤, 
# 그 요약본을 들고 다음 단계인 레포지토리로 안전하게 배달합니다.

from fastapi import HTTPException
from sqlalchemy.orm import Session
from backend.app.repositories.note_repository import create_note, get_notes, get_note_by_id, delete_note
from backend.app.services.gemini_service import (
    summarize,
    embed,
)
from backend.app.chroma import add_embedding
from backend.app.utils.text_splitter import chunk_text

def create_note_service(
    db: Session,
    content: str,
):

    # 1. AI 요약
    result = summarize(content)

    # 2. Embedding 생성
    vector = embed(content)

    # 3. SQLite 저장
    note = create_note(
        db=db,
        content=content,
        summary=result.summary,
    )

    # 4. ChromaDB 저장
    chunks = chunk_text(content)

    for index, chunk in enumerate(chunks):
        embedding = embed(chunk)

        add_embedding(
            note_id=note.id,
            chunk_index=index,
            content=chunk,
            summary=result.summary,
            embedding=embedding,
        )

    # 5. 반환
    return note


def get_notes_service(db: Session):
    return get_notes(db)


def get_note_by_id_service(
    db: Session,
    note_id: int,
):
    note = get_note_by_id(
        db=db,
        note_id=note_id,
    )

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found",
        )

    return note

def delete_note_service(
    db: Session,
    note_id: int,
):
    note = get_note_by_id(
        db=db,
        note_id=note_id,
    )

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found",
        )

    delete_note(
        db=db,
        note=note,
    )



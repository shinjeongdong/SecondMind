#다른 건 안 하고 오직 순수하게 DB 파일에 글을 쓰고 지우는 일만 전담함.

#왜 만드나?: 코드가 섞이는 것을 막기 위해, 오직 SQL 데이터베이스를 건드리는 코드만 이 파일에 격리합니다.
# 원리: 서비스가 가져다준 재료들을 엑셀 틀(Note 모델)에 이쁘게 넣고, 
# db.add로 올린 뒤 db.commit으로 하드디스크에 영구 도장을 쾅 찍어버리는 역할을 합니다.

from sqlalchemy.orm import Session

from backend.app.models import Note



def create_note(
    db: Session,
    content: str,
    summary: str,
) -> Note:

    note = Note(
        content=content,
        summary=summary,
    )

    db.add(note)
    db.commit()
    db.refresh(note)

    return note


def get_notes(db: Session) -> list[Note]: 
    return db.query(Note).all()


def get_note_by_id(
    db: Session,
    note_id: int,
):

    return (
        db.query(Note)
        .filter(Note.id == note_id)
        .first()
    )

def delete_note(
    db: Session,
    note: Note,
):
    db.delete(note)
    db.commit()


def get_notes_context(
    db: Session,
):
    return db.query(Note).all()
from sqlalchemy.orm import Session
from backend.app.repositories.note_repository import get_notes_context
from backend.app.services.gemini_service import ask
from backend.app.chroma import search_embeddings
from backend.app.services.gemini_service import embed





# def ask_question_service(
#     db: Session,
#     question: str,
# ):
#     # 1. 모든 메모 조회
#     notes = get_notes_context(db)

#     # 2. Context 생성
#     context = "\n\n".join(
#         note.content
#         for note in notes
#     )

#     # 3. Gemini에게 질문
#     result = ask(
#         question=question,
#         context=context,
#     )

#     return result


def ask_question_service(
    db: Session,
    question: str,
):


    # 질문을 Embedding으로 변환
    query_embedding = embed(question)

    # ChromaDB에서 유사한 문서 검색
    results = search_embeddings(query_embedding)

    # 검색된 문서 추출
    documents = results["documents"][0]
    print(documents)
    # Context 생성
    context = "\n\n".join(documents)
    print(context)

    # 3. Gemini에게 질문
    result = ask(
        question=question,
        context=context,
    )

    return result


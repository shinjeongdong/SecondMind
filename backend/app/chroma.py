import chromadb

client = chromadb.PersistentClient(
    path="backend/chroma_db"
)

collection = client.get_or_create_collection(
    name="notes"
)


# def add_embedding(
#     note_id: int,
#     content: str,
#     summary: str,
#     embedding: list[float],
# ):
#     collection.add(
#         ids=[str(note_id)],       # 고유 바코드 (텍스트 형태여야 해서 str로 변환)
#         documents=[content],       
#         embeddings=[embedding],   # 구글이 번역해준 768개의 의미 공간 숫자 좌표
#         metadatas=[{"summary": summary}], # 요약본을 담아둔 꼬리표

#     )

def add_embedding( #청킹 적용버전
    note_id: int,
    chunk_index: int,
    content: str,
    summary: str,
    embedding: list[float],
):
    collection.add(
        ids=[f"{note_id}_{chunk_index}"], #고유 바코드 (id_index)형태
        documents=[content], #유저가 입력한 전체 내용메모
        embeddings=[embedding], #임베딩 벡터
        metadatas=[
            {
                "note_id": note_id,
                "chunk_index": chunk_index,
                "summary": summary,
            }
        ],
    )




def get_all_embeddings():
    return collection.get()


def search_embeddings(
    query_embedding: list[float],
    n_results: int = 3,
):
    return collection.query(
        query_embeddings=[query_embedding], # 내 질문글을 숫자로 바꾼 것
        n_results=n_results, # 가장 가까운 놈 몇 개 가져올래? (기본 3개)
        include=[ # 영수증에 포함할 정보들
            "documents",
            "metadatas",
            "distances",
        ],
    )
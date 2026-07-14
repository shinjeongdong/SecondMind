#클라이언트가 데이터를 보낼 때 검사하는 통신용 Pydantic 모델.

#왜 만드나?: model.py는 DB 저장용이고, 이 파일은 인터넷 통신용.

#원리: 유저가 Docs에서 글을 보낼 때, DB 사정(id 번호, 생성 시간 등)은 유저가 알 필요가 없습니다. 
# 유저는 오직 content만 적어서 보냅니다. 
# 그래서 통신 문지기 역할을 할 가벼운 Pydantic 모델(NoteRequest)을 따로 분리해 둔 것입니다.


from pydantic import BaseModel, ConfigDict


class NoteRequest(BaseModel):
    content: str


class NoteResponse(BaseModel):
    id: int
    content: str
    summary: str

    model_config = ConfigDict(from_attributes=True)
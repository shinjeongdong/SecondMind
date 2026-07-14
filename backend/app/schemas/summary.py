from pydantic import BaseModel


class SummaryResponse(BaseModel):
    summary: str #요약
    keywords: list[str] #키워드
    action_items: list[str] #todo 리스ㅌㅡ
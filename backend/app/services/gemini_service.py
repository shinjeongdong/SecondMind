import os
from backend.app.schemas.summary import SummaryResponse
from backend.app.core.prompt_mamager import load_prompt
from backend.app.schemas.question import QuestionResponse
from dotenv import load_dotenv
from google import genai

GEMINI_MODEL = "gemini-2.5-flash"
EMBEDDING_MODEL = "gemini-embedding-2"

load_dotenv("backend/.env") #환경변수

client = genai.Client( #클라이언트 객체 반환
    api_key=os.getenv("GEMINI_API_KEY")
)




def summarize(text: str) -> SummaryResponse: # text = 프롬프트 인풋으로 받은 메모 내용
    response = client.models.generate_content(
    model=GEMINI_MODEL, # 모델 이름

    contents=load_prompt("summarize.txt", text=text), #프롬프트 로드
    #text = text 메모장안에있는 {text}에 넣어준다 오른쪽이 메모장안에있는 {text}에 넣어준다
    config={ # 응답 형식
        "response_mime_type": "application/json", # 출력 형식 지정 json
        "response_schema": SummaryResponse, #지정한 pydantic 구조에 맞춰 응답
    },
    )

    return response.parsed




def ask(
    question: str,
    context: str,
) -> QuestionResponse:

    response = client.models.generate_content(
        model= GEMINI_MODEL,
        contents=load_prompt(
            "ask.txt",
            context=context,
            question=question,
        ),
        config={
            "response_mime_type": "application/json",
            "response_schema": QuestionResponse,
        },
    )

    return response.parsed

def embed(
    text: str,
) -> list[float]:

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
    )

    return response.embeddings[0].values
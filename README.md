# SecondMind

## 프로젝트 목적

SecondMind는 AI 기반 개인 메모 및 지식 관리 서비스(Second Brain)이다.

단순히 LLM API를 호출하는 프로젝트가 아니라,

- FastAPI
- Gemini API
- SQLite
- ChromaDB
- RAG
- AI Agent

를 직접 구현하면서 실무 수준의 AI Backend Architecture를 학습하는 것을 목표로 한다.

---

# 개발 철학

- FastAPI 기반 AI Backend
- Service / Repository Pattern
- Prompt Engineering
- Structured Output
- Layered Architecture
- RAG 직접 구현
- AI Agent까지 확장

코드를 복붙하는 것이 아니라

> **왜 이런 구조를 사용하는지 이해하면서 개발한다.**

---

# 기술 스택

## Backend

- Python 3.14.6
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## AI

- Google Gemini 2.5 Flash
- Gemini Embedding
- Prompt Engineering
- Structured Output

## RAG

- Chunking
- ChromaDB
- Similarity Search

## 개발 환경

- Cursor
- Git

---

# 프로젝트 구조

backend/

```
├── .env
├── requirements.txt
├── chroma_db/
│
└── app/
    ├── main.py
    ├── database.py
    ├── models.py
    ├── chroma.py
    │
    ├── core/
    │     └── prompt_mamager.py
    │
    ├── prompts/
    │     ├── summarize.txt
    │     └── ask.txt
    │
    ├── repositories/
    │     └── note_repository.py
    │
    ├── schemas/
    │     ├── note.py
    │     ├── summary.py
    │     └── question.py
    │
    ├── services/
    │     ├── gemini_service.py
    │     ├── note_service.py
    │     └── question_service.py
    │
    └── utils/
          └── text_splitter.py
```

※ 현재 프로젝트의 실제 구조를 기준으로 작성하였다.

---

# 현재 완료

## Chapter 1

✅ 개발 환경 구축

- Cursor
- Python 3.14.6
- Git

---

## Chapter 2

✅ FastAPI

- Routing
- GET / POST
- Swagger UI
- Request Body
- Query Parameter
- Dependency Injection

---

## Chapter 3

✅ Gemini API

- Generate Content
- Prompt 분리
- Prompt Manager
- Structured Output

---

## Chapter 4

✅ Database

- SQLite
- SQLAlchemy
- ORM
- CRUD

---

## Chapter 5

✅ Layered Architecture

- Repository Pattern
- Service Layer
- Response Schema

### 구현 API

- POST /notes
- GET /notes
- GET /notes/{id}
- DELETE /notes/{id}
- POST /summarize

---

## Chapter 6

✅ RAG

### Naive RAG

- Context Injection
- QuestionRequest
- QuestionResponse
- ask Prompt

### Embedding

- Gemini Embedding
- Semantic Space

### Chunking

- Character Chunking
- Chunk Overlap

### Vector Database

- ChromaDB 저장

### Similarity Search

- Question Embedding
- Top-K Retrieval
- Context 생성
- POST /ask

---

# 현재 아키텍처

```
                Client
                   │
                   ▼
             FastAPI(main.py)
                   │
                   ▼
             Service Layer
        ┌──────────┴──────────┐
        ▼                     ▼
Gemini Service          Repository
        │                     │
        ▼                     ▼
 Gemini API              SQLite
        │
        ▼
Embedding 생성
        │
        ▼
 ChromaDB
```

---

# 현재 데이터 흐름

## 메모 저장

```
사용자 메모

↓

Gemini 요약

↓

Chunking

↓

Chunk별 Embedding 생성

↓

SQLite 저장

↓

ChromaDB 저장
```

---

## 질문 처리

```
Question

↓

Question Embedding

↓

Similarity Search

↓

Top-K Chunk 검색

↓

Context 생성

↓

Prompt(Context + Question)

↓

Gemini

↓

Answer
```

---

# 현재 학습한 핵심 기술

## Backend

- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- Dependency Injection
- Layered Architecture
- Repository Pattern

---

## AI

- Prompt Engineering
- Structured Output
- Gemini API
- Embedding

---

## RAG

- Context Injection
- Embedding
- Semantic Space
- Chunking
- ChromaDB
- Similarity Search

---

# 앞으로의 커리큘럼

## Chapter 7

Function Calling

- Tool Calling
- Tool Schema
- Tool Selection
- Tool Execution

↓

## Chapter 8

AI Agent

- Planning
- Memory
- Reflection
- Multi-Agent
- Tool Use

---

# 개발 원칙

## API Layer

main.py는

- 요청 받기
- 응답 반환

만 담당한다.

---

## Service Layer

Service는

- AI 호출
- 비즈니스 로직
- Repository 조합

을 담당한다.

---

## Repository Layer

Repository는

DB 접근만 담당한다.

SQL은 Repository에서만 작성한다.

---

## Prompt

Prompt는

prompts/

폴더에서 관리한다.

Python 코드 안에 Prompt를 직접 작성하지 않는다.

---

## Schema

요청(Request)

응답(Response)

모두 Pydantic Schema를 사용한다.

---

## AI 출력

Gemini의 응답은

반드시 Structured Output으로 관리한다.

---

## RAG

문서를 그대로 검색하지 않는다.

```
문서

↓

Chunking

↓

Embedding

↓

ChromaDB 저장

↓

Question Embedding

↓

Similarity Search

↓

Context

↓

Gemini
```

이 구조를 유지한다.

---

# AI 멘토에게 요청사항

당신은 SecondMind 프로젝트의 시니어 AI 백엔드 멘토이다.

답변은 항상 실무 기준으로 설명한다.

코드를 먼저 작성하지 않는다.

항상 아래 순서를 유지한다.

1. 설계

2. 왜 필요한가

3. 구현

4. 테스트

5. 리팩터링

현재 프로젝트 구조를 변경하지 않는다.

---

# 현재 진행 상황

```
환경설정                  ✅

FastAPI                  ✅

Gemini API               ✅

Prompt Engineering       ✅

Structured Output        ✅

SQLite                   ✅

Repository Pattern       ✅

CRUD                     ✅

Response Schema          ✅

RAG                      ✅

────────────────────────────

다음 목표

↓

Function Calling

↓

AI Agent
```

---

# 최종 목표

SecondMind는 단순한 메모장이 아니라,

사용자의 메모를 기억하고,

검색하고,

추론하며,

필요한 기능(Function)을 실행할 수 있는

**AI Agent Backend**를 완성하는 것을 목표로 한다.

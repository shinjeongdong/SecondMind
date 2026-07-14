```markdown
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
```

# 1. 메모 작성 파이프라인 (Chunking 적용)

### ① 메모 작성

유저가 웹 화면에서 메모를 작성합니다.

↓

### ② Gemini 요약

백엔드가 원본 메모를 Gemini에 전달하여 메모 전체를 대표하는 요약(Summary)을 생성합니다.

↓

### ③ Chunking

긴 메모를 의미가 유지되는 크기로 여러 개의 **Chunk**로 분할합니다.

이때 **Overlap**을 사용하여 문장이 중간에서 끊겨 의미가 손실되는 것을 방지합니다.

↓

### ④ SQLite 저장

원본 메모와 요약본을 SQLite에 저장합니다.

SQLite는 자동 증가(Auto Increment) ID를 발급하며, 이 ID가 앞으로 메모를 대표하는 고유 식별자가 됩니다.

↓

### ⑤ Chunk별 Embedding 생성

각 Chunk를 Gemini Embedding 모델에 전달하여 각각의 의미를 나타내는 고차원 벡터(Embedding)를 생성합니다.

```

```

```
메모

↓

Chunk 0 → Embedding 0

Chunk 1 → Embedding 1

Chunk 2 → Embedding 2
```

↓

### ⑥ ChromaDB 저장

각 Chunk마다

- SQLite의 Note ID 
- Chunk 번호(chunk_index) 
- Chunk 원본(document) 
- Summary(metadata) 
- Embedding(Vector)

를 하나의 레코드로 ChromaDB에 저장합니다.

```

```

```
Note 15

↓

15_0
↓

Chunk 0
↓

Embedding

────────────

15_1
↓

Chunk 1
↓

Embedding

────────────

15_2
↓

Chunk 2
↓

Embedding
```

↓

### ✅ 결과

SQLite에는

- 원본 메모 
- 요약

이 저장되고,

ChromaDB에는

- Chunk 
- Embedding 
- Metadata

가 저장됩니다.

SQLite의 **Note ID**를 기준으로 두 데이터베이스가 서로 연결되어 하나의 메모를 함께 관리합니다.

---



# 🔍 2. 질문(Ask) 파이프라인



### ① 질문 입력

사용자가 `/ask` API로 질문을 보냅니다.

↓

### ② 질문 임베딩 생성

질문 역시 Gemini Embedding 모델을 통해 의미를 담은 벡터로 변환합니다.

↓

### ③ ChromaDB Similarity Search

질문 벡터와 ChromaDB에 저장된 **모든 Chunk의 Embedding**을 비교합니다.

↓

### ④ Cosine Similarity 계산

각 Chunk와 질문 사이의 코사인 유사도를 계산합니다.

↓

### ⑤ Top-K Chunk 선택

가장 의미가 가까운 **상위 K개의 Chunk**(예: Top-3)를 선택합니다.

여기서 중요한 점은

> **메모가 아니라 Chunk 단위로 검색한다는 것**입니다.

↓

### ⑥ Context 생성

검색된 여러 Chunk를

```

```

```
"\n\n".join(documents)
```

으로 하나의 Context 문서로 합칩니다.

```

```

```
Chunk 1

↓

Chunk 7

↓

Chunk 13

↓

Context
```

↓

### ⑦ Prompt 생성 (Context Injection)

```

```

```
Context

+

Question
```

을 프롬프트에 삽입하여 Gemini에게 전달합니다.

↓

### ⑧ Gemini 답변 생성

Gemini는 자신의 사전 지식이 아니라,

**검색된 Context를 참고하여** 질문에 답변을 생성합니다.

↓

### ✅ 결과

사용자는 자신의 과거 메모를 기반으로 한 정확한 답변을 받을 수 있으며,

검색은 **키워드가 아닌 의미(Semantic)** 를 기준으로 이루어집니다.

---



## 🎯 전체 RAG 파이프라인

```

```

```
메모 작성

↓

Gemini 요약

↓

Chunking

↓

Chunk별 Embedding 생성

↓

SQLite 저장
(원본 + 요약)

+

ChromaDB 저장
(Chunk + Embedding + Metadata)

===================================

질문 입력

↓

질문 Embedding 생성

↓

ChromaDB Similarity Search

↓

Top-K Chunk 검색

↓

Context 생성

↓

Context + Question Prompt

↓

Gemini

↓

최종 답변
```

이 구조가 현재 여러분의 **SecondMind 프로젝트의 실제 데이터 흐름**과 일치하며, 실무 RAG의 핵심 개념(Chunking → Embedding → Similarity Search → Context Injection)을 반영한 파이프라인입니

# Chapter 6. RAG (Retrieval-Augmented Generation)

> **목표**
>
> LLM이 자체 지식만 사용하는 것이 아니라,
> 외부 데이터(사용자의 메모)를 검색하여 답변하도록 만드는 구조를 구현한다.

---



## 학습 완료

- ✅ RAG의 필요성 이해
- ✅ Naive RAG(Context Injection)
- ✅ Prompt 설계(Context + Question)
- ✅ QuestionRequest / QuestionResponse
- ✅ Embedding 생성
- ✅ Semantic Space 이해
- ✅ Chunking 구현
- ✅ ChromaDB 연동
- ✅ Chunk별 Embedding 저장
- ✅ Similarity Search 구현
- ✅ Context Injection
- ✅ POST /ask 구현
- ✅ 실무형 RAG 파이프라인 이해

---

## 1. 왜 RAG가 필요한가?



### 기존 LLM의 한계

LLM은 학습된 지식만 알고 있다.

예를 들어

```
오늘 FastAPI 공부
```

라는 메모를 저장해도

```
내가 FastAPI 공부했다고 적은 적 있어?
```

라는 질문에는 답하지 못한다.

왜냐하면

LLM은

- SQLite
- ChromaDB
- 우리 프로젝트의 데이터

를 전혀 모르기 때문이다.

---



### 해결 방법

질문 전에

외부 데이터를 먼저 찾아서

LLM에게 같이 전달한다.

```
Question

↓

검색

↓

Context

↓

LLM

↓

Answer
```

이 구조를

**RAG(Retrieval-Augmented Generation)**

이라고 한다.



---

## 2. Naive RAG

가장 단순한 형태의 RAG.

SQLite에서 메모를 찾아

Prompt 안에 그대로 넣는다.

```
Context

+

Question

↓

Gemini
```

이를

Context Injection

이라고 한다.

하지만

SQLite는

문자 비교만 가능하다.

```
ORM

≠

객체 관계 매핑
```

의미는 같지만

검색은 실패한다.

이 한계 때문에

Embedding이 등장한다.



---

## 3. Embedding

Embedding은

텍스트를

고차원 숫자 벡터로 변환하는 기술이다.

```
Python

↓

[0.12, -0.53, ...]
```

의미가 비슷하면

벡터 위치도 가까워진다.

예)

```
Python

↓

(가까움)

↓

파이썬
```

SQLite는

문자를 비교하지만

Embedding은

의미를 비교한다.



---

## 4. Semantic Space

Embedding은

수천 개의 축을 가진

의미 공간(Semantic Space)에

단어를 배치한다.

예)

```
Python

Java

C++

```

↓

프로그래밍 언어끼리 가까움

```
사과

바나나
```

↓

과일끼리 가까움

Similarity Search는

이 공간에서

가장 가까운 벡터를 찾는다.



---

## 5. Chunking

긴 문서를

작은 조각(Chunk)으로 분리한다.

왜?

문서 전체를 하나의 Embedding으로 만들면

여러 주제가 섞여

검색 정확도가 떨어진다.

```
문서

↓

Chunk1

Chunk2

Chunk3
```

현재 프로젝트에서는

Character Chunking을 구현했다.

```python
step = chunk_size - overlap
```

Overlap을 사용하여

문맥이 끊기지 않도록 했다.



---

## 6. ChromaDB 저장 구조

Chunk마다

Embedding을 생성한다.

```
Chunk

↓

Embedding

↓

ChromaDB
```

저장되는 데이터

```
id

↓

note_id_chunkIndex
```

```
document

↓

Chunk 내용
```

```
embedding

↓

3072차원 벡터
```

```
metadata

↓

summary

note_id

chunk_index
```

Summary는

메모 전체의 요약이므로

모든 Chunk가 같은 Summary를 가진다.



---

## 7. Similarity Search

질문도

Embedding으로 변환한다.

```
Question

↓

Embedding

↓

Similarity Search
```

ChromaDB는

모든 Chunk와

질문의 벡터를 비교한다.

가장 가까운

Top-K

Chunk를 반환한다.

현재 프로젝트에서는

Cosine Similarity 기반으로

검색한다.



---

## 8. POST /ask 동작 과정

전체 파이프라인

```
질문

↓

Question Embedding

↓

ChromaDB Similarity Search

↓

Top-K Chunk

↓

Context 생성

↓

Prompt(Context + Question)

↓

Gemini

↓

Answer
```

LLM은

검색된 Context만 참고하여

답변을 생성한다.



---

## 9. 메모 저장 파이프라인

```
메모 작성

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

SQLite에는

원본 메모와 Summary를 저장한다.

ChromaDB에는

Chunk

Embedding

Metadata를 저장한다.

두 DB는

Note ID로 연결된다.



---

## 10. 핵심 정리



### 학습 순서

```
Naive RAG

↓

Embedding

↓

Chunking

↓

Vector Database

↓

Similarity Search
```

---



### 실무 처리 순서

```
문서

↓

Chunking

↓

Embedding

↓

Vector DB 저장

↓

질문

↓

Question Embedding

↓

Similarity Search

↓

Context

↓

LLM

↓

Answer
```

---



### Chapter 6에서 얻은 핵심

- LLM은 DB를 모른다.
- 외부 정보를 Context로 주입해야 한다.
- 키워드 검색에는 한계가 있다.
- Embedding은 의미를 숫자로 표현한다.
- Chunking은 검색 정확도를 높인다.
- ChromaDB는 Embedding을 저장한다.
- Similarity Search는 의미가 가까운 Chunk를 찾는다.
- RAG는 검색과 생성을 결합한 구조이다.


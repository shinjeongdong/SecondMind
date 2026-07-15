<details>
<summary>

# 📖 Chapter 4. Prompt Engineering & Structured Output

</summary>

# 📌 이번 챕터 핵심

- Prompt Engineering
- Prompt 분리
- Prompt Manager
- load_prompt()
- **kwargs
- Structured Output
- Pydantic Schema
- response_schema
- response.parsed
- response_model

---

<details>
<summary><b>1️⃣ 왜 Prompt를 txt 파일로 분리했는가?</b></summary>

## 문제점

처음에는

```python
prompt = f"""
{text}
"""
```

처럼

파이썬 코드 안에 Prompt를 작성할 수 있다.

하지만 프로젝트가 커질수록

- 코드와 Prompt가 섞인다.
- Prompt 수정 시 Python 코드도 수정해야 한다.
- 유지보수가 어려워진다.
- Git 관리가 불편하다.

---

## 해결

Prompt를

```
backend/

└── app/

     └── prompts/

            summarize.txt
```

로 분리하였다.

Python은

Prompt를 읽어서

LLM에게 전달만 한다.

---

### 장점

- 코드와 Prompt 분리
- 유지보수 쉬움
- Prompt만 수정 가능
- 실무에서도 많이 사용하는 구조

</details>

---

<details>
<summary><b>2️⃣ Prompt Manager(load_prompt)는 왜 필요한가?</b></summary>

우리는

```python
load_prompt(
    "summarize.txt",
    text=text,
)
```

를 사용하였다.

---

### 내부 동작

```
summarize.txt

↓

파일 읽기

↓

{text}

↓

실제 메모 내용으로 치환

↓

완성된 Prompt

↓

Gemini
```

---

### 왜 load_prompt()를 사용할까?

Prompt마다

필요한 변수가 다르다.

예를 들어

요약

```
{text}
```

질문

```
{question}

{context}
```

번역

```
{text}

{language}
```

Prompt마다

필요한 값이 다르므로

하나의 함수로 처리하기 위해 사용한다.

</details>

---

<details>
<summary><b>3️⃣ **kwargs와 text=text는 왜 사용하는가?</b></summary>

Prompt Manager는

```python
def load_prompt(
    filename,
    **kwargs
)
```

형태이다.

---

### **kwargs

의미

↓

"몇 개의 변수가 올지 모른다."

라는 뜻이다.

예를 들어

```python
text=text
```

또는

```python
question=question

context=context
```

모두 받을 수 있다.

---

### text=text

많이 헷갈리는 부분이다.

왼쪽

↓

Prompt 안 변수 이름

```
{text}
```

오른쪽

↓

Python 변수

```
text
```

즉

```
{text}

↓

실제 메모 내용
```

으로 교체된다.

</details>

---

<details>
<summary><b>4️⃣ Prompt Engineering이란?</b></summary>

Prompt Engineering은

AI에게

원하는 결과를 얻기 위해

질문을 설계하는 기술이다.

---

예를 들어

❌

```
요약해줘
```

보다

✅

```
아래 내용을

3줄로

핵심만

한국어로

요약하세요.
```

가 훨씬 좋은 결과를 만든다.

Prompt 품질이

응답 품질을 결정한다.

</details>

---

<details>
<summary><b>5️⃣ Structured Output이란?</b></summary>

기존 LLM은

문자열(Text)만 반환한다.

예를 들어

```
요약

...

키워드

...
```

처럼 형식이 일정하지 않다.

---

우리는

Pydantic Schema를 이용하여

출력 형식을

미리 정의하였다.

```python
class SummaryResponse(BaseModel):

    summary: str

    keywords: list[str]

    action: str
```

Gemini는

이 구조대로만

응답하도록 요청받는다.

</details>

---

<details>
<summary><b>6️⃣ response_schema를 사용하는 이유</b></summary>

우리가 사용한 코드

```python
config={

    "response_schema": SummaryResponse

}
```

의 의미는

Gemini에게

"이 형식대로만 답변해."

라고 요청하는 것이다.

---

### 장점

- JSON 강제
- 파싱 쉬움
- API 안정성 증가
- 프론트엔드 연동 쉬움
- 예외 처리 감소

실무에서는 거의 필수 기능이다.

</details>

---

<details>
<summary><b>7️⃣ response.parsed의 정체</b></summary>

Gemini 응답은

원래 문자열(Text)이다.

하지만

response_schema를 사용하면

```
Text

↓

JSON

↓

SummaryResponse(Pydantic 객체)
```

로 자동 변환된다.

즉

```python
response.parsed
```

는

문자열이 아니라

SummaryResponse 객체이다.

그래서

```python
result.summary

result.keywords
```

처럼 사용할 수 있다.

</details>

---

<details>
<summary><b>8️⃣ response_model과 -> 타입 힌트의 차이</b></summary>

많은 사람들이

```python
-> SummaryResponse
```

와

```python
response_model=SummaryResponse
```

를 헷갈린다.

---

### 타입 힌트

```python
def summarize()

-> SummaryResponse
```

개발자에게

"이 함수는 SummaryResponse를 반환한다."

고 알려주는 힌트이다.

실행에는 거의 영향을 주지 않는다.

---

### response_model

```python
@app.post(

response_model=SummaryResponse

)
```

FastAPI에게

"이 객체를 JSON으로 직렬화해서 응답해."

라고 알려준다.

즉

```
Python 객체

↓

JSON

↓

HTTP Response
```

를 담당한다.

</details>

---

<details>
<summary><b>9️⃣ Gemini 2.5 Flash와 3.5 Flash의 차이</b></summary>

우리 프로젝트에서

실제로 경험했던 문제이다.

---

### Gemini 2.5 Flash

```
response.parsed

↓

Pydantic 객체

↓

FastAPI가 바로 JSON 변환 가능
```

---

### Gemini 3.5 Flash

```
response.parsed

↓

Google 전용 복합 객체

↓

FastAPI 직렬화 실패

↓

500 Internal Server Error
```

그래서

현재 프로젝트에서는

gemini-2.5-flash를 사용하였다.

</details>

---

<details>
<summary><b>💡 실무에서 왜 중요할까?</b></summary>

Prompt는

프로젝트가 커질수록

계속 수정된다.

그래서

코드와 분리하여 관리한다.

또한

Structured Output을 사용하면

LLM의 자유로운 문자열 출력을

안정적인 JSON 데이터로 바꿀 수 있어

백엔드와 프론트엔드가

일관된 형식으로 데이터를 주고받을 수 있다.

</details>

---

<details>
<summary><b>🚨 초보자가 많이 하는 실수</b></summary>

❌ Prompt를 Python 코드 안에 직접 작성한다.

❌ response_schema 없이 문자열만 사용한다.

❌ response_model과 타입 힌트를 같은 것으로 생각한다.

❌ Prompt마다 새로운 함수를 만든다.

❌ load_prompt() 대신 문자열을 계속 복붙한다.

</details>

---

<details>
<summary><b>🎤 면접 질문</b></summary>

### Q.

Prompt를 txt 파일로 분리한 이유는?

A.

코드와 Prompt를 분리하여

유지보수성과 재사용성을 높이기 위해서이다.

---

### Q.

Prompt Manager는 왜 필요한가?

A.

Prompt마다 필요한 변수가 다르므로

하나의 함수로 재사용하기 위해서이다.

---

### Q.

response_schema와 response_model의 차이는?

A.

response_schema는

Gemini가 어떤 형식으로 답할지를 결정한다.

response_model은

FastAPI가 어떤 형식으로 응답할지를 결정한다.

---

### Q.

response.parsed는 무엇인가?

A.

Gemini의 JSON 응답을

Pydantic 객체로 자동 변환한 결과이다.

---

### Q.

왜 Structured Output을 사용하는가?

A.

응답 형식을 일정하게 유지하여

안정적인 API를 만들기 위해서이다.

</details>

---

# ✅ 핵심 한 줄 요약

> **Prompt는 코드와 분리하여 관리하고, Structured Output을 통해 AI의 자유로운 텍스트를 안정적인 JSON 데이터로 변환하는 것이 AI Backend의 핵심이다.**

</details>
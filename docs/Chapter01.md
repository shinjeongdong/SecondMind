<details>
<summary>

# 📖 Chapter 3. Gemini API

</summary>

# 📌 이번 챕터 핵심

- Gemini API
- google-genai SDK
- API Key
- .env
- Client 객체
- generate_content()
- Gemini Service
- AI Backend Architecture

---

<details>
<summary><b>1️⃣ 왜 Gemini API를 사용하는가?</b></summary>

## 핵심

LLM은 내 컴퓨터에서 실행되는 것이 아니라

Google 서버에서 실행된다.

우리는 AI를 직접 실행하는 것이 아니라

HTTP 요청을 보내고 응답을 받는다.

---

### 데이터 흐름

```
우리 프로그램

↓

Gemini API

↓

Google 서버

↓

AI 추론

↓

응답
```

---

### API란?

API(Application Programming Interface)

↓

프로그램끼리 대화하는 규칙이다.

우리 프로그램은

Gemini에게 HTTP 요청을 보내고

응답을 받는다.

</details>

---

<details>
<summary><b>2️⃣ API Key와 .env를 사용하는 이유</b></summary>

## API Key

Google은

누가 요청했는지 알아야 한다.

그래서

API Key가 필요하다.

```
프로그램

↓

API Key

↓

Google 인증

↓

Gemini 사용
```

---

## 왜 .env를 사용할까?

❌ 나쁜 예

```python
api_key = "ABCDEFG..."
```

GitHub에 올리는 순간

API Key가 노출된다.

---

✅ 좋은 방법

```python
load_dotenv()

api_key=os.getenv(
    "GEMINI_API_KEY"
)
```

환경변수에서 읽는다.

---

### 장점

- 보안
- Git 업로드 가능
- 환경별 관리 가능

</details>

---

<details>
<summary><b>3️⃣ Client 객체를 한 번만 만드는 이유</b></summary>

우리는

```python
client = genai.Client(
    api_key=...
)
```

를

프로그램 시작 시

한 번만 생성한다.

---

### 이유

Client는

Google와 통신하는 창구이다.

매 요청마다

새 Client를 만들면

비효율적이다.

---

### 흐름

```
프로그램 시작

↓

Client 생성

↓

요청

↓

요청

↓

요청

↓

프로그램 종료
```

</details>

---

<details>
<summary><b>4️⃣ generate_content()의 역할</b></summary>

우리가 사용한 코드

```python
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
)
```

---

### 내부 동작

```
Prompt

↓

HTTP Request

↓

Gemini

↓

AI 추론

↓

Response
```

generate_content()

↓

Gemini에게 질문을 보내는 함수이다.

</details>

---

<details>
<summary><b>5️⃣ 왜 gemini_service.py를 만들었는가?</b></summary>

초보자는

```
main.py

↓

Gemini 호출
```

을 작성한다.

우리는

```
main.py

↓

gemini_service.py

↓

Gemini
```

구조를 만들었다.

---

### 이유

API는

요청만 받는다.

AI 호출은

Service가 담당한다.

이를

**관심사의 분리(Separation of Concerns)**

라고 한다.

---

### 장점

- 유지보수
- 테스트
- 코드 재사용
- 역할 분리

</details>

---

<details>
<summary><b>6️⃣ Service로 분리한 진짜 이유</b></summary>

현재는

```
Gemini
```

를 사용한다.

하지만

나중에는

```
OpenAI

↓

Claude

↓

Local LLM
```

으로

교체할 수도 있다.

---

Service를 사용하면

main.py는

수정하지 않는다.

오직

```
gemini_service.py
```

만 수정하면 된다.

즉

AI 모델이 바뀌어도

API는 그대로 유지된다.

</details>

---

<details>
<summary><b>7️⃣ SecondMind에서 Gemini API가 동작하는 전체 구조</b></summary>

```
사용자

↓

POST /summarize

↓

FastAPI(main.py)

↓

gemini_service.py

↓

Prompt 생성

↓

Gemini API

↓

Google 서버

↓

AI 응답

↓

FastAPI

↓

사용자
```

이것이

AI Backend의 기본 구조이다.

</details>

---

<details>
<summary><b>💡 실무에서 왜 중요할까?</b></summary>

AI 모델은

언제든 바뀔 수 있다.

Gemini

↓

OpenAI

↓

Claude

↓

Local LLM

으로 교체되어도

API 구조는

변하지 않아야 한다.

그래서

AI 호출을

Service 계층으로 분리한다.

</details>

---

<details>
<summary><b>🚨 초보자가 많이 하는 실수</b></summary>

❌ API Key를 코드에 작성한다.

❌ main.py에서 Gemini를 직접 호출한다.

❌ 요청마다 Client를 새로 생성한다.

❌ Prompt를 API 코드 안에 작성한다.

</details>

---

<details>
<summary><b>🎤 면접 질문</b></summary>

### Q.

API Key를 .env에 저장하는 이유는?

A.

보안을 위해

민감한 정보를 코드와 분리한다.

---

### Q.

Client 객체를 한 번만 생성하는 이유는?

A.

매 요청마다 생성하면

비효율적이기 때문이다.

---

### Q.

왜 Gemini를 Service로 분리했는가?

A.

API와 AI 호출을 분리하여

유지보수성과 확장성을 높이기 위해서이다.

---

### Q.

generate_content()는 무엇인가?

A.

Prompt를 Gemini에게 전달하여

AI 응답을 생성하는 함수이다.

</details>

---

# ✅ 핵심 한 줄 요약

> **AI 모델은 언제든 교체될 수 있지만,
AI Backend 아키텍처는 오래 유지된다.**

</details>
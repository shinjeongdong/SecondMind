<details>
<summary>

# 📖 Chapter 2. FastAPI & Pydantic

</summary>

# 📌 이번 챕터 핵심

- FastAPI
- GET / POST
- Request Body
- Query Parameter
- Swagger UI
- Pydantic
- BaseModel
- Validation
- Type Hint
- Dependency Injection

---

<details>
<summary><b>1️⃣ FastAPI란 무엇인가?</b></summary>

## 핵심

FastAPI는

Python으로 API 서버를 빠르고 쉽게 만들 수 있는 웹 프레임워크이다.

우리가 만든 모든 기능은

FastAPI 위에서 동작한다.

---

### 전체 흐름

```
사용자

↓

HTTP 요청

↓

FastAPI

↓

Python 함수 실행

↓

JSON 응답
```

FastAPI는

요청을 받아

Python 함수를 실행하고

결과를 JSON으로 변환하여 사용자에게 전달한다.

</details>

---

<details>
<summary><b>2️⃣ @app.get과 @app.post의 차이</b></summary>

GET과 POST는

데이터를 전달하는 방식이 다르다.

---

### GET

주소(URL)에 데이터를 담아 전달한다.

예시

```
GET /hello?name=Kim
```

Python

```python
@app.get("/hello")
def hello(name: str):
    ...
```

---

### POST

Request Body에 데이터를 담아 전달한다.

예시

```json
{
    "content": "FastAPI 공부"
}
```

Python

```python
@app.post("/notes")
def create_note(note: NoteRequest):
    ...
```

---

### 차이

GET

↓

조회(Read)

POST

↓

생성(Create)

</details>

---

<details>
<summary><b>3️⃣ Swagger UI(/docs)는 어떻게 만들어질까?</b></summary>

FastAPI는

코드를 분석하여

API 문서를 자동 생성한다.

---

### 내부 흐름

```
Python 코드

↓

FastAPI

↓

OpenAPI 문서 생성

↓

Swagger UI

↓

/docs
```

우리가 만든

```
@app.get()

@app.post()
```

를 모두 분석하여

웹 문서를 자동으로 만들어 준다.

---

### Execute 버튼의 원리

```
Swagger UI

↓

HTTP 요청 생성

↓

FastAPI 서버

↓

Python 함수 실행

↓

JSON 응답
```

즉

Swagger는

실제 API를 테스트하는 웹 클라이언트이다.

</details>

---

<details>
<summary><b>4️⃣ Pydantic BaseModel의 역할</b></summary>

Pydantic은

데이터의 형식을 검사하는 라이브러리이다.

예를 들어

```python
class NoteRequest(BaseModel):

    content: str
```

사용자가

```json
{
    "content":"Python"
}
```

을 보내면

자동으로

NoteRequest 객체를 만든다.

---

### 역할

- 데이터 검증
- 자동 형변환(Coercion)
- JSON ↔ Python 변환
- Swagger 문서 생성

</details>

---

<details>
<summary><b>5️⃣ 자동 형변환(Coercion)이란?</b></summary>

Pydantic은

가능하면

자동으로 타입을 맞춘다.

예를 들어

```json
{
    "age":"20"
}
```

↓

자동으로

```python
age = 20
```

으로 변환한다.

이를

Coercion

이라고 한다.

---

### Strict Mode

엄격하게 검사한다.

```
"20"

↓

오류
```

---

### Flexible Mode

가능하면 변환한다.

```
"20"

↓

20
```

기본은

Flexible Mode이다.

</details>

---

<details>
<summary><b>6️⃣ class Note와 note: Note는 왜 이름이 비슷할까?</b></summary>

많은 사람들이 헷갈리는 부분이다.

```python
class Note(BaseModel):

    content:str
```

는

설계도(Class)이다.

---

```python
def create_note(

    note: Note

):
```

에서

왼쪽

```
note
```

는

실제 객체이다.

오른쪽

```
Note
```

는

설계도이다.

---

### 비유

```
설계도

↓

자동차 생산

↓

실제 자동차
```

Class

↓

Object

관계와 동일하다.

</details>

---

<details>
<summary><b>7️⃣ FastAPI는 객체를 어떻게 자동으로 만들까?</b></summary>

우리가

```json
{
    "content":"Python"
}
```

을 보내면

FastAPI는

자동으로

```python
note = NoteRequest(

    content="Python"

)
```

를 생성한다.

우리가

객체를 직접 만들지 않아도 된다.

---

### 내부 흐름

```
JSON

↓

Pydantic

↓

Python 객체

↓

함수 실행
```

이 과정을

FastAPI가 자동으로 수행한다.

</details>

---

<details>
<summary><b>8️⃣ Type Hint는 왜 사용하는가?</b></summary>

우리는

```python
def hello(

    name:str

):
```

처럼 작성하였다.

이것을

Type Hint

라고 한다.

---

### 역할

- 코드 가독성 향상
- 자동완성
- Pydantic 검증
- Swagger 문서 생성

Python 자체는

강제하지 않지만

FastAPI에서는 매우 중요한 역할을 한다.

</details>

---

<details>
<summary><b>9️⃣ JSON은 어떻게 응답될까?</b></summary>

Python 함수는

dict를 반환한다.

```python
return {

    "message":"Hello"

}
```

FastAPI는

자동으로

```
Python dict

↓

JSON

↓

HTTP Response
```

로 변환한다.

이를

직렬화(Serialization)

라고 한다.

</details>

---

<details>
<summary><b>🔟 Dependency Injection이란?</b></summary>

Chapter 5에서

사용한

```python
Depends(get_db)
```

도

FastAPI 기능이다.

필요한 객체를

FastAPI가

자동으로 생성하여

함수에 넣어준다.

예를 들어

```
Session

↓

Depends

↓

자동 생성

↓

함수 전달
```

이 과정을

Dependency Injection(DI)

이라고 한다.

</details>

---

<details>
<summary><b>💡 실무에서 왜 중요할까?</b></summary>

FastAPI는

단순히 API를 만드는 도구가 아니다.

Pydantic과 함께

데이터 검증,

자동 문서 생성,

JSON 직렬화,

Dependency Injection까지

한 번에 제공한다.

그래서

AI Backend 개발에서도

매우 많이 사용된다.

</details>

---

<details>
<summary><b>🚨 초보자가 많이 하는 실수</b></summary>

❌ GET과 POST를 같은 것으로 생각한다.

❌ BaseModel 없이 dict만 사용한다.

❌ Type Hint를 생략한다.

❌ JSON과 Python 객체를 같은 것으로 생각한다.

❌ Swagger가 실제 API를 호출하는지 모른다.

</details>

---

<details>
<summary><b>🎤 면접 질문</b></summary>

### Q.

GET과 POST의 차이는?

A.

GET은 URL(Query Parameter)로 데이터를 전달하고,

POST는 Request Body로 데이터를 전달한다.

---

### Q.

Swagger UI는 어떻게 만들어지는가?

A.

FastAPI가 OpenAPI 문서를 자동 생성하고,

Swagger UI가 이를 웹 화면으로 보여준다.

---

### Q.

Pydantic BaseModel의 역할은?

A.

데이터 검증,

자동 형변환,

JSON ↔ Python 객체 변환,

Swagger 문서 생성을 담당한다.

---

### Q.

class Note와 note: Note의 차이는?

A.

Note는 설계도(Class),

note는 실제 객체(Instance)이다.

---

### Q.

FastAPI는 JSON을 어떻게 객체로 만드는가?

A.

Pydantic을 이용하여

JSON을 자동으로 Python 객체로 변환한다.

</details>

---

# ✅ 핵심 한 줄 요약

> **FastAPI는 HTTP 요청을 Python 함수와 연결하고, Pydantic은 JSON 데이터를 안전한 Python 객체로 변환하여 검증하는 역할을 한다.**

</details>
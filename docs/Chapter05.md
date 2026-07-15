

# 📖 Chapter 5. Database(SQLite) & Layered Architecture



# 📌 이번 챕터 핵심

- SQLite
- SQLAlchemy ORM
- Layered Architecture
- Repository Pattern
- CRUD
- Pydantic Request / Response Schema
- Dependency Injection
- Session 관리
- 관심사의 분리(Separation of Concerns)

---

**1️⃣ 왜 Database가 필요한가?**

## 문제점

Chapter 4까지는

```
사용자

↓

Gemini

↓

요약

↓

응답
```

까지만 가능했다.

프로그램을 종료하면

모든 데이터가 사라졌다.

---

## 해결

Database를 추가하였다.

```
사용자

↓

Gemini

↓

요약

↓

SQLite 저장

↓

필요할 때 다시 조회
```

이제 AI가 만든 결과를

영구적으로 저장할 수 있게 되었다.



---

**2️⃣ 왜 SQLite를 선택했는가?**

SQLite는

파일 하나만으로 동작하는

가벼운 데이터베이스이다.

```
secondmind.db
```

파일 안에

모든 데이터가 저장된다.

---



### 장점

- 설치가 필요 없다.
- 빠르게 개발 가능하다.
- SQL을 그대로 사용할 수 있다.
- 학습용 프로젝트에 적합하다.

---

실무에서는

PostgreSQL이나 MySQL을 많이 사용하지만,

ORM 구조는 거의 동일하다.



---

**3️⃣ SQLAlchemy ORM이란?**

ORM(Object Relational Mapping)은

Database의 테이블을

Python 객체처럼 사용할 수 있게 해주는 기술이다.

예를 들어

SQL은

```sql
INSERT INTO notes(content)
VALUES('FastAPI');
```

처럼 작성한다.

ORM은

```python
note = Note(
    content="FastAPI"
)
```

처럼 Python 객체를 만든다.

SQLAlchemy가

이를 자동으로 SQL로 변환한다.

---



### 내부 흐름

```
Python 객체

↓

SQLAlchemy ORM

↓

SQL 생성

↓

SQLite 실행
```



---

**4️⃣ model.py와 schema.py의 차이**

많이 헷갈리는 부분이다.

---



### [models.py](http://models.py)

Database 설계도

```python
id = Column(
    Integer,
    primary_key=True
)

content = Column(String)

summary = Column(String)
```

Database 테이블 구조를 정의한다.

---



### [schemas.py](http://schemas.py)

API 통신 설계도

```python
class NoteRequest(
    BaseModel
):

    content: str
```

클라이언트와

주고받는 데이터 형식을 정의한다.

---



### 차이

models.py

↓

DB 저장용

schemas.py

↓

API 통신용



---

**5️⃣ Layered Architecture를 왜 사용하는가?**

우리는

아래 구조를 만들었다.

```
main.py

↓

note_service.py

↓

note_repository.py

↓

SQLite
```

---

각 계층의 역할

### [main.py](http://main.py)

API만 담당

(카운터 직원)

---



### Service

비즈니스 로직 담당

(총괄 셰프)

---



### Repository

DB 접근만 담당

(창고 관리자)

---



### Database

데이터 저장

(창고)

---

이를

관심사의 분리

(Separation of Concerns)

라고 한다.



---

**6️⃣ 왜 main.py에서 DB를 직접 조회하지 않았는가?**

초보자는

```python
@app.get()

db.query(...)
```

를 바로 작성한다.

하지만

API가

DB 구조를 알게 된다.

---

우리는

```
main.py

↓

Service

↓

Repository

↓

Database
```

만 호출하도록 만들었다.

---



### 장점

- 유지보수 쉬움
- 테스트 쉬움
- 코드 재사용
- 역할 분리



---

**7️⃣ Repository Pattern이란?**

Repository는

Database와 대화하는 전담 계층이다.

예를 들어

```
create_note()

get_notes()

get_note()

delete_note()
```

모두

Repository에 작성하였다.

---

Service는

Repository만 호출한다.

Database 구조를

몰라도 된다.



---

**8️⃣ Note(content=content)는 어떻게 동작하는가?**

우리가 작성한 코드

```python
note = Note(
    content=content,
    summary=summary
)
```

을 보면

Note 클래스 안에

대입 코드가 없다.

---



### 이유

Note는

SQLAlchemy Base를 상속받는다.

Base가

Named Argument Mapping을 수행한다.

즉

```
content=

↓

Column("content")
```

를

자동으로 연결한다.

우리는

객체만 생성하면 된다.



---

**9️⃣ Depends(get_db)의 역할**

FastAPI는

Dependency Injection(DI)을 제공한다.

우리가 작성한

```python
db:
Session = Depends(get_db)
```

는

필요할 때마다

Session을 생성한다.

---



### 내부 흐름

```
요청

↓

Session 생성

↓

Repository 사용

↓

응답

↓

Session 종료
```

---

get_db()

```python
yield db
```

↓

Session 전달

---

finally

```python
db.close()
```

↓

항상 연결 종료

메모리 누수를 방지한다.



---

**🔟 CRUD를 어떻게 구현했는가?**

우리는

기본 CRUD를 구현하였다.

```
POST /notes

↓

메모 저장
```

```
GET /notes

↓

전체 조회
```

```
GET /notes/{id}

↓

한 개 조회
```

```
DELETE /notes/{id}

↓

삭제
```

모든 API가

```
API

↓

Service

↓

Repository

↓

Database
```

구조를 유지한다.



---

**1️⃣1️⃣ Response Schema를 왜 사용하는가?**

Repository는

SQLAlchemy 객체를 반환한다.

하지만

클라이언트는

JSON만 이해한다.

---

우리는

```python
response_model=NoteResponse
```

를 사용하였다.

FastAPI가

```
ORM 객체

↓

Pydantic

↓

JSON
```

으로

자동 변환한다.

---



### 장점

- 응답 형식 통일
- Swagger 문서 자동 생성
- 불필요한 데이터 숨김
- 직렬화 자동 처리



---

**💡 실무에서 왜 중요할까?**

Layered Architecture는

프로젝트 규모가 커질수록

효과가 커진다.

AI 기능이 추가되어도

Service만 수정하면 된다.

Database가 변경되어도

Repository만 수정하면 된다.

API는

거의 수정하지 않는다.

이 구조는

RAG,

Function Calling,

AI Agent

에서도 그대로 재사용된다.



---

**🚨 초보자가 많이 하는 실수**

❌ main.py에서 직접 SQL 작성

❌ ORM 객체를 그대로 반환

❌ Session을 닫지 않음

❌ models.py와 schemas.py를 같은 것으로 생각

❌ Repository 없이 Service에서 SQL 작성

❌ 모든 기능을 main.py에 작성



---

**🎤 면접 질문**

### Q.

왜 Layered Architecture를 사용하는가?

A.

관심사를 분리하여 유지보수성과 확장성을 높이기 위해서이다.

---



### Q.

Repository Pattern의 역할은?

A.

Database 접근을 전담하여 Service가 DB 구조를 몰라도 되게 한다.

---



### Q.

models.py와 schemas.py의 차이는?

A.

models.py는 Database 구조를 정의하고,

schemas.py는 API 입출력 데이터를 정의한다.

---



### Q.

Depends(get_db)는 무엇인가?

A.

FastAPI의 Dependency Injection 기능으로,

요청마다 Session을 생성하고 사용 후 자동으로 종료한다.

---



### Q.

왜 Response Schema를 사용하는가?

A.

ORM 객체를 안전한 JSON으로 변환하고,

API 응답 형식을 일관되게 유지하기 위해서이다.



---



# ✅ 핵심 한 줄 요약

> **Database를 단순히 연결하는 것이 아니라, API → Service → Repository → Database의 계층형 아키텍처를 통해 역할을 분리하고 유지보수성과 확장성을 확보하는 것이 Chapter 5의 핵심이다.**


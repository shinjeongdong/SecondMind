#진짜 데이터베이스(SQL) 안에 저장될 표(Table)의 칸을 정의함.

#왜 만드나?: 데이터베이스는 엑셀처럼 '표' 형태로 데이터를 저장합니다.
# 엑셀의 가로줄(Column) 제목을 정해주는 파일입니다.

#원리: class Note(Base)라고 선언하여 DB 안에 notes라는 테이블을 만듭니다.
#  여기에 id(정수), content(본문), summary(요약), created_at(시간)이라는 칸을 파두는 것입니다.

from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from backend.app.database import Base


class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)

    content = Column(Text) # 클래스 인자값을 자동으로 변수에 할당해줌 

    summary = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )
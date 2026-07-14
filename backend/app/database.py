#데이터베이스와 연결하는 역할을함.

#왜 만드나?: 파이썬 프로그램이 하드디스크에 있는 진짜 DB 파일(secondmind.db)과 대화하려면 
# 통신 장치가 필요합니다 [FastAPI - Databases].

#원리: create_engine으로 통로를 개설하고, sessionmaker를 통해 
# 필요할 때마다 대화창구(SessionLocal)를 찍어낼 준비를 합니다 [FastAPI - Databases].

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///secondmind.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

Base = declarative_base()


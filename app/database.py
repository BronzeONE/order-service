from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# Берем URL базы данных из переменной окружения, иначе используем значение по умолчанию (для локальной разработки)
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/order_db")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Функция для получения сессии БД (зависимость для FastAPI)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
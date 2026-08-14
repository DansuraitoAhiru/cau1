from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv # phải cài thư viện  bằng pip install python-dotenv, dùng để đọc các biến trong file .env và đưa vào môi trường
import os    # thư viện có sẵn dùng để lấy biến môi trường đó ra sử dụng

load_dotenv()  # đọc file .env và nạp các biến bên trong vào môi trường
DB_URL = os.getenv("DB_URL")   # Lấy giá trị của biến DATABASE_URL và gán lại tương tự với vc khai báo bth
engine = create_engine(DB_URL)
Base = declarative_base()
print(DB_URL)

SessionLocal = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
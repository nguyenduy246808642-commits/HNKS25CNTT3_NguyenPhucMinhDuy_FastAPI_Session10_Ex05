from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DB_URL = "mysql+pymysql://root:MAT_KHAU_CUA_BAN@localhost:3306/crm_db"

engine = create_engine(DB_URL)

LocalSession = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()
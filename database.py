from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "mysql+pymysql://root:mo09032007@localhost:3306/worldcup_db"
engine = create_engine(DB_URL)
Base = declarative_base()
LocalSesion = sessionmaker(
    bind= engine,
    autoflush= False,
    expire_on_commit= False
)
def get_db():
    db = LocalSesion()
    try:
        yield db
    finally:
        db.close()
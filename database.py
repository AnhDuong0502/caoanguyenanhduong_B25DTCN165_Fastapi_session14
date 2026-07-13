from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/game_store_db"

engine = create_engine(DATABASE_URL)
Sessionlocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()


def get_db():
    db = Sessionlocal
    try:
        yield db
    finally:
        db.close()

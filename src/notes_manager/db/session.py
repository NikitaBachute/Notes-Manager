from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.notes_manager.config.settings import settings

DB_URL = settings.get_database_url()
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine, autocommit=False, autoflush=False)


def get_db():
    db = Session()
    try:
        yield db
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

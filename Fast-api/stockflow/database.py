from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = 'postgresql://postgres:1234@localhost:5432/practice_db'
engine = create_engine(db_url)
sessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

from sqlalchemy import create_engine, Column, Integer, String, Date
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime

Base = declarative_base()

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    pages = Column(Integer, nullable=False)
    finished_date = Column(Date, nullable=True)

    def __repr__(self):
        return f"<Book(title={self.title}, author={self.author}, pages={self.pages}, finished_date={self.finished_date})>"

# Engine und Session einrichten
engine = create_engine("sqlite:///books.db", echo=True)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)

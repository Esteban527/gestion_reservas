from sqlalchemy import Column, Integer, String, Boolean, Date
from sqlalchemy.orm import relationship
from app.database import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    author = Column(String, index=True)
    published_date = Column(Date, nullable=True)
    isbn = Column(String, unique=True, index=True, nullable=True)
    available = Column(Boolean, default=True, nullable=False)

    reservations = relationship("Reservation", back_populates="book")
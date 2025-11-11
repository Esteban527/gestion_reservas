import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    reservation_date = Column(DateTime, default=datetime.datetime.utcnow, nullable=False)
    renewal_count = Column(Integer, default=0, nullable=False)

    user = relationship("User", back_populates="reservations")
    book = relationship("Book", back_populates="reservations")
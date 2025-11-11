from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base # Importamos la 'Base' de SQLAlchemy

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    reservations = relationship("Reservation", back_populates="user")
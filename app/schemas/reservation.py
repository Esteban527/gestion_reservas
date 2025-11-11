from pydantic import BaseModel, Field
from datetime import datetime

class ReservationBase(BaseModel):
    book_id: int = Field(..., example=101)

class ReservationCreate(ReservationBase):
    user_id: int = Field(..., example=1)

class Reservation(ReservationBase):
    id: int = Field(..., example=50)
    user_id: int = Field(..., example=1)
    reservation_date: datetime
    renewal_count: int = Field(..., example=0)

    class Config:
        from_attributes = True
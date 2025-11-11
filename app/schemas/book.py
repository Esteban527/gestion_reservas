from pydantic import BaseModel, Field
from datetime import date

class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, example="Crónica de una muerte anunciada")
    author: str = Field(..., max_length=100, example="Gabriel García Márquez")
    published_date: date = Field(..., example="1981-08-01")
    isbn: str = Field(..., max_length=13, example="9780441172719")

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: int = Field(..., example=101)
    available: bool = Field(..., example=True)

    class Config:
        from_attributes = True
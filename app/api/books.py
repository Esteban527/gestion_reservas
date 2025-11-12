from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import schemas.book as schemas_book
import crud.book_crud as crud_book
from api.deps import get_db

router = APIRouter()

@router.post("/books/", 
    response_model=schemas_book.Book, 
    tags=["Books"]
)
def create_book(
    book: schemas_book.BookCreate, 
    db: Session = Depends(get_db)
):
    """
    Registra un nuevo libro
    """
    return crud_book.create(db=db, book=book)

@router.get("/books/", 
    response_model=List[schemas_book.Book], 
    tags=["Books"]
)
def list_books(
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    """
    Obtiene una lista de todos los libros registrados
    """
    books = crud_book.get_books(db, limit=limit)
    return books

@router.delete("/books/{book_id}", 
    response_model=schemas_book.Book, 
    tags=["Books"]
)
def delete_book(
    book_id: int, 
    db: Session = Depends(get_db)
):
    """
    Elimina un libro por su ID.
    """
    db_book = crud_book.delete(db=db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return db_book
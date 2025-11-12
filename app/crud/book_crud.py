from sqlalchemy.orm import Session
from models import book as models_book
from schemas import book as schemas_book

def get_by_title(db: Session, title: str):
    """
    Busca un libro por su título (insensible a mayúsculas).
    """
    return db.query(models_book.Book).filter(models_book.Book.title.ilike(f"%{title}%")).first()

def get_books(db: Session, skip: int = 0, limit: int = 100):
    """
    Devuelve una lista de todos los libros.
    """
    return db.query(models_book.Book).offset(skip).limit(limit).all()

def create(db: Session, book: schemas_book.BookCreate):
    """
    Registra un nuevo libro.
    """
    db_book = models_book.Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def delete(db: Session, book_id: int):
    """
    Elimina un libro por su ID.
    """
    db_book = db.query(models_book.Book).filter(models_book.Book.id == book_id).first()
    if db_book:
        db.delete(db_book)
        db.commit()
    return db_book

def update_availability(db: Session, book_id: int, is_available: bool):
    """
    Actualiza el estado 'available' de un libro.
    """
    db_book = db.query(models_book.Book).filter(models_book.Book.id == book_id).first()
    if db_book:
        db_book.available = is_available
        db.add(db_book)
        db.commit()
        db.refresh(db_book)
    return db_book
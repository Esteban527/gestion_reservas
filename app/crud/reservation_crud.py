from sqlalchemy.orm import Session
from models import reservation as models_reservation
from schemas import reservation as schemas_reservation

def get_book_id(db: Session, book_id: int):
    """
    Busca una reserva activa por el ID del libro.
    """
    return db.query(models_reservation.Reservation).filter(models_reservation.Reservation.book_id == book_id).first()

def create(db: Session, user_id: int, book_id: int):
    """
    Crea una nueva reserva
    """
    db_reservation = models_reservation.Reservation(
        user_id=user_id,
        book_id=book_id
    )
    db.add(db_reservation)
    db.commit()
    db.refresh(db_reservation)
    return db_reservation

def delete(db: Session, reservation_id: int):
    """
    Elimina una reserva por su ID
    """
    db_reservation = db.query(models_reservation.Reservation).filter(models_reservation.Reservation.id == reservation_id).first()
    if db_reservation:
        db.delete(db_reservation)
        db.commit()
    return db_reservation

def get_user_and_book(db: Session, user_id: int, book_id: int):
    """
    Busca una reserva específica
    """
    return db.query(models_reservation.Reservation).filter(
        models_reservation.Reservation.book_id == book_id,
        models_reservation.Reservation.user_id == user_id
    ).first()

def get_reservations(db: Session):
    """
    Obtiene una lista de todas las reservas con información del usuario
    """
    from models import user as models_user
    return db.query(
        models_reservation.Reservation,
        models_user.User.email
    ).join(models_user.User).all()
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import schemas.reservation as schemas_reservation
import crud.reservation_crud as crud_reservation
import crud.user_crud as crud_user
import crud.book_crud as crud_book
from api.deps import get_db

router = APIRouter()

@router.get("/reservations/",
    tags=["Reservations"]
)
def read_reservations(db: Session = Depends(get_db)):
    """
    Obtiene una lista de todas las reservas con email del usuario.
    """
    results = crud_reservation.get_reservations(db)
    return [
        {
            "id": res.id,
            "user_id": res.user_id,
            "user_email": email,
            "book_id": res.book_id,
            "reservation_date": res.reservation_date,
            "expiry_date": res.expiry_date
        }
        for res, email in results
    ]

@router.post("/reservations/",
    response_model=schemas_reservation.Reservation, 
    tags=["Reservations"]
)
def create_reservation(
    user_email: str, 
    book_id: int, 
    db: Session = Depends(get_db)
):
    """
    Crea una nueva reserva para un usuario y libro específico.
    """
    
    db_user = crud_user.get_or_create(db=db, email=user_email)

    return crud_reservation.create(db=db, user_id=db_user.id, book_id=book_id)


@router.delete("/reservations/{reservation_id}", 
    response_model=schemas_reservation.Reservation, 
    tags=["Reservations"]
)
def delete_reservation(
    reservation_id: int, 
    db: Session = Depends(get_db)
):
    """
    Elimina una reserva por su ID.
    """
    db_reservation = crud_reservation.delete(db=db, reservation_id=reservation_id)
    if db_reservation is None:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    
    return db_reservation
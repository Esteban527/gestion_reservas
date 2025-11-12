from sqlalchemy.orm import Session
from typing import Dict, Any
import datetime
from crud import user as crud_user
from crud import book as crud_book
from crud import reservation as crud_reservation
from schemas import book as book_schemas
from models import reservation as models_reservation
from .llm_service import LLMIntent
from .response_processor import generate_response

class ReservationProcessor:
    """
    Clase responsable de procesar las intenciones del LLM y ejecutar las operaciones CRUD correspondientes.
    Genera respuestas en lenguaje natural.
    """

    def __init__(self, db: Session):
        self.db = db

    def process_intent_and_execute(self, intent_data: LLMIntent) -> str:
        """
        Toma la intención estructurada del LLM y ejecuta la transacción CRUD.
        Devuelve la respuesta final en lenguaje natural.
        """
        intent = intent_data.intent.upper()
        result = self._route_intent(intent, intent_data)
        return generate_response(intent, result)

    def _route_intent(self, intent: str, intent_data: LLMIntent) -> Dict[str, Any]:
        """
        Ejecuta la operación basada en la intención.
        """
        try:
            if intent == "RESERVAR":
                return self._reserve_book(intent_data)
            elif intent == "RENOVAR":
                return self._renew_reservation(intent_data)
            elif intent == "ELIMINAR_RESERVA":
                return self._delete_reservation(intent_data)
            elif intent == "ELIMINAR_LIBRO":
                return self._delete_book(intent_data)
            elif intent == "LISTAR":
                return self._list_books()
            elif intent == "REGISTRAR":
                return self._register_book(intent_data)
            else:
                return {"status": "error", "book_title": intent_data.book_title, "message": "Intención no reconocida."}
        except Exception as e:
            return {"status": "error", "book_title": intent_data.book_title, "message": f"Error interno: {str(e)}"}

    def _reserve_book(self, intent_data: LLMIntent) -> Dict[str, Any]:
        # Obtener o crear usuario
        user = crud_user.get_or_create(self.db, intent_data.user_email)
        if not user:
            return {"status": "error", "book_title": intent_data.book_title, "message": "Error al procesar el usuario."}

        # Buscar libro
        book = crud_book.get_by_title(self.db, intent_data.book_title)
        if not book:
            return {"status": "error", "book_title": intent_data.book_title, "message": f"No encontré un libro con el título '{intent_data.book_title}'."}

        if not book.available:
            return {"status": "error", "book_title": book.title, "message": "El libro ya está reservado."}

        # Verificar reserva existente
        existing = crud_reservation.get_user_and_book(self.db, user.id, book.id)
        if existing:
            return {"status": "error", "book_title": book.title, "message": "Ya tienes una reserva para este libro."}

        # Crear reserva
        reservation = crud_reservation.create(self.db, user.id, book.id)
        crud_book.update_availability(self.db, book.id, False)

        return {"status": "success", "book_title": book.title, "reservation_id": reservation.id}

    def _renew_reservation(self, intent_data: LLMIntent) -> Dict[str, Any]:
        reservation = None

        if intent_data.reservation_id:
            # Buscar por ID si se proporciona
            reservation = self.db.query(models_reservation.Reservation).filter(
                models_reservation.Reservation.id == intent_data.reservation_id
            ).first()
        elif intent_data.user_email and intent_data.book_title:
            # Buscar por usuario y libro si no hay ID
            user = crud_user.get_or_create(self.db, intent_data.user_email)
            book = crud_book.get_by_title(self.db, intent_data.book_title)
            if user and book:
                reservation = crud_reservation.get_user_and_book(self.db, user.id, book.id)

        if not reservation:
            return {"status": "error", "book_title": intent_data.book_title, "message": "Reserva no encontrada. Proporciona el ID de la reserva o verifica que el libro esté reservado a tu nombre."}

        reservation.expiry_date += datetime.timedelta(days=7)
        self.db.commit()

        return {"status": "success", "book_title": intent_data.book_title}

    def _delete_reservation(self, intent_data: LLMIntent) -> Dict[str, Any]:
        reservation = None

        if intent_data.reservation_id:
            # Buscar por ID si se proporciona
            reservation = crud_reservation.delete(self.db, intent_data.reservation_id)
        elif intent_data.user_email and intent_data.book_title:
            # Buscar por usuario y libro si no hay ID
            user = crud_user.get_or_create(self.db, intent_data.user_email)
            book = crud_book.get_by_title(self.db, intent_data.book_title)
            if user and book:
                reservation = crud_reservation.get_user_and_book(self.db, user.id, book.id)
                if reservation:
                    # Eliminar la reserva encontrada
                    reservation = crud_reservation.delete(self.db, reservation.id)

        if not reservation:
            return {"status": "error", "book_title": intent_data.book_title, "message": "Reserva no encontrada. Proporciona el ID de la reserva o verifica que el libro esté reservado a tu nombre."}

        crud_book.update_availability(self.db, reservation.book_id, True)

        return {"status": "success", "book_title": intent_data.book_title}

    def _delete_book(self, intent_data: LLMIntent) -> Dict[str, Any]:
        """
        Elimina un libro del catálogo.
        """
        book_title = intent_data.book_title

        if not book_title:
            return {"status": "error", "message": "Falta el título del libro."}

        # Buscar libro
        book = crud_book.get_by_title(self.db, book_title)
        if not book:
            return {"status": "error", "book_title": book_title, "message": "Libro no encontrado en el catálogo."}

        # Verificar si está reservado actualmente
        if not book.available:
            return {"status": "error", "book_title": book_title, "message": "No se puede eliminar el libro porque está reservado actualmente."}

        # Eliminar libro
        crud_book.delete(self.db, book.id)

        return {"status": "success", "book_title": book_title}

    def _list_books(self) -> Dict[str, Any]:
        books = crud_book.get_books(self.db)
        return {"status": "success", "book_title": "los libros", "books": books}

    def _register_book(self, intent_data: LLMIntent) -> Dict[str, Any]:
        if not intent_data.book_title:
            return {"status": "error", "book_title": intent_data.book_title, "message": "Se necesita el título del libro."}

        existing = crud_book.get_by_title(self.db, intent_data.book_title)
        if existing:
            return {"status": "error", "book_title": intent_data.book_title, "message": "El libro ya está registrado."}

        # Usar datos extraídos con valores por defecto si no se proporcionan
        author = intent_data.author if intent_data.author else "Desconocido"
        published_date = intent_data.published_date if intent_data.published_date else datetime.date.today()
        isbn = intent_data.isbn if intent_data.isbn else f"0000-{intent_data.book_title[:8].replace(' ', '')}"

        book_data = book_schemas.BookCreate(
            title=intent_data.book_title,
            author=author,
            published_date=published_date,
            isbn=isbn
        )
        book = crud_book.create(self.db, book_data)

        return {"status": "success", "book_title": book.title}
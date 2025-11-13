from sqlalchemy.orm import Session
from .llm_service import get_intent_and_entities, LLMIntent
from .reservation_processor import ReservationProcessor

def process_email(db: Session, sender_email: str, email_body: str) -> str:
    """
    Orquesta el procesamiento completo de un correo electrónico.
    """
    try:
        # Extraer intención y entidades del texto del correo
        intent_data = get_intent_and_entities(email_body)

        intent_data.user_email = sender_email

        # Procesar la intención y ejecutar la operación
        processor = ReservationProcessor(db)
        response = processor.process_intent_and_execute(intent_data)

        return response

    except Exception as e:
        return f"Lo siento, hubo un error procesando tu solicitud: {str(e)}. Por favor, intenta de nuevo."
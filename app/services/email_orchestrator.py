from sqlalchemy.orm import Session
from .llm_service import get_intent_and_entities, LLMIntent
from .reservation_processor import ReservationProcessor

def process_email(db: Session, email_body: str) -> str:
    """
    Procesa el cuerpo del correo electrónico, lo procesa y devuelve la respuesta
    """
    try:
        # Obtener intención y entidades del LLM
        intent_data: LLMIntent = get_intent_and_entities(email_body)

        # Procesar la intención
        processor = ReservationProcessor(db)
        response = processor.process_intent_and_execute(intent_data)

        return response
    except Exception as e:
        return f"Error procesando el correo: {str(e)}"
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from .deps import get_db
from services.email_orchestrator import process_email

router = APIRouter()

class EmailRequest(BaseModel):
    email_body: str

@router.post("/process-email", summary="Procesar correo simulado", description="Simula el procesamiento de un correo electrónico con solicitud en lenguaje natural.")
def process_email_endpoint(request: EmailRequest, db: Session = Depends(get_db)):
    """
    Recibe el cuerpo del correo simulado y devuelve la respuesta automática.
    """
    try:
        response = process_email(db, request.email_body)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error procesando el correo: {str(e)}")
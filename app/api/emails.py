from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .deps import get_db
from services.email_orchestrator import process_emails_manually

router = APIRouter()

@router.post("/process-email-manual/",
    tags=["Email"]
)
def process_email_manual(db: Session = Depends(get_db)):
    """
    Realiza todo el proceso de recibir email, procesar peticion y dar respuesta final
    """
    return process_emails_manually(db)
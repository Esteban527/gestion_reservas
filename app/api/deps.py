from database import SessionLocal

def get_db():
    """
    Dependencia de FastAPI para obtener una sesión de BBDD.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
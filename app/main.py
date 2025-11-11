from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import user, book, reservation

# Crea las tablas en la BBDD (si no existen)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Gestion de reservas de libros",
    description="API para gestionar reservas de libros por email.",
)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", tags=["Health Check"])
def read_root():
    """ Verifica que la API esté funcionando. """
    return {"status": "ok", "message": "API para gestionar reservas funcionando"}

@app.get("/db-check", tags=["Health Check"])
def check_db_connection(db: Session = Depends(get_db)):
    """ 
    Verifica que la conexión a la BBDD esté funcionando.
    """
    try:
        # Ejecuta una consulta simple
        db.execute("SELECT 1")
        return {"status": "ok", "message": "Conexión a la base de datos exitosa."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error de conexión a BBDD: {e}")
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import user, book, reservation
from api.deps import get_db
from sqlalchemy import text
from api import books, reservations, emails

# Crea las tablas en la base de datos (si no existen)
try:
    Base.metadata.create_all(bind=engine)
except Exception as e:
    print(f"Error creando tablas: {e}")

app = FastAPI(
    title="Gestion de reservas de libros",
    description="API para gestionar reservas de libros por email.",
)

@app.get("/", tags=["Health Check"])
def root():
    """ Verifica que la API esté funcionando. """
    return {"status": "ok", "message": "API para gestionar reservas funcionando"}

@app.get("/db-check", tags=["Health Check"])
def check_db_connection(db: Session = Depends(get_db)):
    """ 
    Verifica que la conexión a la base de datos esté funcionando
    """
    try:
        # Ejecuta una consulta simple
        db.execute(text("SELECT 1"))
        return {"status": "ok", "message": "Conexión a la base de datos exitosa."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error de conexión a BBDD: {e}")
    
app.include_router(books.router)
app.include_router(reservations.router)
app.include_router(emails.router)
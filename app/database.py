from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings 

# Habla con la base de datos
engine = create_engine(settings.DATABASE_URL)

# Creador de sesiones
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Los modelos herdan de la base
Base = declarative_base()
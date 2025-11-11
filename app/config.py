import os
from dotenv import load_dotenv

# Carga el archivo .env (útil si corres sin Docker)
load_dotenv()

class Settings:
    """
    Almacena las configuraciones de la aplicación.
    Lee las variables de entorno al iniciar.
    """
    # Lee la variable de entorno que Docker o el .env le proveen
    DATABASE_URL: str = os.getenv("DATABASE_URL")
    
    # GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY")

settings = Settings()
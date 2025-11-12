import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """
    Almacena las configuraciones de la aplicación.
    Lee las variables de entorno al iniciar.
    """

    DATABASE_URL: str = os.getenv("DATABASE_URL")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY")

settings = Settings()
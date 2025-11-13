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
    AZURE_CLIENT_ID: str = os.getenv("AZURE_CLIENT_ID")
    AZURE_CLIENT_SECRET: str = os.getenv("AZURE_CLIENT_SECRET")
    MS_GRAPH_BASE_URL: str = "https://graph.microsoft.com/v1.0"

settings = Settings()
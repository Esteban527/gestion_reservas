from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from config import settings


class LLMIntent(BaseModel):
    """
    Define la intención principal y las entidades para el enrutamiento.
    """
    intent: str = Field(description="solo uno de los siguientes: RESERVAR, RENOVAR, ELIMINAR_RESERVA, ELIMINAR_LIBRO, LISTAR, REGISTRAR, OTRO.")
    book_title: str = Field(description="El título completo o parcial del libro solicitado.")
    user_email: str = Field(description="El email del usuario que realiza la solicitud.")
    reservation_id: int | None = Field(default=None, description="ID de reserva, si la solicitud es para renovar o eliminar.")
    author: str | None = Field(default=None, description="El autor del libro, si se proporciona.")
    published_date: str | None = Field(default=None, description="La fecha de publicación en formato YYYY-MM-DD, si se proporciona.")
    isbn: str | None = Field(default=None, description="El ISBN del libro, si se proporciona.")

parser = PydanticOutputParser(pydantic_object=LLMIntent)


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.2,
    google_api_key=settings.GEMINI_API_KEY
)

template = """
Eres un asistente de biblioteca experto en clasificar solicitudes de reservas.
Tu trabajo es analizar la solicitud del usuario y extraer su intención y entidades.
Las intenciones válidas son SOLAMENTE: RESERVAR, RENOVAR, ELIMINAR_RESERVA, ELIMINAR_LIBRO, LISTAR, REGISTRAR, OTRO.

Mapea sinónimos a intenciones:
- RESERVAR: reservar, pedir prestado, tomar, solicitar
- RENOVAR: renovar, extender, prorrogar
- ELIMINAR_RESERVA: eliminar reserva, cancelar reserva, devolver
- ELIMINAR_LIBRO: eliminar libro, quitar libro, borrar libro
- LISTAR: listar, ver, mostrar, qué libros hay, catálogo
- REGISTRAR: registrar, crear, agregar, añadir

Ejemplos:
- "Quiero reservar Cien años de soledad" → RESERVAR
- "Crea un libro nuevo llamado El Quijote" → REGISTRAR
- "¿Qué libros tienes?" → LISTAR
- "Elimina mi reserva del libro X" → ELIMINAR_RESERVA
- "Quita el libro Y del catálogo" → ELIMINAR_LIBRO
- "Quiero eliminar el libro Crónica de una muerte anunciada" → ELIMINAR_LIBRO
- "Borra el libro Z de la biblioteca" → ELIMINAR_LIBRO

Si la solicitud es confusa, usa OTRO.

Extrae toda la información relevante: título del libro, email del usuario, ID de reserva si aplica, autor, fecha de publicación, ISBN.
Si no se proporciona algún campo, déjalo como null.

Responde ÚNICAMENTE con un objeto JSON que se ajuste al formato.
Si falta el email del usuario, usa "no_enviado@biblioteca.com".

{format_instructions}

Solicitud del usuario: "{user_request}"
"""

prompt = PromptTemplate(
    template=template,
    input_variables=["user_request"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

def get_intent_and_entities(user_request: str) -> LLMIntent:
    """
    Procesa la solicitud del usuario en lenguaje natural para obtener 
    la intención y las entidades estructuradas.
    """
    chain = prompt | llm | parser

    if not settings.GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY no está configurada. Revise su archivo .env.")

    result = chain.invoke({"user_request": user_request})
    return result
from typing import Dict, Any
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from config import settings


response_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.2,  
    google_api_key=settings.GEMINI_API_KEY
)

response_template = """
Eres un asistente amable de una biblioteca. Responde de manera natural y amigable.
La respuesta debe comenzar describiendo la solicitud del usuario y luego presentar el resultado.

Ejemplos de respuestas:
- RESERVAR exitoso: "¡Hola! Veo que quieres reservar el libro 'X'. ¡Genial! La reserva se realizó exitosamente."
- REGISTRAR, CREAR o AGREGAR exitoso: "¡Hola! Solicitaste registrar el libro 'X'. ¡Perfecto! Ya está en nuestro catálogo."
- LISTAR, VER o MOSTRAR exitoso: "¡Claro! Me pediste la lista de libros. Aquí tienes: 'Libro1' de Autor1, 'Libro2' de Autor2."
- RENOVAR exitoso: "¡Hola! Querías renovar el libro 'X'. ¡Hecho! Tu reserva se extendió por 7 días más."
- ELIMINAR_RESERVA exitoso: "¡Hola! Solicitaste eliminar la reserva del libro 'X'. Listo, cancelé tu reserva."
- ELIMINAR_LIBRO exitoso: "¡Hola! Solicitaste eliminar el libro 'X' del catálogo. ¡Hecho! Ya no está disponible."
- Error general: "¡Hola! Tu solicitud fue 'X' el libro 'Y'. Lo siento, hubo un problema. ¿Puedes intentarlo de nuevo?"

Ahora, genera una respuesta para:
Intención del usuario: {intent}
Estado de la operación: {status}
Título del libro: {book_title}
Mensaje adicional: {message}
Datos extra: {extra_data}

Genera una respuesta corta y amable en español, adaptada al contexto.
"""

response_prompt = PromptTemplate(
    template=response_template,
    input_variables=["intent", "status", "book_title", "message", "extra_data"]
)

def generate_response(intent: str, result: Dict[str, Any]) -> str:
    """
    Genera una respuesta natural y amigable usando LLM con few-shot examples.
    """
    status = result.get("status", "error")
    book_title = result.get("book_title", "el libro solicitado")
    message = result.get("message", "")

    # Para LISTAR, formatear la lista de libros
    if intent == "LISTAR" and result.get("books"):
        books = result["books"]
        if books:
            book_list = "\n".join([f"* **{b.title}** de {b.author}" for b in books])
            extra_data = f"Aquí tienes todos los libros disponibles:\n{book_list}"
        else:
            extra_data = "Por ahora no tenemos libros registrados."
    else:
        extra_data = ""

    chain = response_prompt | response_llm

    response = chain.invoke({
        "intent": intent,
        "status": status,
        "book_title": book_title,
        "message": message,
        "extra_data": extra_data
    })
    return response.content.strip()

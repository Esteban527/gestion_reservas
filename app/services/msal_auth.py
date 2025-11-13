import os
import msal
# Ya no necesitamos webbrowser aquí
from config import settings

AUTHORITY = "https://login.microsoftonline.com/common/"
SCOPES = ["User.Read", "Mail.ReadWrite", "Mail.Send"]

client = msal.ConfidentialClientApplication(
    client_id=settings.AZURE_CLIENT_ID,
    client_credential=settings.AZURE_CLIENT_SECRET,
    authority=AUTHORITY
)

def get_access_token():
    """
    Obtiene un nuevo token de acceso usando el refresh_token guardado.
    """
    if not os.path.exists('refresh_token.txt'):
        # Si no lo encuentra se debe ejecutar el script get_token.py
        raise Exception("refresh_token.txt no encontrado. Por favor, ejecute el script get_token.py primero.")
    
    with open('refresh_token.txt', 'r') as file:
        refresh_token = file.read().strip()

    # Obtiene un nuevo token de acceso silenciosamente
    token_response = client.acquire_token_by_refresh_token(
        refresh_token=refresh_token,
        scopes=SCOPES
    )
    
    if 'access_token' not in token_response:
        # Esto puede fallar si el token expiró/revocó
        raise Exception(f"Error al refrescar el token: {token_response.get('error_description')}")
    
    # Guarda el nuevo refresh token (pueden rotar)
    if 'refresh_token' in token_response:
        with open('refresh_token.txt', 'w') as file:
            file.write(token_response['refresh_token'])
            
    return token_response['access_token']
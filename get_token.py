import os
import msal
import webbrowser
from dotenv import load_dotenv

load_dotenv()
CLIENT_ID = os.getenv("AZURE_CLIENT_ID")
CLIENT_SECRET = os.getenv("AZURE_CLIENT_SECRET")
# Asumimos que AZURE_TENANT_ID está configurado, pero usamos 'common'
# para cuentas personales @outlook.com, que es el flujo más flexible.
AUTHORITY = "https://login.microsoftonline.com/common/" 
SCOPES = ["User.Read", "Mail.ReadWrite", "Mail.Send"] # Permisos delegados

client = msal.ConfidentialClientApplication(
    client_id=CLIENT_ID,
    client_credential=CLIENT_SECRET,
    authority=AUTHORITY
)

def get_token_manually():
    print("--- INICIANDO FLUJO DE AUTORIZACIÓN MANUAL ---")
    
    auth_request_url = client.get_authorization_request_url(
        scopes=SCOPES, 
        redirect_uri="http://localhost:8000" 
    )
    
    webbrowser.open(auth_request_url)
    
    # 1. Pedir el código en la terminal
    authorization_code = input("COPIA la URL de redirección (localhost:8000/?code=...) \ny pega el código 'code=' aquí: ")

    if not authorization_code:
        raise Exception("Código de autorización vacío.")

    # 2. Intercambiar el código por un token
    token_response = client.acquire_token_by_authorization_code(
        code=authorization_code.split("code=")[1].split("&")[0],
        scopes=SCOPES,
        redirect_uri="http://localhost:8000"
    )

    if 'refresh_token' not in token_response:
        raise Exception(f"Error: No se pudo obtener el refresh_token. {token_response.get('error_description')}")

    # 3. Guarda el refresh_token para la aplicación
    with open('refresh_token.txt', 'w') as file:
        file.write(token_response['refresh_token'])

    print(f"¡Éxito! refresh_token.txt guardado en la raíz del proyecto.")

if __name__ == "__main__":
    if os.path.exists('refresh_token.txt'):
        print("El archivo refresh_token.txt ya existe. Si deseas renovarlo, bórralo primero.")
    else:
        get_token_manually()
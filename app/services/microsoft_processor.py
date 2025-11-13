import httpx
from services.msal_auth import get_access_token
from config import settings


def fetch_unread_emails(token: str):
    """
    Busca correos no leídos en el buzón personal (usando /me).
    """
    headers = {'Authorization': 'Bearer ' + token}
    endpoint = f'{settings.MS_GRAPH_BASE_URL}/me/messages?$filter=isRead eq false'

    with httpx.Client() as client:
        response = client.get(endpoint, headers=headers)
        response.raise_for_status()

        return response.json().get('value', [])

def send_reply(token: str, message_id: str, response_body: str):
    """
    Envía una respuesta al correo.
    """
    headers = {'Authorization': 'Bearer ' + token}
    endpoint = f'{settings.MS_GRAPH_BASE_URL}/me/messages/{message_id}/reply'

    reply_payload = {"comment": response_body}

    with httpx.Client() as client:
        response = client.post(endpoint, headers=headers, json=reply_payload)
        response.raise_for_status()

def mark_as_read(token: str, message_id: str):
    """
    Marca un correo como leído.
    """
    headers = {'Authorization': 'Bearer ' + token}
    endpoint = f'{settings.MS_GRAPH_BASE_URL}/me/messages/{message_id}'
    patch_payload = {"isRead": True}

    with httpx.Client() as client:
        response = client.patch(endpoint, headers=headers, json=patch_payload)
        response.raise_for_status()
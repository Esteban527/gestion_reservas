from services import content_processor, microsoft_processor, msal_auth

def process_emails_manually(db):
    """
    Procesa emails manualmente.

    Parámetros:
    - db: Sesión de base de datos

    Retorna:
    - Dict con resultado del procesamiento
    """

    # Obteniendo Token
    try:
        access_token = msal_auth.get_access_token()
    except Exception as e:
        return {"error": "Fallo al obtener el token", "detalle": str(e)}

    print("--- Token obtenido. Leyendo correos... ---")

    try:
        # Lee los correos
        unread_emails = microsoft_processor.fetch_unread_emails(access_token)
        if not unread_emails:
            return {"status": "OK", "message": "No hay correos nuevos."}
    except Exception as e:
        return {"error": "Fallo al leer correos", "detalle": str(e)}

    print(f"--- Se encontraron {len(unread_emails)} correos. Procesando... ---")

    processed_count = 0
    for email in unread_emails:
        try:
            sender_email = email['from']['emailAddress']['address']
            email_body = email['body']['content']
            message_id = email['id']

            # Llama al procesador de contenido
            response_text = content_processor.process_email(
                db,
                sender_email,
                email_body
            )

            # Envía la respuesta y marca como leído
            microsoft_processor.send_reply(access_token, message_id, response_text)
            microsoft_processor.mark_as_read(access_token, message_id)
            processed_count += 1

        except Exception as e:
            print(f"Error procesando email {email.get('id')}: {e}")

    return {"status": "OK", "message": f"Procesados {processed_count} de {len(unread_emails)} correos."}

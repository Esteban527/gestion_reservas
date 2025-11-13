# Gestión de Reservas de Libros por Correo Electrónico

Sistema inteligente que procesa solicitudes de biblioteca vía email usando IA.

##  Inicio Rápido

### 1. Clona y configura
```bash
git clone <url-del-repo>
cd gestion_reservas
```

Crea un archivo `.env` con:
```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=tu_password_seguro
POSTGRES_DB=biblioteca_db
DATABASE_URL=postgresql://postgres:tu_password_seguro@postgres/biblioteca_db
GEMINI_API_KEY=tu_api_key_de_gemini
AZURE_CLIENT_ID="tu_client_id"
AZURE_CLIENT_SECRET="tu_client_secretT"
```

### 2. Ejecuta con Docker
```bash
docker-compose up --build
```

### 3. Accede a la documentacion swagger
- **Docs**: http://localhost:8000/docs

## 📧 Uso del Sistema

### Procesar solicitud por email
```bash
curl -X POST "http://localhost:8000/process-email" \
  -H "Content-Type: application/json" \
  -d '{"email_body": "Quiero reservar el libro x con email user@email.com"}'
```

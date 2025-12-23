# Taller API - Backend

## Requisitos
- Python 3.10+
- virtualenv (opcional, pero recomendado)

## Instalación

1. Clonar el repositorio:
    
    git clone https://github.com/tu-usuario/taller-api.git
    cd taller-api

2. Crear entorno virtual y activarlo:

    python3 -m venv venv
    source venv/bin/activate  # Linux / Mac
    venv\Scripts\activate     # Windows

3. Instalar dependencias:

    pip install -r requirements.txt

4. Configurar variables de entorno:

Crear .env en la raíz del proyecto con:

    DATABASE_URL=sqlite:///./taller.db
    SECRET_KEY=super-secret-key
    ALGORITHM=HS256
    ACCESS_TOKEN_EXPIRE_MINUTES=60

5. Levantar el servidor:

    uvicorn app.main:app --reload

6. Abrir en el navegador:

    http://127.0.0.1:8000
    http://127.0.0.1:8000/docs → Swagger UI para probar endpoints

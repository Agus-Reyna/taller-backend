from fastapi import FastAPI
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
from app.api.routes import auth, client, vehicle, appointment, service

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(client.router)
app.include_router(vehicle.router)
app.include_router(appointment.router)
app.include_router(service.router)

@app.get("/")
def read_root():
    return {
        "status": "ok",
        "database_url": settings.DATABASE_URL
    }

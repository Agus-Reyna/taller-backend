from fastapi import FastAPI
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
from app.api.routes import auth, client, vehicle, appointment, service
from fastapi.middleware.cors import CORSMiddleware
from app.db.init_db import create_initial_admin

app = FastAPI()

Base.metadata.create_all(bind=engine)

create_initial_admin()

origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List
from app.schemas.service import ServiceRead

# Schema para crear appointment
class AppointmentCreate(BaseModel):
    client_id: int | None = None
    vehicle_id: int
    mechanic_id: int | None = None
    date_time: datetime

# Schema para leer appointment
class AppointmentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    client_id: int | None = None
    vehicle_id: int
    mechanic_id: int | None = None
    date_time: datetime
    status: str
    created_at: datetime
    updated_at: datetime
    services: List[ServiceRead] = []

# Schema para actualizar appointment
class AppointmentUpdate(BaseModel):
    client_id: int | None = None
    vehicle_id: int | None = None
    mechanic_id: int | None = None
    date_time: datetime int | None = None
    status: str | None = None

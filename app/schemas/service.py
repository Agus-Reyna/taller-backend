from pydantic import BaseModel, ConfigDict
from datetime import datetime

# Schema para crear service
class ServiceCreate(BaseModel):
    appointment_id: int
    description: str
    price: float | None = None
    duration: int | None = None

# Schema para leer service
class ServiceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    appointment_id: int
    description: str
    price: float | None = None
    duration: int | None = None
    created_at: datetime
    updated_at: datetime

# Schema para actualizar service
class ServiceUpdate(BaseModel):
    description: str | None = None
    price: float | None = None
    duration: int | None = None

from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime

# Schema para crear cliente
class ClientCreate(BaseModel):
    name: str
    cellphone: str
    email: EmailStr | None = None

# Schema para leer cliente 
class ClientRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: str
    cellphone: str
    email: EmailStr | None = None
    created_at: datetime
    updated_at: datetime

# Schema para actualizar cliente 
class ClientUpdate(BaseModel):
    name: str | None = None
    cellphone: str | None = None
    email: EmailStr | None = None

from pydantic import BaseModel, EmailStr, ConfigDict

# Schema para crear usuario
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str | None = None

# Schema para leer usuario (sin password)
class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    full_name: str | None = None
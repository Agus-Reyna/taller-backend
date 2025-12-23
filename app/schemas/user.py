from pydantic import BaseModel, EmailStr

# Schema para crear usuario
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str | None = None

# Schema para leer usuario (sin password)
class UserRead(BaseModel):
    id: int
    email: EmailStr
    full_name: str | None = None

    class Config:
        orm_mode = True

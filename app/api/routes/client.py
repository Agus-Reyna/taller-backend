from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from pydantic import EmailStr
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.client import Client
from app.models.vehicle import Vehicle
from app.schemas.client import ClientCreate, ClientRead, ClientUpdate
from app.schemas.vehicle import VehicleRead
from app.core.security import get_current_user

router = APIRouter(prefix="/clients", tags=["Clients"])

@router.post("/", response_model=ClientRead, status_code=201)
def create_client(
    client: ClientCreate, 
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
) -> ClientRead:
    existing_client = db.query(Client).filter(Client.cellphone == client.cellphone).first()
    if existing_client:
        raise HTTPException(status_code=400, detail="Cellphone already registered")
    
    if client.email:
        existing_email = db.query(Client).filter(Client.email == client.email).first()
        if existing_email:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    db_client = Client(
        name=client.name,
        cellphone=client.cellphone,
        email=client.email
    )
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client

@router.get("/", response_model=List[ClientRead])
def list_clients(
    db: Session = Depends(get_db),
    name: Optional[str] = None,
    cellphone: Optional[str] = None,
    email: Optional[EmailStr] = None,
    created_at: Optional[datetime] = None,
    updated_at: Optional[datetime] = None,
    limit: int = 100,
    offset: int = 0
) -> List[ClientRead]:

    query = db.query(Client)

    if name:
        query = query.filter(Client.name.ilike(f"%{name}%"))
    if cellphone:
        query = query.filter(Client.cellphone == cellphone)
    if email:
        query = query.filter(Client.email == email)
    if created_at:
        query = query.filter(Client.created_at == created_at)
    if updated_at:
        query = query.filter(Client.updated_at == updated_at)

    clients = query.order_by(Client.id).offset(offset).limit(limit).all()
    return clients

@router.get("/{id}", response_model=ClientRead)
def get_client(
    id: int,
    db: Session = Depends(get_db)
) -> ClientRead:
    client = db.query(Client).filter(Client.id == id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    return client

@router.patch("/{id}", response_model=ClientRead)
def update_client(
    id: int,
    client_update: ClientUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
) -> ClientRead:
    client = db.query(Client).filter(Client.id == id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    update_data = client_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(client, key, value)

    db.commit()
    db.refresh(client)
    return client

@router.delete("/{id}", status_code=204)
def delete_client(
    id: int, 
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    client = db.query(Client).filter(Client.id == id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    db.delete(client)
    db.commit()
    return

@router.get("/{client_id}/vehicles", response_model=List[VehicleRead])
def list_client_vehicles(
    client_id: int,
    db: Session = Depends(get_db)
) -> List[VehicleRead]:
    client = db.query(Client).filter(Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    return client.vehicles

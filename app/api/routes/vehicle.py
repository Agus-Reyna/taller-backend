from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.vehicle import Vehicle
from app.models.client import Client
from app.models.appointment import Appointment
from app.schemas.vehicle import VehicleCreate, VehicleRead, VehicleUpdate
from app.schemas.appointment import AppointmentRead
from app.core.security import get_current_user


router = APIRouter(prefix="/vehicles", tags=["Vehicles"])

@router.post("/", response_model=VehicleRead, status_code=201)
def create_vehicle(
    vehicle: VehicleCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
) -> VehicleRead:

    existing_client = db.query(Client).filter(Client.id == vehicle.client_id).first()
    if not existing_client:
        raise HTTPException(status_code=404, detail="Client not found")
    existing_vehicle = db.query(Vehicle).filter(Vehicle.plate == vehicle.plate).first()
    if existing_vehicle:
        raise HTTPException(status_code=400, detail="Plate already registered")
    
    db_vehicle = Vehicle(
        client_id=vehicle.client_id,
        brand=vehicle.brand,
        model=vehicle.model,
        year=vehicle.year,
        plate=vehicle.plate
    )
    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle

@router.get("/", response_model=List[VehicleRead])
def list_vehicles(
    db: Session = Depends(get_db),
    client_id: Optional[int] = None,
    brand: Optional[str] = None,
    model: Optional[str] = None,
    year: Optional[int] = None,
    plate: Optional[str] = None,
    limit: int = 100,
    offset: int = 0
) -> List[VehicleRead]:

    query = db.query(Vehicle)

    if client_id:
        query = query.filter(Vehicle.client_id == client_id)
    if brand:
        query = query.filter(Vehicle.brand.ilike(f"%{brand}%"))
    if model:
        query = query.filter(Vehicle.model.ilike(f"%{model}%"))
    if year:
        query = query.filter(Vehicle.year == year)
    if plate:
        query = query.filter(Vehicle.plate == plate)

    query = query.order_by(Vehicle.id)
    vehicles = query.offset(offset).limit(limit).all()
    return vehicles

@router.get("/{id}", response_model=VehicleRead)
def get_vehicle(
    id: int,
    db: Session = Depends(get_db)
) -> VehicleRead:
    vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

@router.patch("/{id}", response_model=VehicleRead)
def update_vehicle(
    id: int,
    vehicle_update: VehicleUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
) -> VehicleRead:
    vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    
    update_data = vehicle_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(vehicle, key, value)

    db.commit()
    db.refresh(vehicle)
    return vehicle

@router.delete("/{id}", status_code=204)
def delete_vehicle(
    id: int, 
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    
    db.delete(vehicle)
    db.commit()
    return

@router.get("/{vehicle_id}/appointments", response_model=List[AppointmentRead])
def list_vehicle_appointments(
    vehicle_id: int,
    db: Session = Depends(get_db)
):
    appointments = db.query(Appointment).filter(Appointment.vehicle_id == vehicle_id).all()
    if not appointments:
        raise HTTPException(status_code=404, detail="No appointments found for this vehicle")
    return appointments
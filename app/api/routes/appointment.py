from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.appointment import Appointment
from app.models.vehicle import Vehicle
from app.schemas.appointment import AppointmentCreate, AppointmentRead, AppointmentUpdate
from app.core.security import get_current_user

router = APIRouter(prefix="/appointments", tags=["Appointments"])

@router.post("/", response_model=AppointmentRead, status_code=201)
def create_appointment(
    appointment: AppointmentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
) -> AppointmentRead:
    vehicle = db.query(Vehicle).filter(Vehicle.id == appointment.vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    db_appointment = Appointment(
        client_id=appointment.client_id,
        vehicle_id=appointment.vehicle_id,
        mechanic_id=appointment.mechanic_id,
        date_time=appointment.date_time,
        status="pending",
    )
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

@router.get("/", response_model=List[AppointmentRead])
def list_appointments(
    db: Session = Depends(get_db),
    client_id: Optional[int] = None,
    vehicle_id: Optional[int] = None,
    mechanic_id: Optional[int] = None,
    date_time: Optional[datetime] = None,
    status: Optional[str] = None,
    limit: int = 100,
    offset: int = 0
) -> List[AppointmentRead]:
    query = db.query(Appointment)
    if client_id:
        query = query.filter(Appointment.client_id == client_id)
    if vehicle_id:
        query = query.filter(Appointment.vehicle_id == vehicle_id)
    if mechanic_id:
        query = query.filter(Appointment.mechanic_id == mechanic_id)
    if date_time:
        query = query.filter(Appointment.date_time == date_time)
    if status:
        query = query.filter(Appointment.status == status)
    
    appointments = query.offset(offset).limit(limit).all()
    return appointments

@router.get("/{id}", response_model=AppointmentRead)
def get_appointment(
    id: int, 
    db: Session = Depends(get_db)
) -> AppointmentRead:
    appointment = db.query(Appointment).filter(Appointment.id == id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appointment

@router.patch("/{id}", response_model=AppointmentRead)
def update_appointment(
    id: int,
    appointment_update: AppointmentUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
) -> AppointmentRead:
    appointment = db.query(Appointment).filter(Appointment.id == id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    update_data = appointment_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(appointment, key, value)
    
    db.commit()
    db.refresh(appointment)
    return appointment

@router.delete("/{id}", status_code=204)
def delete_appointment(
    id: int, 
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    appointment = db.query(Appointment).filter(Appointment.id == id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")
    db.delete(appointment)
    db.commit()
    return

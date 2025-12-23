from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.service import Service
from app.models.appointment import Appointment
from app.schemas.service import ServiceCreate, ServiceRead, ServiceUpdate
from app.core.security import get_current_user

router = APIRouter(prefix="/services", tags=["Services"])

@router.post("/", response_model=ServiceRead, status_code=201)
def create_service(
    service: ServiceCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
) -> ServiceRead:
    appointment = db.query(Appointment).filter(Appointment.id == service.appointment_id).first()
    if not appointment:
        raise HTTPException(status_code=404, detail="Appointment not found")

    db_service = Service(
        appointment_id=service.appointment_id,
        description=service.description,
        price=service.price
    )
    db.add(db_service)
    db.commit()
    db.refresh(db_service)
    return db_service

@router.get("/", response_model=List[ServiceRead])
def list_services(
    db: Session = Depends(get_db),
    description: Optional[str] = None,
    limit: int = 100,
    offset: int = 0
) -> List[ServiceRead]:
    query = db.query(Service)
    if description:
        query = query.filter(Service.description.ilike(f"%{description}%"))
    services = query.offset(offset).limit(limit).all()
    return services

@router.get("/{id}", response_model=ServiceRead)
def get_service(
    id: int,
    db: Session = Depends(get_db)
) -> ServiceRead:
    service = db.query(Service).filter(Service.id == id).first()
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    return service

@router.patch("/{id}", response_model=ServiceRead)
def update_service(
    id: int,
    service_update: ServiceUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
) -> ServiceRead:
    service = db.query(Service).filter(Service.id == id).first()
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    update_data = service_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(service, key, value)
    
    db.commit()
    db.refresh(service)
    return service

@router.delete("/{id}", status_code=204)
def delete_service(
    id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    service = db.query(Service).filter(Service.id == id).first()
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    db.delete(service)
    db.commit()
    return

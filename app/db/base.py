from sqlalchemy.orm import declarative_base

Base = declarative_base()

from app.models.user import User
from app.models.client import Client
from app.models.vehicle import Vehicle
from app.models.appointment import Appointment
from app.models.service import Service
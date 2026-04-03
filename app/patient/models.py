# patient/models.py

from sqlalchemy import Column, Integer, String, ForeignKey
from db.base import Base


class Patient(Base):
    __tablename__ = "patients"

    id        = Column(Integer, primary_key=True, index=True)
    user_id   = Column(Integer, ForeignKey("users.id"), unique=True)  # login link
    doctor_id = Column(Integer, ForeignKey("users.id"))
    name      = Column(String)
    phone     = Column(String)
    address   = Column(String)
from sqlalchemy import Column, Integer, String, ForeignKey
from db.base import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    phone = Column(String)
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
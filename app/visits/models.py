from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from db.base import Base

class Visit(Base):
    __tablename__ = "visits"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))

    symptoms = Column(String)
    diagnosis = Column(String)
    prescription = Column(String)
    notes = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)
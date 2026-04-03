# visits/models.py

from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from db.base import Base


class Visit(Base):
    __tablename__ = "visits"

    id           = Column(Integer, primary_key=True, index=True)
    patient_id   = Column(Integer, ForeignKey("patients.id"))
    doctor_id    = Column(Integer, ForeignKey("users.id"))
    date         = Column(Date)
    symptoms     = Column(Text)
    diagnosis    = Column(Text)
    notes        = Column(Text)


class Prescription(Base):
    __tablename__ = "prescriptions"

    id            = Column(Integer, primary_key=True, index=True)
    visit_id      = Column(Integer, ForeignKey("visits.id"))
    medicine_name = Column(String)
    dosage        = Column(String)
    frequency     = Column(String)
    instructions  = Column(Text)
# visits/schemas.py

from pydantic import BaseModel
from datetime import date
from typing import Optional


class PrescriptionCreate(BaseModel):
    medicine_name : str
    dosage        : str
    frequency     : str
    instructions  : Optional[str] = None


class PrescriptionOut(BaseModel):
    id            : int
    medicine_name : str
    dosage        : str
    frequency     : str
    instructions  : Optional[str]

    class Config:
        from_attributes = True


class VisitCreate(BaseModel):
    patient_id    : int
    date          : date
    symptoms      : Optional[str] = None
    diagnosis     : Optional[str] = None
    notes         : Optional[str] = None
    prescriptions : list[PrescriptionCreate] = []


class VisitOut(BaseModel):
    id            : int
    patient_id    : int
    doctor_id     : int
    date          : date
    symptoms      : Optional[str]
    diagnosis     : Optional[str]
    notes         : Optional[str]
    prescriptions : list[PrescriptionOut] = []

    class Config:
        from_attributes = True
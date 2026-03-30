from pydantic import BaseModel
from datetime import datetime

class VisitCreate(BaseModel):
    patient_id: int
    symptoms: str
    diagnosis: str
    prescription: str
    notes: str
    

class VisitOut(BaseModel):
    id: int
    patient_id: int
    symptoms: str
    diagnosis: str
    prescription: str
    notes: str
    created_at: datetime

    class Config:
        from_attributes = True

class PrescriptionCreate(BaseModel):
    visit_id: int
    medicine_name: str
    dosage: str
    frequency: str
    duration: str
    instructions: str

class PrescriptionOut(BaseModel):
    id: int
    visit_id: int
    medicine_name: str
    dosage: str
    frequency: str
    duration: str
    instructions: str

    class Config:
        from_attributes = True

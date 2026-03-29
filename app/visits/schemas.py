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
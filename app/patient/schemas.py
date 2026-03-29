from pydantic import BaseModel

class PatientCreate(BaseModel):
    name: str
    phone: str
    address:str

class PatientOut(BaseModel):
    id: int
    name: str
    phone: str
    address:str

    class Config:
        from_attributes = True
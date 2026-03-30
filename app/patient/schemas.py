from pydantic import BaseModel,EmailStr

class PatientCreate(BaseModel):
    name: str
    phone: str
    address:str

class PatientOut(BaseModel):
   
    name: str
    phone: str
    address:str

    class Config:
        from_attributes = True

class patientLogin(BaseModel):
    id:int
    name:str
    

class PatientMe(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True
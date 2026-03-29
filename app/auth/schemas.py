from pydantic import BaseModel, EmailStr

class DoctorCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class DoctorResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        orm_mode = True

class DoctorLogin(BaseModel):
    email: EmailStr
    password: str

class DoctorOut(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True
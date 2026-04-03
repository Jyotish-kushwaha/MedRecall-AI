# patient/schemas.py

from pydantic import BaseModel, EmailStr
from typing import Optional


class PatientCreate(BaseModel):
    name     : str
    phone    : str
    address  : str
    email    : EmailStr   # for login
    password : str        # doctor sets a default password for patient


class PatientOut(BaseModel):
    id      : int
    name    : str
    phone   : str
    address : str
    email   : Optional[str] = None

    class Config:
        from_attributes = True


class PatientMe(BaseModel):
    id    : int
    name  : str
    email : EmailStr
    role  : str

    class Config:
        from_attributes = True
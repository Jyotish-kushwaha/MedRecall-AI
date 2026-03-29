from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.deps import get_db
from auth import schemas, service
from auth.schemas import DoctorResponse

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=DoctorResponse)
def register(doctor: schemas.DoctorCreate, db: Session = Depends(get_db)):
    user = service.register_doctor(db, doctor)
    if not user:
        raise HTTPException(status_code=400, detail="Email already exists")
    return user


@router.post("/login")
def login(doctor: schemas.DoctorLogin, db: Session = Depends(get_db)):
    token = service.login_doctor(db, doctor)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": token}
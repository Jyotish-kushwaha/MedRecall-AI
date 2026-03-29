from sqlalchemy.orm import Session
from auth import models, schemas
from passlib.context import CryptContext
import jwt
from datetime import datetime, timedelta

import hashlib
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    # SHA-256 hex = 64 chars = 64 bytes, always under bcrypt's 72-byte limit
    pre_hashed = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return pwd_context.hash(pre_hashed)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    pre_hashed = hashlib.sha256(plain_password.encode("utf-8")).hexdigest()
    return pwd_context.verify(pre_hashed, hashed_password)

SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"




def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(hours=1)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def register_doctor(db: Session, doctor: schemas.DoctorCreate):
    existing = db.query(models.Doctor).filter(models.Doctor.email == doctor.email).first()
    if existing:
        return None

    new_doc = models.Doctor(
        name=doctor.name,
        email=doctor.email,
        password=hash_password(doctor.password)
    )

    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    return new_doc


def login_doctor(db: Session, doctor: schemas.DoctorLogin):
    user = db.query(models.Doctor).filter(models.Doctor.email == doctor.email).first()
    if not user:
        return None

    if not verify_password(doctor.password, user.password):
        return None

    token = create_access_token({"sub": user.email})
    return token
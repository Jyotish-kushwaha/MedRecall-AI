# from sqlalchemy.orm import Session
# from auth import models, schemas
# from jose import jwt
# from datetime import datetime, timedelta
# from pwdlib import PasswordHash

# # 🔐 Password hashing (Argon2)
# password_hash = PasswordHash.recommended()

# def hash_password(password: str) -> str:
#     return password_hash.hash(password)

# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     return password_hash.verify(plain_password, hashed_password)


# # 🔑 JWT Config
# SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
# ALGORITHM = "HS256"


# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(hours=1)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# # 👨‍⚕️ Register
# def register_doctor(db: Session, doctor: schemas.DoctorCreate):
#     existing = db.query(models.Doctor).filter(models.Doctor.email == doctor.email).first()
#     if existing:
#         return None

#     new_doc = models.Doctor(
#         name=doctor.name,
#         email=doctor.email,
#         password=hash_password(doctor.password)
#     )

#     db.add(new_doc)
#     db.commit()
#     db.refresh(new_doc)
#     return new_doc


# # 🔐 Login
# def login_doctor(db: Session, doctor: schemas.DoctorLogin):
#     user = db.query(models.Doctor).filter(models.Doctor.email == doctor.email).first()
#     if not user:
#         return None

#     if not verify_password(doctor.password, user.password):
#         return None

#     token = create_access_token({"sub": user.email})
#     return token










# ---------------------------------
# auth/service.py

from sqlalchemy.orm import Session
from auth import models, schemas
from auth.security import hash_password, verify_password, create_access_token


def register_user(db: Session, user: schemas.UserCreate):
    existing = db.query(models.User).filter(models.User.email == user.email).first()
    if existing:
        return None

    hashed_pwd = hash_password(user.password)

    new_user = models.User(
        name=user.name,
        email=user.email,
        password=hashed_pwd,
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(db: Session, user: schemas.UserLogin):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    if not db_user:
        return None

    if not verify_password(user.password, db_user.password):
        return None

    token = create_access_token({
        "user_id": db_user.id,
        "role": db_user.role   # 🔥 IMPORTANT
    })

    return token
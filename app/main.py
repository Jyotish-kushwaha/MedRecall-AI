# main.py

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from db.deps import get_db
from db.base import Base
from db.sessions import engine

from auth.routes import router
from doctor.routes import router as doctor_router
from patient.routes import router as patient_router

# Import all models so SQLAlchemy creates their tables
import auth.models     # noqa → users table
import patient.models  # noqa → patients table
import visits.models   # noqa → visits + prescriptions tables

app = FastAPI(title="MediRecall AI")


@app.get("/")
def root():
    return {"message": "AI Medical Assistant Running"}


@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    return {"status": "DB Connected"}


Base.metadata.create_all(bind=engine)

app.include_router(router)
app.include_router(doctor_router)
app.include_router(patient_router)
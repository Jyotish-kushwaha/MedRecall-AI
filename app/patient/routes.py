from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.deps import get_db
from patient import schemas, service
from core.security import get_current_doctor

router = APIRouter(prefix="/patients", tags=["Patients"])


@router.post("/add")
def add_patient(
    patient: schemas.PatientCreate,
    db: Session = Depends(get_db),
    doctor = Depends(get_current_doctor)
):
    return service.create_patient(db, patient, doctor.id)


@router.get("/")
def get_all_patients(
    db: Session = Depends(get_db),
    doctor = Depends(get_current_doctor)
):
    return service.get_patients(db, doctor.id)
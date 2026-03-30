from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db.deps import get_db
from core.deps import require_doctor

from patient import schemas as patient_schemas
from patient import service as patient_service

from visits import schemas as visit_schemas
from visits import service as visit_service

router = APIRouter(prefix="/doctor", tags=["Doctor"])

@router.post("/patients/add")
def add_patient(
    patient: patient_schemas.PatientCreate,
    db: Session = Depends(get_db),
    doctor = Depends(require_doctor)
):
    return patient_service.create_patient(db, patient, doctor.id)


@router.get("/patients")
def get_patients(
    db: Session = Depends(get_db),
    doctor = Depends(require_doctor)
):
    return patient_service.get_patients(db, doctor.id)


@router.post("/visits")
def add_visit(
    visit: visit_schemas.VisitCreate,
    db: Session = Depends(get_db),
    doctor = Depends(require_doctor)
):
    return visit_service.create_visit(db, visit, doctor.id)

@router.get("/visits/{patient_id}")
def get_visit_history(
    patient_id: int,
    db: Session = Depends(get_db),
    doctor = Depends(require_doctor)
):
    return visit_service.get_visit_history(db, patient_id, doctor.id)



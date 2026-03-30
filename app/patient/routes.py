from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.deps import get_db
from patient import schemas, service
from core.deps import require_patient
from visits.models import Visit
from patient.schemas import PatientMe 


router = APIRouter(prefix="/patients", tags=["Patients"])


@router.post("/add")
def add_patient(
    patient: schemas.PatientCreate,
    db: Session = Depends(get_db),
    doctor = Depends(require_patient)
):
    return service.create_patient(db, patient, doctor.id)


@router.get("/get_all")
def get_all_patients(
    db: Session = Depends(get_db),
    doctor = Depends(require_patient)
):
    return service.get_patients(db, doctor.id)



# 👤 Get logged-in patient info
@router.get("/me",response_model=PatientMe)
def get_me(patient = Depends(require_patient)):
    return patient


# 📜 Get patient visit history
@router.get("/visits")
def get_my_visits(
    db: Session = Depends(get_db),
    patient = Depends(require_patient)
):
    visits = db.query(Visit).filter(Visit.patient_id == patient.id).all()
    return visits


# 💊 Get prescriptions (IMPORTANT FEATURE)
# @router.get("/prescriptions")
# def get_my_prescriptions(
#     db: Session = Depends(get_db),
#     patient = Depends(require_patient)
# ):
#     prescriptions = (
#         db.query(Prescription)
#         .join(Visit, Prescription.visit_id == Visit.id)
#         .filter(Visit.patient_id == patient.id)
#         .all()
#     )

#     return prescriptions
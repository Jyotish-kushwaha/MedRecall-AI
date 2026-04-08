# doctor/routes.py

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from db.deps import get_db
from core.deps import require_doctor

from patient import schemas as patient_schemas
from patient import service as patient_service
from patient.models import Patient

from visits import schemas as visit_schemas
from visits import service as visit_service

from rag.ingest import ingest_patient

router = APIRouter(prefix="/doctor", tags=["Doctor"])


# ── Add a patient ─────────────────────────────────────────────────

@router.post("/patients/add")
def add_patient(
    patient: patient_schemas.PatientCreate,
    db: Session = Depends(get_db),
    doctor=Depends(require_doctor)
):
    return patient_service.create_patient(db, patient, doctor.id)


# ── See all patients ──────────────────────────────────────────────

@router.get("/patients")
def get_patients(
    db: Session = Depends(get_db),
    doctor=Depends(require_doctor)
):
    return patient_service.get_patients(db, doctor.id)


# ── Log a new visit (with prescriptions) ─────────────────────────

@router.post("/visits/add", response_model=visit_schemas.VisitOut)
def add_visit(
    visit: visit_schemas.VisitCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    doctor=Depends(require_doctor)
):
    new_visit = visit_service.create_visit(db, visit, doctor.id)
    background_tasks.add_task(ingest_patient, db, new_visit.patient_id)
    return new_visit


# ── Chatbot: last visit by patient_id only ────────────────────────

@router.get("/chatbot/last-visit/{patient_id}", response_model=visit_schemas.VisitOut)
def chatbot_last_visit(
    patient_id: int,
    db: Session = Depends(get_db),
    doctor=Depends(require_doctor)
):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail=f"Patient {patient_id} not found")

    return visit_service.get_last_visit(db, patient_id)
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.deps import get_db
from visits import schemas, service
from core.security import get_current_doctor

router = APIRouter(prefix="/visits", tags=["Visits"])


@router.post("/")
def add_visit(
    visit: schemas.VisitCreate,
    db: Session = Depends(get_db),
    doctor = Depends(get_current_doctor)
):
    return service.create_visit(db, visit, doctor.id)


@router.get("/{patient_id}")
def get_history(
    patient_id: int,
    db: Session = Depends(get_db),
    doctor = Depends(get_current_doctor)
):
    return service.get_visit_history(db, patient_id, doctor.id)
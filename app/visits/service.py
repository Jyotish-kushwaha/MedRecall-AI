from sqlalchemy.orm import Session
from visits import models, schemas
from patient.models import Patient

def create_visit(db: Session, visit: schemas.VisitCreate, doctor_id: int):

    patient = db.query(Patient).filter(
        Patient.id == visit.patient_id,
        Patient.doctor_id == doctor_id
    ).first()

    if not patient:
        return None


    new_visit = models.Visit(
        patient_id=visit.patient_id,
        doctor_id=doctor_id,
        symptoms=visit.symptoms,
        diagnosis=visit.diagnosis,
        prescription=visit.prescription,
        notes=visit.notes
    )

    db.add(new_visit)
    db.commit()
    db.refresh(new_visit)
    return new_visit


def get_visit_history(db: Session, patient_id: int, doctor_id: int):
    return db.query(models.Visit).filter(
        models.Visit.patient_id == patient_id,
        models.Visit.doctor_id == doctor_id
    ).order_by(models.Visit.created_at.desc()).all()
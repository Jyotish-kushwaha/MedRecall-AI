# visits/service.py

from sqlalchemy.orm import Session
from fastapi import HTTPException

from visits.models import Visit, Prescription
from visits import schemas


def create_visit(db: Session, visit_data: schemas.VisitCreate, doctor_id: int):
    """Doctor logs a visit + prescriptions together in one go."""
    new_visit = Visit(
        patient_id = visit_data.patient_id,
        doctor_id  = doctor_id,
        date       = visit_data.date,
        symptoms   = visit_data.symptoms,
        diagnosis  = visit_data.diagnosis,
        notes      = visit_data.notes,
    )
    db.add(new_visit)
    db.flush()  # get new_visit.id before committing

    for rx in visit_data.prescriptions:
        db.add(Prescription(
            visit_id      = new_visit.id,
            medicine_name = rx.medicine_name,
            dosage        = rx.dosage,
            frequency     = rx.frequency,
            instructions  = rx.instructions,
        ))

    db.commit()
    db.refresh(new_visit)

    # manually attach prescriptions for response
    new_visit.prescriptions = db.query(Prescription).filter(
        Prescription.visit_id == new_visit.id
    ).all()

    return new_visit


def get_last_visit(db: Session, patient_id: int):
    """Returns the most recent visit + its prescriptions for a patient."""
    visit = (
        db.query(Visit)
        .filter(Visit.patient_id == patient_id)
        .order_by(Visit.date.desc())
        .first()
    )

    if not visit:
        raise HTTPException(status_code=404, detail="No visits found for this patient")

    visit.prescriptions = db.query(Prescription).filter(
        Prescription.visit_id == visit.id
    ).all()

    return visit
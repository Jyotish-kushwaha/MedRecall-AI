from sqlalchemy.orm import Session
from visits.models import Visit, Prescription
from patient.models import Patient


def get_patient_documents(db: Session, patient_id: int) -> list[dict]:
    """
    Convert patient visits into text documents (chunks).
    1 visit = 1 chunk
    """

    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    visits = db.query(Visit).filter(Visit.patient_id == patient_id).all()

    documents = []

    for visit in visits:
        prescriptions = db.query(Prescription).filter(
            Prescription.visit_id == visit.id
        ).all()

        prescription_text = ", ".join([
            f"{p.medicine_name} ({p.dosage})"
            for p in prescriptions
        ]) if prescriptions else "No prescriptions"

        text = f"""
Patient: {patient.name}
Visit Date: {visit.date}

Symptoms: {visit.symptoms}
Diagnosis: {visit.diagnosis}
Notes: {visit.notes}

Prescriptions: {prescription_text}
Doctor ID: {visit.doctor_id}
        """.strip()

        documents.append({
            "patient_id": patient_id,
            "visit_id": visit.id,
            "text": text,
            "metadata": {
                "date": str(visit.date),
                "diagnosis": visit.diagnosis
            }
        })

    return documents
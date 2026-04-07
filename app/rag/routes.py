# rag/routes.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from db.deps import get_db
from core.deps import require_doctor
from patient.models import Patient

from rag.retriever import retrieve_relevant_chunks
from rag.prompt import build_medical_prompt
from rag.llm import generate_answer
from rag.ingest import ingest_patient

router = APIRouter(prefix="/rag", tags=["RAG"])


class AskRequest(BaseModel):
    patient_id: int
    question:   str


class AskResponse(BaseModel):
    patient_name: str
    question:     str
    answer:       str
    chunks_used:  int


# ── POST /rag/ask ─────────────────────────────────────────────────

@router.post("/ask", response_model=AskResponse)
def ask_about_patient(
    request: AskRequest,
    db: Session = Depends(get_db),
    doctor = Depends(require_doctor)
):
    """
    Chatbot AI endpoint.
    Doctor asks a question about a patient →
    RAG retrieves relevant visit records →
    LLM generates a clinical answer.

    Example body:
    {
        "patient_id": 19,
        "question": "What medicines was this patient given?"
    }
    """

    # 1. Verify patient exists under this doctor
    patient = db.query(Patient).filter(
        Patient.id        == request.patient_id,
        Patient.doctor_id == doctor.id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found under your account"
        )

    # 2. Retrieve top-k relevant visit chunks from pgvector
    chunks = retrieve_relevant_chunks(
        db         = db,
        patient_id = request.patient_id,
        question   = request.question,
        top_k      = 4
    )

    if not chunks:
        raise HTTPException(
            status_code=404,
            detail="No visit history found. Call POST /rag/ingest/{patient_id} first."
        )

    # 3. Build prompt + call LLM
    messages = build_medical_prompt(
        patient_name   = patient.name,
        question       = request.question,
        context_chunks = chunks
    )
    answer = generate_answer(messages)

    return AskResponse(
        patient_name = patient.name,
        question     = request.question,
        answer       = answer,
        chunks_used  = len(chunks)
    )


# ── POST /rag/ingest/{patient_id} ────────────────────────────────

@router.post("/ingest/{patient_id}")
def ingest_patient_data(
    patient_id: int,
    db: Session = Depends(get_db),
    doctor = Depends(require_doctor)
):
    """
    Generates and stores embeddings for all visits of a patient.
    Call this once after adding visits, or whenever visits are updated.

    GET /rag/ingest/19  → embeds all visits of patient 19
    """

    # Verify patient belongs to this doctor
    patient = db.query(Patient).filter(
        Patient.id        == patient_id,
        Patient.doctor_id == doctor.id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found under your account"
        )

    result = ingest_patient(db, patient_id)
    return {
        "message": f"Successfully ingested {result['ingested']} visit records for {patient.name}"
    }
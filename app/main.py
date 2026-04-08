# main.py

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from db.deps import get_db
from db.base import Base
from db.sessions import engine

from auth.routes import router
from doctor.routes import router as doctor_router
from patient.routes import router as patient_router
from rag.routes import router as rag_router          # ✅ RAG added

# ── Import all models so create_all() builds every table ──────────
import auth.models      # noqa → users
import patient.models   # noqa → patients
import visits.models    # noqa → visits, prescriptions
import rag.models       # noqa → visit_embeddings  ✅ RAG added

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="MediRecall AI")

# Configure CORS
origins = [
    "http://localhost",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "*"  # Allow all for development flexibility
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "MediRecall AI Running"}


@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    return {"status": "DB Connected"}


Base.metadata.create_all(bind=engine)

app.include_router(router)
app.include_router(doctor_router)
app.include_router(patient_router)
app.include_router(rag_router)                       # ✅ RAG added
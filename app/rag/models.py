# rag/models.py

from sqlalchemy import Column, Integer, Text, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from pgvector.sqlalchemy import Vector
from db.base import Base

# ✅ Hardcoded — avoids circular import with rag/embeddings.py
EMBEDDING_DIM = 384


class VisitEmbedding(Base):
    __tablename__ = "visit_embeddings"

    id         = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), index=True)
    visit_id   = Column(Integer, ForeignKey("visits.id"),   unique=True)
    content    = Column(Text)                    # original text chunk
    embedding  = Column(Vector(EMBEDDING_DIM))   # 1536-dim vector
    metadata_  = Column(JSONB, default={})       # date, diagnosis etc.
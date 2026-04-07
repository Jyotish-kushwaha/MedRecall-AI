from sqlalchemy.orm import Session
from rag.data_loader import get_patient_documents
from rag.embeddings import get_embeddings_batch
from rag.models import VisitEmbedding


def ingest_patient(db: Session, patient_id: int):
    documents = get_patient_documents(db, patient_id)

    if not documents:
        return {"ingested": 0}

    texts = [doc["text"] for doc in documents]
    embeddings = get_embeddings_batch(texts)

    for doc, embedding in zip(documents, embeddings):

        existing = db.query(VisitEmbedding).filter(
            VisitEmbedding.visit_id == doc["visit_id"]
        ).first()

        if existing:
            existing.content = doc["text"]
            existing.embedding = embedding
            existing.metadata_ = doc["metadata"]
        else:
            record = VisitEmbedding(
                patient_id=doc["patient_id"],
                visit_id=doc["visit_id"],
                content=doc["text"],
                embedding=embedding,
                metadata_=doc["metadata"]
            )
            db.add(record)

    db.commit()

    return {"ingested": len(documents)}
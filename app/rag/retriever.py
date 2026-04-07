from sqlalchemy.orm import Session
from rag.models import VisitEmbedding
from rag.embeddings import get_embedding

def retrieve_relevant_chunks(
        db:Session,
        patient_id:int,
        question:str,
        top_k:int=4
)->list[str]:
    """ 
    1. Embed the doctor's question
    2. Find top-k most similar visit chunks For this patient
    3. Return as list of text string
    """
    query_embedding = get_embedding(question)

    result = (
        db.query(VisitEmbedding).filter(VisitEmbedding.patient_id == patient_id).order_by(VisitEmbedding.embedding.cosine_distance(query_embedding)).limit(top_k).all()
    )

    return [r.content for r in result]



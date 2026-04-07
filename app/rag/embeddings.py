from openai import OpenAI
from core.config import OPENAI_API_KEY
from sentence_transformers import SentenceTransformer

# OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)
EMBEDDING_MODEL = "text-embedding-3-small"

# Local model (fallback)
local_model = SentenceTransformer('all-MiniLM-L6-v2')


def get_embedding(text: str) -> list[float]:
    text = text.replace("\n", " ").strip()

    try:
        response = client.embeddings.create(
            input=text,
            model=EMBEDDING_MODEL
        )
        return response.data[0].embedding

    except Exception as e:
        print("⚠️ OpenAI failed, using local model:", e)
        return local_model.encode(text).tolist()


def get_embeddings_batch(texts: list[str]) -> list[list[float]]:
    texts = [t.replace("\n", " ").strip() for t in texts]

    try:
        response = client.embeddings.create(
            input=texts,
            model=EMBEDDING_MODEL
        )
        return [item.embedding for item in response.data]

    except Exception as e:
        print("⚠️ OpenAI batch failed, using local model:", e)
        return local_model.encode(texts).tolist()
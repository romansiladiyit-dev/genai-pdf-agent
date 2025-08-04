import faiss
from sentence_transformers import SentenceTransformer
import numpy as np
from agent.pdf_loader import extract_text_from_pdf

model = SentenceTransformer('all-MiniLM-L6-v2')

index = faiss.IndexFlatL2(384)
texts = []

def build_index(pdf_path: str):
    global texts, index
    texts = extract_text_from_pdf(pdf_path)
    texts = [t for t in texts if t.strip()]
    if not texts:
        raise ValueError("PDF не містить тексту!")

    embeddings = model.encode(texts)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))

def get_relevant_chunks(query: str, top_k: int = 3):
    if len(texts) == 0:
        raise ValueError("Індекс ще не побудовано. Завантаж PDF спочатку.")
    query_vec = model.encode([query])
    _, indices = index.search(np.array(query_vec), top_k)
    return [texts[i] for i in indices[0]]
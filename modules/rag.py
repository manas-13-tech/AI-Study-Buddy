import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer(
    'all-MiniLM-L6-v2'
)

def create_chunks(text, chunk_size=500):

    chunks = []

    for i in range(0, len(text), chunk_size):

        chunks.append(
            text[i:i+chunk_size]
        )

    return chunks

def create_vector_store(text):

    chunks = create_chunks(text)

    embeddings = embedding_model.encode(
        chunks
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(
        np.array(embeddings)
    )

    return index, chunks

def search_chunks(
        question,
        index,
        chunks
):

    query_embedding = embedding_model.encode(
        [question]
    )

    distances, indices = index.search(
        np.array(query_embedding),
        3
    )

    results = []

    for idx in indices[0]:

        results.append(
            chunks[idx]
        )

    return "\n".join(results)

from modules.gemini_config import model

def answer_question(
        question,
        context
):

    prompt = f"""
    Answer only from the context.

    Context:
    {context}

    Question:
    {question}
    """

    response = model.generate_content(
        prompt
    )

    return response.text
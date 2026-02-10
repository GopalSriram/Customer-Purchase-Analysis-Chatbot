
# retriever.py

import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy import text

# --------------------------------------------------
# Load Embedding Model (Loaded once)
# --------------------------------------------------
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


# --------------------------------------------------
# Generate Embedding for User Query
# --------------------------------------------------
def generate_query_embedding(text_query: str):
    return embedding_model.encode(text_query).reshape(1, -1)


# --------------------------------------------------
# Retrieve Relevant Purchase Context
# --------------------------------------------------
def get_relevant_purchase_context(db, user_query: str, top_k: int = 5):
    """
    Fetches top-k relevant customer purchase records
    using cosine similarity (Postgres + Python).
    """

    # 1️⃣ Generate query embedding
    query_embedding = generate_query_embedding(user_query)

    # 2️⃣ Fetch embeddings from DB
    sql = text("""
        SELECT purchase_id, text, embedding
        FROM purchase_embeddings
    """)

    result = db.execute(sql).fetchall()

    if not result:
        return "No customer purchase data available."

    similarities = []

    # 3️⃣ Compute cosine similarity
    for row in result:
        # 🔑 Convert JSON string → Python list
        embedding_list = json.loads(row.embedding)

        # Convert list → NumPy array
        stored_embedding = np.array(embedding_list).reshape(1, -1)

        score = cosine_similarity(query_embedding, stored_embedding)[0][0]

        similarities.append({
            "score": score,
            "text": row.text
        })

    # 4️⃣ Sort by similarity score
    similarities.sort(key=lambda x: x["score"], reverse=True)

    # 5️⃣ Take top-k results
    top_results = similarities[:top_k]

    # 6️⃣ Build context string for LLM
    context = "\n".join(
        f"- {item['text']}" for item in top_results
    )

    return context


# app.py

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from sqlalchemy import text
from database import SessionLocal
from retriever import get_relevant_purchase_context
from llm_service import generate_response_from_llm

# --------------------------------------------------
# App Initialization
# --------------------------------------------------
app = Flask(__name__)
CORS(app)  # allow Streamlit frontend

# --------------------------------------------------
# Health Check
# --------------------------------------------------
@app.route("/", methods=["GET"])
def health_check():
    return jsonify({
        "status": "ok",
        "message": "Customer Purchase Backend is running"
    }), 200

@app.route("/health", methods=["GET"])
def health():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
        return jsonify({"status": "ok", "db": "connected"})
    except Exception as e:
        return jsonify({"status": "error", "db_error": str(e)}), 500

# --------------------------------------------------
# Chat Endpoint
# --------------------------------------------------
@app.route("/chat", methods=["POST"])
def chat():
    """
    Expected request:
    {
        "query": "Which products are most frequently purchased together?"
    }
    """

    data = request.get_json()

    if not data or "query" not in data:
        return jsonify({"error": "Query field is required"}), 400

    user_query = data["query"]

    db = SessionLocal()

    try:
        # 1️⃣ Retrieve relevant customer purchase data
        purchase_context = get_relevant_purchase_context(
            db=db,
            user_query=user_query,
            top_k=5
        )

        # 2️⃣ Generate LLM response using retrieved context
        llm_response = generate_response_from_llm(
            user_query=user_query,
            context=purchase_context
        )

        # 3️⃣ Return response
        return jsonify({
            "query": user_query,
            "answer": llm_response
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        db.close()


# --------------------------------------------------
# Run App (Hugging Face Compatible)
# --------------------------------------------------
if __name__ == "__main__":
    port = int(os.getenv("PORT", 8501))
    app.run(host="0.0.0.0", port=port)

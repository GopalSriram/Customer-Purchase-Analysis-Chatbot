# 🧠 Customer Purchase Analysis Chatbot (Backend)

This repository contains the **backend service** for a **GenAI-powered customer purchase analysis chatbot**, built using **Flask**, **PostgreSQL**, **SentenceTransformers**, and **OpenAI**.  
The system uses **Retrieval-Augmented Generation (RAG)** to provide accurate, data-grounded insights from customer purchase data.

---

## 🚀 Features

- REST API built with **Flask**
- **PostgreSQL** for structured customer purchase data
- **SentenceTransformer embeddings** for semantic search
- **Retrieval-Augmented Generation (RAG)** pipeline
- **OpenAI LLM** for natural language insights
- Secure secrets handling using **Hugging Face Space Secrets**
- Designed for deployment on **Hugging Face Spaces**

---

## 🏗️ Architecture Overview

```
User Query
   ↓
Flask API (/chat)
   ↓
SentenceTransformer (Query Embedding)
   ↓
PostgreSQL (Cosine Similarity Search)
   ↓
Relevant Purchase Context
   ↓
OpenAI LLM
   ↓
Analytical Response
```

---

## 📁 Project Structure

```
backend/
├── app.py                 # Flask API endpoints
├── database.py            # PostgreSQL connection
├── embedding_inject.py    # CSV → embeddings → DB
├── retriever.py           # Semantic retrieval logic
├── llm_service.py         # OpenAI API integration
├── requirements.txt       # Python dependencies
├── shopping_trends.csv    # Customer purchase dataset
└── README.md              # Project documentation
```

---

## 📊 Dataset

- **Source**: Customer purchase dataset (`shopping_trends.csv`)
- **Data includes**:
  - Customer ID
  - Age
  - Gender
  - Item Purchased
  - Category
  - Purchase Amount (USD)
  - Location
  - Size
  - Color
  - Season
  - Review Rating
  - Subscription Status
  - Payment Method
  - Shipping Type
  - Discount Applied
  - Promo Code Used
  - Previous Purchases
  - Preferred Payment Method
  - Frequency of Purchases

Each row is converted into a **semantic text summary**, embedded, and stored for retrieval.

---

## 🔐 Environment Variables (Required)

Add the following in **Hugging Face Space → Settings → Variables & secrets → Secrets**:

| Key | Description |
|---|---|
| `POSTGRES_URL` | PostgreSQL connection string |
| `OPENAI_API_KEY` | OpenAI API key |

Example:
```
POSTGRES_URL=postgresql://user:password@host:5432/database
```

---

## ⚙️ API Endpoints

### ✅ Health Check

**GET** `/health`

Response:
```json
{
  "status": "ok",
  "message": "Customer Purchase Backend is running"
}
```

---

### 💬 Chat Endpoint

**POST** `/chat`

Request:
```json
{
  "query": "Which products are frequently purchased together?"
}
```

Response:
```json
{
  "query": "Which products are frequently purchased together?",
  "answer": "Customers often buy sports shoes with fitness accessories, indicating bundling opportunities."
}
```

---

## 🧪 Data injection (One-Time Step)

Run the embedding injection script **once** to populate the database:

```bash
python embedding_inject.py
```

This will:
- Load CSV data
- Store structured purchase records
- Generate embeddings
- Save embeddings in PostgreSQL

---

## 🧠 RAG Design Explanation

- **Structured data** → Stored in `customer_purchases`
- **Semantic text + embeddings** → Stored in `purchase_embeddings`
- **Retriever** performs cosine similarity search
- **LLM** generates insights using retrieved context only

This design minimizes hallucinations and improves accuracy.

---

## 🛠️ Tech Stack

- **Backend**: Flask (REST API)
- **Database**: PostgreSQL
- **Embeddings**: SentenceTransformers (`all-MiniLM-L6-v2`)
- **LLM**: OpenAI (GPT models)
- **Deployment**: Hugging Face Spaces

---

## 🏆 Use Cases

- The shop assistant chatbot helps customers navigate products, receive personalized recommendations, and get quick answers through natural language interactions, enhancing overall shopping experience and engagement.

---

---

## 👨‍💻 Author

**Gopalakrishnan V**  
AI / ML Engineer  
Deployed on Hugging Face Spaces

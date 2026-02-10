
import os
from openai import OpenAI

# --------------------------------------------------
# Initialize OpenAI Client
# --------------------------------------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is not set in Hugging Face Secrets")

client = OpenAI(api_key=OPENAI_API_KEY)

# --------------------------------------------------
# Prompt Builder
# --------------------------------------------------
def build_prompt(user_query: str, context: str) -> str:
    return f"""
You are a professional shopping assistant and customer purchase analyst.

You MUST answer strictly using the customer purchase data provided below.
Do NOT use any external knowledge.
Do NOT assume facts that are not present in the data.
If the data is insufficient, respond exactly with:
"Based on the available data, there is not enough information."

Customer Purchase Data:
{context}

User Question:
{user_query}

Response Guidelines:
- Use only the provided data
- Highlight observable patterns or trends only if present
- Provide concise, business-friendly insights
- Do NOT invent products, numbers, or behaviors
- Do NOT hallucinate
"""

# --------------------------------------------------
# Generate Response from LLM
# --------------------------------------------------
def generate_response_from_llm(user_query: str, context: str) -> str:
    """
    Sends query + retrieved context to OpenAI
    and returns generated response.
    """

    prompt = build_prompt(user_query, context)

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful business data analyst."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=300
    )

    return response.choices[0].message.content.strip()

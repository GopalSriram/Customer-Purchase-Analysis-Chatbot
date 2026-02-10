
import streamlit as st
import requests

# --------------------------------------------------
# Config
# --------------------------------------------------
BACKEND_API_URL = "https://GopalSriram-CustomerPurchaseDataBackEnd.hf.space/chat"

st.set_page_config(
    page_title="Customer Purchase AI Assistant",
    page_icon="🛒",
    layout="centered"
)

# --------------------------------------------------
# App Title
# --------------------------------------------------
st.title("🛒 Customer Purchase Analysis Chatbot")
st.caption("Ask questions about customer buying behavior and product trends")

# --------------------------------------------------
# Session State for Chat History
# --------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# Display Chat History
# --------------------------------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------------------------
# User Input
# --------------------------------------------------
user_query = st.chat_input("Ask a question about customer purchases...")

if user_query:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_query}
    )
    with st.chat_message("user"):
        st.markdown(user_query)

    # Call Backend API
    with st.chat_message("assistant"):
        with st.spinner("Analyzing customer purchase data..."):
            try:
                response = requests.post(
                    BACKEND_API_URL,
                    json={"query": user_query},
                    timeout=60
                )

                if response.status_code == 200:
                    answer = response.json().get("answer", "No response received.")
                else:
                    answer = f"Error from backend: {response.text}"

            except Exception as e:
                answer = f"Failed to connect to backend: {str(e)}"

            st.markdown(answer)

    # Save assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

# --------------------------------------------------
# Sidebar Info
# --------------------------------------------------
with st.sidebar:
    st.header("ℹ️ About")
    st.write(
        """
        This AI assistant analyzes **customer purchase data**
        using:
        - Semantic search (embeddings)
        - PostgreSQL
        - OpenAI LLM
        """
    )

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

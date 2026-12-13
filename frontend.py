import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"


# Page configuration

st.set_page_config(
    page_title="Jhonseenu | AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Custom CSS

st.markdown("""
<style>

.block-container {
    padding-top: 5rem;
    max-width: 1200px;
}

.main-header {
    background: linear-gradient(
        135deg, #0F172A, #1E40AF
    );
    padding: 25px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
}

.main-header h1 {
    color: #FFFFFF !important;
    margin: 0;
    padding: 0;
    font-size: 32px;
    line-height: 1.4;
}

.main-header p {
    color: #CBD5E1;
    margin-top: 8px;
}

.stButton > button {
    border-radius: 10px;
    min-height: 45px;
}

[data-testid="stChatMessage"] {
    border-radius: 12px;
    padding: 12px;
}

</style>
""", unsafe_allow_html=True)


# Initialize session state

defaults = {
    "messages": [],
    "pdf_name": None,
    "total_chunks": 0,
    "pdf_processed": False
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# Check backend connection

try:

    health = requests.get(
        API_URL,
        timeout=3
    )

    backend_online = health.status_code == 200

except requests.RequestException:

    backend_online = False


# Sidebar

with st.sidebar:

    st.header("📚 Knowledge Base")

    if backend_online:
        st.success("Backend connected")
    else:
        st.error("Backend offline")

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload Product Catalogue",
        type=["pdf"]
    )

    if st.button(
        "🚀 Process PDF",
        type="primary",
        use_container_width=True,
        disabled=not backend_online
    ):

        if uploaded_file is None:

            st.warning("Please select a PDF file.")

        else:

            with st.spinner("Processing catalogue..."):

                try:

                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                        )
                    }

                    response = requests.post(
                        f"{API_URL}/upload",
                        files=files,
                        timeout=120
                    )

                    if response.status_code == 200:

                        data = response.json()

                        st.session_state.pdf_name = (
                            data["filename"]
                        )

                        st.session_state.total_chunks = (
                            data["total_chunks"]
                        )

                        st.session_state.pdf_processed = True

                        st.session_state.messages = []

                        st.rerun()

                    else:

                        st.error(
                            response.json().get(
                                "detail",
                                "PDF processing failed."
                            )
                        )

                except requests.RequestException:

                    st.error(
                        "Unable to process PDF. "
                        "Check the backend connection."
                    )


    # Persistent session PDF status

    if st.session_state.pdf_processed:

        st.success("Catalogue processed successfully")

        st.write(
            "📄",
            st.session_state.pdf_name
        )

        st.metric(
            "Indexed Chunks",
            st.session_state.total_chunks
        )

    else:

        st.info("Upload and process a product catalogue.")


    st.divider()


    # Session statistics

    question_count = sum(
        1
        for message in st.session_state.messages
        if message["role"] == "user"
    )

    st.metric(
        "Questions Asked",
        question_count
    )


    # Clear chat

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


    st.divider()

    st.markdown("### Technology Stack")

    st.caption("Python · FastAPI · Streamlit")
    st.caption("Gemini AI · FAISS · LangChain")
    st.caption("Retrieval-Augmented Generation")


# Main header

st.markdown("""
<div class="main-header">
    <h1>🤖 Jhonseenu</h1>
    <p>Intelligent Product Enquiry Assistant</p>
</div>
""", unsafe_allow_html=True)


# Reusable chat function

def ask_question(question):

    question = question.strip()

    if not question:
        return

    try:

        with st.spinner("Searching product catalogue..."):

            response = requests.post(
                f"{API_URL}/chat",
                json={"question": question},
                timeout=60
            )

            if response.status_code == 200:

                answer = response.json()["answer"]

            else:

                answer = response.json().get(
                    "detail",
                    "Unable to generate answer."
                )

    except requests.Timeout:

        answer = "Request timed out. Please try again."

    except requests.RequestException:

        answer = (
            "Unable to connect to the backend. "
            "Please check the FastAPI server."
        )

    # Save question and answer together

    st.session_state.messages.extend([
        {
            "role": "user",
            "content": question
        },
        {
            "role": "assistant",
            "content": answer
        }
    ])

    st.rerun()
# Welcome screen

if not st.session_state.messages:

    st.markdown("## Welcome! 👋")

    st.write(
        "I'm your AI product assistant. "
        "Ask me about product pricing, warranty, "
        "specifications, delivery and company policies."
    )

    st.markdown("### Suggested Questions")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "💰 What is the price of AC-200?",
            use_container_width=True,
            disabled=not backend_online
        ):

            ask_question(
                "What is the price of AC-200?"
            )

        if st.button(
            "⚙️ Maximum pressure of HP-100?",
            use_container_width=True,
            disabled=not backend_online
        ):

            ask_question(
                "What is the maximum pressure of HP-100?"
            )

    with col2:

        if st.button(
            "🛡️ Warranty of HP-100?",
            use_container_width=True,
            disabled=not backend_online
        ):

            ask_question(
                "What is the warranty of HP-100?"
            )

        if st.button(
            "🚚 Delivery time of WP-300?",
            use_container_width=True,
            disabled=not backend_online
        ):

            ask_question(
                "What is the delivery time of WP-300?"
            )


# Display chat history

for message in st.session_state.messages:

    avatar = (
        "👤"
        if message["role"] == "user"
        else "🤖"
    )

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):

        st.markdown(message["content"])


# Chat input

question = st.chat_input(
    "Ask about our products...",
    disabled=not backend_online
)

if question:

    ask_question(question)


# Footer

st.caption(
    "AI-generated answers based on the indexed "
    "product catalogue. Verify important information."
)
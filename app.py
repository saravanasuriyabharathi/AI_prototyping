import streamlit as st
import os
import shutil
from ingest import ingest_pdf
from rag import answer_question

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Chat with PDFs",
    page_icon="🤖",
    layout="wide"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
.chat-container {
    max-width: 900px;
    margin: auto;
}
.user-msg {
    background-color: #DCF8C6;
    padding: 12px;
    border-radius: 12px;
    margin-bottom: 10px;
    text-align: right;
}
.bot-msg {
    background-color: #F1F0F0;
    padding: 12px;
    border-radius: 12px;
    margin-bottom: 10px;
    text-align: left;
}
.header {
    text-align: center;
    color: #4CAF50;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("<h1 class='header'>📄 Chat with PDFs (FREE AI)</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;'>Upload PDFs and chat with them using a local Ollama LLM</p>",
    unsafe_allow_html=True
)

# ---------- SESSION STATE ----------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "docs_processed" not in st.session_state:
    st.session_state.docs_processed = False

# ---------- SIDEBAR ----------
with st.sidebar:
    st.header("📂 Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload one or more PDFs",
        type="pdf",
        accept_multiple_files=True
    )

    if st.button("📥 Process PDFs"):
        if not uploaded_files:
            st.warning("⚠️ Please upload at least one PDF")
        else:
            # Reset FAISS index safely
            if os.path.exists("faiss_index"):
                shutil.rmtree("faiss_index")

            for file in uploaded_files:
                with open(file.name, "wb") as f:
                    f.write(file.read())
                ingest_pdf(file.name)

            st.session_state.docs_processed = True
            st.session_state.chat_history = []
            st.success("✅ PDFs processed successfully! You can now ask questions.")

# ---------- CHAT AREA ----------
st.markdown("<div class='chat-container'>", unsafe_allow_html=True)

for role, message in st.session_state.chat_history:
    if role == "user":
        st.markdown(f"<div class='user-msg'>🧑‍💻 {message}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-msg'>🤖 {message}</div>", unsafe_allow_html=True)

# ---------- INPUT ----------
question = st.text_input("💬 Ask a question about your PDFs")

if question:
    if not st.session_state.docs_processed:
        st.warning("⚠️ Please upload and process PDFs first.")
    else:
        st.session_state.chat_history.append(("user", question))

        with st.spinner("🤖 Thinking..."):
            answer = answer_question(question)

        st.session_state.chat_history.append(("bot", answer))
        st.rerun()

st.markdown("</div>", unsafe_allow_html=True)

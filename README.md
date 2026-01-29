# AI_prototyping
# 📄 Chat with PDFs – LLM Powered AI Prototype (Ollama + RAG)

## 🔍 Project Overview
This project is an **LLM-powered AI application** that allows users to **upload one or more PDF documents and chat with them**.  
The system uses **Retrieval-Augmented Generation (RAG)** to ensure that responses are **strictly grounded in document content**, reducing hallucinations and improving reliability.

The solution is implemented using a **fully local and free AI stack** powered by **Ollama**, making it ideal for **rapid AI prototyping and enterprise experimentation**.

---

## 🎯 Problem Statement
Large Language Models (LLMs) often generate **confident but incorrect answers** when they are not constrained by verified sources.

This project solves that problem by:
- Retrieving relevant document chunks before answering
- Restricting the LLM to only retrieved context
- Returning safe fallback responses when information is unavailable

---

##  Assessment Task Mapping

### ✔ Task 1: LLM-Powered AI Prototype
- Chat with PDFs
- LLM integration (Ollama – `phi3`)
- Retrieval-Augmented Generation (RAG)
- Text chunking
- Prompt engineering
- Streamlit UI

### ✔ Task 2: Hallucination & Quality Control
- Identified hallucination causes
- Implemented guardrails
- Improved response correctness

### ✔ Task 3: Rapid Iteration Challenge
- Added **Multi-Document Reasoning**
- Explained design trade-offs and limitations

### ✔ Task 4: AI System Architecture
- Architecture design explained (below)

---

##  System Architecture
User Interface (Streamlit)
|
v
PDF Upload & Validation
|
v
Text Chunking
|
v
Embedding Generation (Ollama)
|
v
Vector Store (FAISS)
|
v
Retriever (Top-K Similar Chunks)
|
v
Prompt + Context Injection
|
v
LLM Response (Ollama - phi3)

---

## 🛠️ Technology Stack

| Component | Technology |
|---------|-----------|
| LLM | Ollama (`phi3`) |
| Embeddings | Ollama Embeddings |
| Vector Database | FAISS |
| Backend | Python |
| UI | Streamlit |
| PDF Loader | PyPDFLoader |

---

##  Chunking Strategy

- **Chunk Size:** 400 characters  
- **Overlap:** 50 characters  

### Why this works:
- Maintains semantic continuity
- Improves retrieval accuracy
- Reduces context fragmentation

---

##  Prompt Engineering (Hallucination Control)

The model is explicitly instructed:
screenshots/
<img width="1918" height="1138" alt="image" src="https://github.com/user-attachments/assets/31b59579-a20f-4074-8bff-16cd0e0f4590" />





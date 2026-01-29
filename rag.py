import os
from langchain_community.chat_models import ChatOllama
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from prompts import QA_PROMPT

def answer_question(query):
    if not os.path.exists("faiss_index"):
        return "❌ Please upload and process PDF documents first."

    embeddings = OllamaEmbeddings(model="phi3")

    vectorstore = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    docs = vectorstore.similarity_search(query, k=2)

    context = "\n\n".join([doc.page_content for doc in docs])

    llm = ChatOllama(
        model="phi3",
        temperature=0,
        num_ctx=2048
    )

    response = llm.invoke(
        QA_PROMPT.format(
            context=context,
            question=query
        )
    )

    return response.content

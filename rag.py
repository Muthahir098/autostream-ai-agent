from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_community.embeddings import FakeEmbeddings

def create_vectorstore():
    docs = [
        Document(page_content="Basic Plan costs $29/month with 10 videos and 720p resolution"),
        Document(page_content="Pro Plan costs $79/month with unlimited videos, 4K resolution and AI captions"),
        Document(page_content="No refunds after 7 days"),
        Document(page_content="24/7 support only available in Pro plan")
    ]

    embeddings = FakeEmbeddings(size=384)
    vectorstore = FAISS.from_documents(docs, embeddings)

    return vectorstore

vectorstore = create_vectorstore()


def get_rag_response(query):
    query = query.lower()
    docs = vectorstore.similarity_search(query, k=3)

    # Smart filtering
    if "pro" in query:
        docs = [doc for doc in docs if "Pro" in doc.page_content]

    elif "basic" in query:
        docs = [doc for doc in docs if "Basic" in doc.page_content]

    elif "refund" in query or "policy" in query:
        docs = [doc for doc in docs if "refund" in doc.page_content.lower()]

    # Clean output
    if docs:
        return (
            "💡 Here’s what you need to know:\n\n"
            + "\n".join([f"• {doc.page_content}" for doc in docs])
        )

    return "I can help with pricing, plans, or policies. Could you clarify your question?"
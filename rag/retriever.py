from langchain_community.vectorstores import (
    FAISS
)

from rag.embedding_model import (
    embeddings
)

vectorstore = (
    FAISS.load_local(
        "vector_store/faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )
)

retriever = (
    vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )
)
from pdf_loader import (
    load_pdf
)

from splitter import (
    split_documents
)

from embedding_model import (
    embeddings
)

from langchain_community.vectorstores import (
    FAISS
)

def ingest_pdf(pdf_path):
    docs = load_pdf(pdf_path)

    chunks = split_documents(
        docs
    )

    vectorstore = (
        FAISS.from_documents(
            chunks,
            embeddings
        )
    )
    vectorstore.save_local(
        "vector_store/faiss_index"
    )
    print(
        "Index Updated"
    )
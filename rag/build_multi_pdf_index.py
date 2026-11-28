

from langchain_community.vectorstores import (
    FAISS
)

from load_all_pdf import (
    load_all_pdfs
)

from splitter import (
    split_documents
)

from embedding_model import (
    embeddings
)


docs = load_all_pdfs()

chunks = split_documents(
    docs
)

print(
    f"Total Chunks: {len(chunks)}"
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
    "Index Created"
)
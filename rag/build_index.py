from langchain_community.vectorstores import (
    FAISS
)

from loader import (
    load_document
)

from splitter import (
    split_text
)

from embedding_model import (
    embeddings
)

text = load_document()

chunks = split_text(
    text
)

vectorstore =(
    FAISS.from_texts(
        chunks,
        embeddings
    )
)

vectorstore.save_local(
    "vector_store/faiss_index"
)

print("Index Created")
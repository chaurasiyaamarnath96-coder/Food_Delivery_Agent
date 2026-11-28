from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


def split_text(text):

    splitter = (
        RecursiveCharacterTextSplitter(
            chunk_size=200,
            chunk_overlap=20
        )
    )

    return splitter.split_text(
        text
    )

def split_documents(documents):
    split_doc = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = split_doc.split_documents(
        documents
    ) 
    return chunks
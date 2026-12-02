from rag import reranker
from rag.retriever import (
    retriever
)

import time
def retrieve_context(state):
    start = time.time()

    question = (
        state["rewritten_query"]
    )

    docs = retriever.invoke(
        question
    )
    docs = reranker.invoke(
        question,docs
    )
    print(f"Retrieval Time: {time.time()-start:.2f}")

    context = "\n".join(
        [
            doc.page_content
            for doc in docs
        ]
    )

    return {
        "context": context
    }
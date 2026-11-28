from rag.retriever import (
    retriever
)

import time
def retrieve_context(state):
    start = time.time()

    question = (
        state["messages"][-1]
        .content
    )

    docs = retriever.invoke(
        question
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
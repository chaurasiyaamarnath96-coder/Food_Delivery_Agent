from rag.retriever import (
    retriever
)

def retrieve_context(state):

    question = (
        state["messages"][-1].content
    )

    docs = retriever.invoke(
        question
    )

    context = "\n".join(
        [
            doc.page_content
            for doc in docs
        ]
    )

    return {
        "context": context
    }
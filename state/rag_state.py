from langgraph.graph import (
    MessagesState
)

class RAGstate(
    MessagesState
):
    context: str
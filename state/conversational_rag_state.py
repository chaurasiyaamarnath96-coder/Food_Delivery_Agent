from langgraph.graph import (
    MessagesState   
)

class ConversationalRAGState(
    MessagesState
):
    rewritten_query: str
    context: str    
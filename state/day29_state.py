from langgraph.graph import (
    MessagesState
)

class HTTLState(MessagesState):
    plan: str

    approved: str

    result: str
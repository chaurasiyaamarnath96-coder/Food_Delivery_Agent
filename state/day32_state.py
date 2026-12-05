from langgraph.graph import (
    MessagesState
)

class EmailState(MessagesState):
    draft: str

    review: str

    final_email: str
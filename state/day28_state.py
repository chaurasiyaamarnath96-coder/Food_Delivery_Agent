from langgraph.graph import (
    MessagesState
)

class MultiAgentState(MessagesState):
    plan: str

    critique: str

    final_answer: str
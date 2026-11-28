from langgraph.graph import (
    MessagesState
)

class ReflectionState(
    MessagesState
):
    plan: str
    result: str
    reflection: str
    final_answer: str
from langgraph.graph import (
    MessagesState
)

class PlanningState(
    MessagesState
):
    plan: str
    result:str
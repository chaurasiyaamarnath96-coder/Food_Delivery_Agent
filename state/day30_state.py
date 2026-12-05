from langgraph.graph import (
    MessagesState
)


class WorkflowState(
    MessagesState
):

    plan: str

    tool_results: str

    final_answer: str
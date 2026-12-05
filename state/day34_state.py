from langgraph.graph import (
    MessagesState
)

class ResearchState(
    MessagesState
):

    research_notes: str

    analysis: str

    final_answer: str
from typing import TypedDict


class AgentState(
    TypedDict,
    total=False
):

    user_input: str

    ai_response: str
from langgraph.graph import (
    MessagesState
)


class UserMemoryState(
    MessagesState
):

    user_profile: dict

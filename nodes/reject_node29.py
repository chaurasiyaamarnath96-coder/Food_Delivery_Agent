from langchain_core.messages import (
    AIMessage
)


def reject_node(state):

    return {
        "messages": [
            AIMessage(
                content=
                "Execution cancelled by user."
            )
        ]
    }
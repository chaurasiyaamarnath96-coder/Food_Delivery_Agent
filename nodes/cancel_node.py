from langchain_core.messages import (
    AIMessage
)


def cancel_node(state):

    return {
        "messages": [
            AIMessage(
                content="Workflow cancelled."
            )
        ]
    }
from langchain_core.messages import (
    AIMessage
)

def order_agent(state):
    return {
        "messages": [
            AIMessage(
                content= "Order functionality coming soon"
            )
        ]
    }
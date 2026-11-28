from langchain_core.messages import (
    AIMessage
)
from utils.logger import log_state

def chat_opt(state):
    log_state(
        "CHAT NODE",
        state
    )
    return {
        "messages": [
            AIMessage(
                content=
                "What would you like to order? Please provide the items and their quantities in the format: item_name quantity, separated by spaces. For example: 'burger 2 fries 1 soda 3'."
            )
        ]
    }
def menu_router(state):
    print("\n=== Router_node ===")
    print(state)

    if "message" in state:
        return "reject"
    return "bill"
def intent_router(state):

    return state[
        "intent"
    ]

def tool_router(state):
    last_message = (
        state["messages"][-1]
    )

    if last_message.tool_calls:
        return "tools"

    return "end"


def supervisor_router(
        state
):
    print(state)
    return state[
        "next_agent"
    ]
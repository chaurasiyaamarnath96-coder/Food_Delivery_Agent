def approval_router(state):

    if state["approved"]:
        return "execute"

    return "cancel"
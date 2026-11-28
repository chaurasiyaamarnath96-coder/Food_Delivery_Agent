from utils.logger import log_state


def reject_order(state):
    log_state(
        "REJECT NODE",
        state
    )
    
    return {
        "message": state["message"]
    }
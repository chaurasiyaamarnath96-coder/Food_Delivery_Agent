from data.menu import MENU
from utils.logger import log_state

def check_menu(state):
    log_state(
        "CHECK MENU NODE",
        state
    )

    for item in state["items"]:
        if item["name"] not in MENU:
            return {
                "message": f"Sorry, we don't have {item['name']} on the menu.",
                "logs": ["Menu validation failed."]
            }
    return {
        "logs": ["Menu validation passed."]
    }
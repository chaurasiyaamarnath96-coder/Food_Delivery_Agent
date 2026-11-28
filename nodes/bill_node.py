from data.menu import MENU
from utils.logger import log_state

def calculate_bill(state):
    log_state(
        "BILL NODE",
        state
    )
    
    total = 0

    for item in state["items"]:
        total += MENU[item["name"]] * item["qty"]
    return {
        "total_price": total,
        "logs": ["Bill calculated successfully."]
    }
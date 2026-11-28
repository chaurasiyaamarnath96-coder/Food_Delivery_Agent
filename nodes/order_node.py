from utils.logger import log_state

def take_order(state):
    
    log_state(
        "ORDER NODE",
        state
    )

    parts = state["user_input"].split()
    items = []
    for i in range(0, len(parts), 2):

        item_name = parts[i]
        item_qty = int(parts[i + 1])    
        items.append({
            "name": item_name,
            "qty": item_qty
        })

    return {
        "items": items,
        "logs": ["Order parsed successfully."]
    }
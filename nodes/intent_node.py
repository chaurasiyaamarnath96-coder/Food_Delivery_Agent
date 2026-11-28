def detect_intent(state):

    text = state[
        "user_input"
    ].lower()

    if "price" in text:
        return {
            "intent": "price"
        }

    return {
        "intent": "recommendation"
    }
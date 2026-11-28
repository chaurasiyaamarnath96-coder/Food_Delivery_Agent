def supervisor(state):
    user_input = (
        state["messages"][-1].content.lower()
    )

    if (
        "price" in user_input
        or
        "menu" in user_input
    ):
        print("routing menu")
        return {
            "next_agent":
            "menu"
        }
    elif (
        "recommend"
        in user_input
        or
        "spicy"
        in user_input
        or
        "cheesy"
        in user_input
    ):
        print("routing recommendation")
        return {
            "next_agent":"recommendation"
        }
    else:
        print("routing order")
        return {
            "next_agent":
            "order"
        }
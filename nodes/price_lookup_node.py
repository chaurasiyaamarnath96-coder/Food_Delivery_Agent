from tools.price_tool import get_price


def price_lookup(state):

    text = state["user_input"].lower()

    menu_items = [
        "burger",
        "pizza",
        "sandwich"
    ]

    item_found = None

    for item in menu_items:

        if item in text:
            item_found = item
            break

    if item_found is None:
        return {
            "answer": "Sorry, I could not find that item."
        }

    price = get_price(item_found)

    return {
        "answer":
            f"The price of {item_found} is ₹{price}."
    }
from langchain_core.tools import tool
from data.menu import MENU


@tool
def get_price(item_name:str):
    """
    Return the price of a food item.
    """
    return MENU.get(
        item_name.lower(),
        "Item not found"
    )

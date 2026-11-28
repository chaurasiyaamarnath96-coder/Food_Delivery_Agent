from langchain_core.tools import tool
from data.menu import MENU

@tool
def is_item_available(item_name:str):
    """Check if a menu item
    exists.
    """
    return item_name.lower() in MENU
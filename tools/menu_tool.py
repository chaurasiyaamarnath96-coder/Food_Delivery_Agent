from langchain_core.tools import tool
from data.menu import MENU

@tool
def get_menu():
    """
    Return complete menu.
    """
    return list(
        MENU.keys()
    )
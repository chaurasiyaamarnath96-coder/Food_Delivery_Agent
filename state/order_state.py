from typing import TypedDict, List
from typing import Annotated
from operator import add
class MenuItem(TypedDict):
    name: str
    qty: int

class FoodOrderState(TypedDict):
    user_input : str
    items : List[MenuItem]
    quantity : int
    total_price : float
    message : str
    logs: Annotated[List[str], add]
    
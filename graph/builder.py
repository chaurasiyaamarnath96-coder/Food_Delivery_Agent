from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.order_state import FoodOrderState

from nodes.order_node import take_order
from nodes.menu_node import check_menu
from nodes.bill_node import calculate_bill
from nodes.reject_node import reject_order

from graph.routes import menu_router


builder = StateGraph(FoodOrderState)

builder.add_node(
    "take_order",
    take_order
)

builder.add_node(
    "check_menu",
    check_menu
)

builder.add_node(
    "calculate_bill",
    calculate_bill
)

builder.add_node(
    "reject_order",
    reject_order
)

builder.add_edge(
    START,
    "take_order"
)

builder.add_edge(
    "take_order",
    "check_menu"
)

builder.add_conditional_edges(
    "check_menu",
    menu_router,
    {
        "bill": "calculate_bill",
        "reject": "reject_order"
    }
)

builder.add_edge(
    "calculate_bill",
    END
)

builder.add_edge(
    "reject_order",
    END
)

graph = builder.compile()
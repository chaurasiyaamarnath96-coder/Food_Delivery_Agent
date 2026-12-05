from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day29_state import (
    HTTLState
)

from nodes.planner_node import (
    planner
)

from nodes.approval_node import (
    approval_node
)

from nodes.executor_node import (
    executor
)

from nodes.reject_node29 import (
    reject_node
)

from routers.approval_router import (
    approval_router
)

builder = StateGraph(
    HTTLState
)

builder.add_node(
    "planner",
    planner
)

builder.add_node(
    "approval",
    approval_node
)

builder.add_node(
    "execute",
    executor
)

builder.add_node(
    "reject",
    reject_node
)

builder.add_edge(
    START,
    "planner"
)

builder.add_edge(
    "planner",
    "approval"
)

builder.add_conditional_edges(
    "approval",

    approval_router,

    {
        "execute":
            "execute",

        "reject":
            "reject"
    }
)

builder.add_edge(
    "execute",
    END
)

builder.add_edge(
    "reject",
    END
)

graph = builder.compile()
from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day30_state import (
    WorkflowState
)

from nodes.planner_node import (
    planner
)

from nodes.profile_retriever_node import (
    retrieve_profile
)

from nodes.retriever_node import (
    retrieve_context
)

from nodes.approval_node import (
    approval_node
)

from nodes.executor_node import (
    executor
)

from nodes.cancel_node import (
    cancel_node
)

from routers.approval_router import (
    approval_router
)

builder = StateGraph(
    WorkflowState
)

builder.add_node(
    "planner",
    planner
)

builder.add_node(
    "profile",
    retrieve_profile
)

builder.add_node(
    "retriever",
    retrieve_context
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
    "cancel",
    cancel_node
)

builder.add_edge(
    START,
    "planner"
)

builder.add_edge(
    "planner",
    "profile"
)

builder.add_edge(
    "profile",
    "retriever"
)

builder.add_edge(
    "retriever",
    "approval"
)

builder.add_conditional_edges(
    "approval",

    approval_router,

    {
        "execute":
            "execute",

        "cancel":
            "cancel"
    }
)

builder.add_edge(
    "execute",
    END
)

builder.add_edge(
    "cancel",
    END
)

graph = builder.compile()

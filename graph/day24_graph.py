from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.reflection_state import (
    ReflectionState
)

from nodes.planner_node import (
    planner
)
from nodes.reflection_node import (
    reflector
)

from nodes.executor_node import (
    executor
)

from nodes.reviser_node import (
    reviser
)

builder = StateGraph(
    ReflectionState
)

builder.add_node(
    "planner",
    planner

)

builder.add_node(
    "executer",
    executor
)

builder.add_node(
    "reflector",
    reflector
)

builder.add_node(
    "reviser",
    reviser
)

builder.add_edge(
    START,
    "planner"
)
builder.add_edge(
    "planner",
    "executer"
)
builder.add_edge(
    "executer",
    "reflector"
)
builder.add_edge(
    "reflector",
    "reviser"
)

builder.add_edge(
    "reviser",
    END
)

graph = builder.compile()
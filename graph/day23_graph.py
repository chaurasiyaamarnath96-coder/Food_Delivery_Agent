from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.planning_state import (
    PlanningState
)

from nodes.planner_node import (
    planner
)

from nodes.executor_node import (
    executor
)

builder = StateGraph(
    PlanningState
)

builder.add_node(
    "planner",
    planner
)

builder.add_node(
    "executor",
    executor
)

builder.add_edge(
    START,
    "planner"
)

builder.add_edge(
    "planner",
    "executor"
)

builder.add_edge(
    "executor",
    END
)

graph = builder.compile()
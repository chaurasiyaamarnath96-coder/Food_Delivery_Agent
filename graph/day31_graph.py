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

from nodes.workflow_executer import (
    workflow_executor
)

from nodes.final_generator import (
    final_generator
)

builder = StateGraph(
    WorkflowState
)

builder.add_node(
    "planner",
    planner
)

builder.add_node(
    "executor",
    workflow_executor
)

builder.add_node(
    "final",
    final_generator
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
    "final"
)

builder.add_edge(
    "final",
    END
)

graph = builder.compile()
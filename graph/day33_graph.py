from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day33_state import (
    SQLAgentState
)

from nodes.sql_planner import (
    sql_planner
)

from nodes.sql_executor import (
    sql_executor
)

from nodes.sql_formatter import (
    sql_formatter
)

builder = StateGraph(
    SQLAgentState
)

builder.add_node(
    "planner",
    sql_planner
)

builder.add_node(
    "executor",
    sql_executor
)

builder.add_node(
    "formatter",
    sql_formatter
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
    "formatter"
)

builder.add_edge(
    "formatter",
    END
)

graph = builder.compile()
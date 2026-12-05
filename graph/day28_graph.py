from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day28_state import (
    MultiAgentState
)

from nodes.planner_agent import (
    planner
)

from nodes.critic_agent import (
    critic
)

from nodes.writer_agent import (
    writer
)

builder = StateGraph(
    MultiAgentState
)

builder.add_node(
    "planner",
    planner
)

builder.add_node(
    "critic",
    critic
)

builder.add_node(
    "writer",
    writer
)

builder.add_edge(
    START,
    "planner"
)

builder.add_edge(
    "planner",
    "critic"
)

builder.add_edge(
    "critic",
    "writer"
)

builder.add_edge(
    "writer",
    END
)

graph = builder.compile()
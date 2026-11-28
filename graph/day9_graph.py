from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.agent_state import (
    AgentState
)

from nodes.agent_node import (
    run_agent
)

builder = StateGraph(
    AgentState
)

builder.add_node(
    "run_agent",
    run_agent
)

builder.add_edge(
    START,
    "run_agent"
)

builder.add_edge(
    "run_agent",
    END
)

graph = builder.compile()
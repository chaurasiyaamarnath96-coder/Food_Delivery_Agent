from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day10_state import (
    AgentState_1
)

from nodes.recommendation_agent import (
    recommend_agent
)

builder = StateGraph(
    AgentState_1
)

builder.add_node(
    "recommend",
    recommend_agent
)

builder.add_edge(
    START,
    "recommend"
)

builder.add_edge(
    "recommend",
    END
)

recommendation_subgraph = (
    builder.compile()
)
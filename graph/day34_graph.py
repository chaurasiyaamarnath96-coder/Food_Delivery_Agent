from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day34_state import (
    ResearchState
)

from nodes.research_agent import (
    researcher
)

from nodes.analyzer_agent import (
    analyzer
)

from nodes.research_writer import (
    researcher_writer
)

builder = StateGraph(
    ResearchState
)

builder.add_node(
    "researcher",
    researcher
)

builder.add_node(
    "analyzer",
    analyzer
)

builder.add_node(
    "writer",
    researcher_writer
)

builder.add_edge(
    START,
    "researcher"
)

builder.add_edge(
    "researcher",
    "analyzer"
)

builder.add_edge(
    "analyzer",
    "writer"
)

builder.add_edge(
    "writer",
    END
)

graph = builder.compile()
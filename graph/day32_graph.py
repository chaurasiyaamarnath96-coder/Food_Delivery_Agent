from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day32_state import (
    EmailState
)

from nodes.email_writer import (
    email_writer
)

from nodes.email_reviewer import (
    email_reviewer
)

from nodes.email_improver import (
    email_improver
)

builder = StateGraph(
    EmailState
)

builder.add_node(
    "writer",
    email_writer
)

builder.add_node(
    "reviewer",
    email_reviewer
)

builder.add_node(
    "improver",
    email_improver
)

builder.add_edge(
    START,
    "writer"
)

builder.add_edge(
    "writer",
    "reviewer"
)

builder.add_edge(
    "reviewer",
    "improver"
)

builder.add_edge(
    "improver",
    END
)

graph = builder.compile()
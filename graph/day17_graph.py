from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.rag_state import (
    RAGstate
)

from nodes.retriever_node import (
    retrieve_context
)

from nodes.rag_agent import (
    rag_answer
)

builder = StateGraph(
    RAGstate
)

builder.add_node(
    "retrieve_context",
    retrieve_context
)

builder.add_node(
    "rag_answer",
    rag_answer
)

builder.add_edge(
    START,
    "retrieve_context"
)

builder.add_edge(
    "retrieve_context",
    "rag_answer"
)

builder.add_edge(
    "rag_answer",
    END
)

graph = builder.compile()
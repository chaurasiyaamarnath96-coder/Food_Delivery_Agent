from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.conversational_rag_state import (
    ConversationalRAGState
)

from nodes.query_rewriter import (
    rewrite_query
)

from nodes.retriever_node import (
    retrieve_context
)

from nodes.rag_agent import (
    rag_answer
)


builder = StateGraph(
    ConversationalRAGState
)

# Nodes

builder.add_node(
    "rewrite_query",
    rewrite_query
)

builder.add_node(
    "retrieve_context",
    retrieve_context
)

builder.add_node(
    "rag_answer",
    rag_answer
)

# Flow

builder.add_edge(
    START,
    "rewrite_query"
)

builder.add_edge(
    "rewrite_query",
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
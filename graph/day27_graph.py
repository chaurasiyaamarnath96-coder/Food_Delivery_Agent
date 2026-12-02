from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day27_state import (
    UserMemoryState
)

from nodes.memory_extractor_node import (
    memory_extractor
)

from nodes.profile_retriever_node import (
    retrieve_profile
)

from nodes.assistant_node import (
    assistant
)

builder = StateGraph(
    UserMemoryState
)

builder.add_node(
    "memory_extractor",
    memory_extractor
)

builder.add_node(
    "retrieve_profile",
    retrieve_profile
)

builder.add_node(
    "assistant",
    assistant
)

builder.add_edge(
    START,
    "memory_extractor"
)

builder.add_edge(
    "memory_extractor",
    "retrieve_profile"
)

builder.add_edge(
    "retrieve_profile",
    "assistant"
)

builder.add_edge(
    "assistant",
    END
)

graph = builder.compile()
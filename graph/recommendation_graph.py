from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.recommendation_state import (
    RecommendationState
)

from nodes.recommendation_node import (
    recommend_food
)


builder = StateGraph(
    RecommendationState
)

builder.add_node(
    "recommend_food",
    recommend_food
)

builder.add_edge(
    START,
    "recommend_food"
)

builder.add_edge(
    "recommend_food",
    END
)

graph = builder.compile()
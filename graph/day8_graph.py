from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.recommendation_state import (
    RecommendationState
)

from nodes.intent_node import (
    detect_intent
)

from nodes.price_lookup_node import (
    price_lookup
)

from nodes.recommendation_node import (
    recommend_food
)

from graph.routes import (
    intent_router
)


builder = StateGraph(
    RecommendationState
)

builder.add_node(
    "detect_intent",
    detect_intent
)

builder.add_node(
    "price_lookup",
    price_lookup
)

builder.add_node(
    "recommend_food",
    recommend_food
)

builder.add_edge(
    START,
    "detect_intent"
)

builder.add_conditional_edges(
    "detect_intent",
    intent_router,
    {
        "price":
            "price_lookup",

        "recommendation":
            "recommend_food"
    }
)

builder.add_edge(
    "price_lookup",
    END
)

builder.add_edge(
    "recommend_food",
    END
)

graph = builder.compile()

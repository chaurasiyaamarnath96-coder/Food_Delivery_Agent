from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.day14_state import (
    AgentState_2
)
from nodes.supervisor_node import (
    supervisor
)

from nodes.menu_agent import (
    menu1_agent
)

from nodes.recommendation_agent import (
    recommend_agent
)

from nodes.order_agent import (
    order_agent
)

from graph.routes import (
    supervisor_router
)

builder = StateGraph(
    AgentState_2
)


builder.add_node(
    "supervisor",
    supervisor
)

builder.add_node(
    "menu_agent",
    menu1_agent
)

builder.add_node(
    "recommendation_agent",
    recommend_agent
)

builder.add_node(
    "order_agent",
    order_agent
)

builder.add_edge(
    START,
    "supervisor"
)

builder.add_conditional_edges(
    "supervisor",
    supervisor_router,
    {
        "menu":"menu_agent",
        "recommendation":"recommendation_agent",
        "order":"order_agent"
    }
)

builder.add_edge(
    "menu_agent",
    END
)

builder.add_edge(
    "recommendation_agent",
    END
)

builder.add_edge(
    "order_agent",
    END
)

graph = builder.compile()
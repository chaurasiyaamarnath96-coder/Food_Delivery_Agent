from langgraph.graph import (
    StateGraph,
    START,
    END
)
from langgraph.prebuilt import (
    ToolNode
)

from graph.routes import (
    tool_router
)

from langgraph.checkpoint.sqlite import (
    SqliteSaver
)

sqlite_cm = SqliteSaver.from_conn_string(
    "chat.db"
)

memory = sqlite_cm.__enter__()

print(memory)

from state.day10_state import (
    AgentState_1
)

from nodes.agent_node import (
    call_model
)

from tools.tool_registry import (
    TOOLS
)

from graph.routes import (
    tool_router
)

builder = StateGraph(
    AgentState_1
)

builder.add_node(
    "agent",
    call_model

)

builder.add_node(
    "tools",
    ToolNode(TOOLS)
)

builder.add_edge(
    START,
    "agent"
)

builder.add_conditional_edges(
    "agent",
    tool_router,
    {
        "tools": "tools",
        "end": END
    }
)

builder.add_edge(
    "tools",
    "agent"
)
graph = builder.compile(
    checkpointer=memory
)
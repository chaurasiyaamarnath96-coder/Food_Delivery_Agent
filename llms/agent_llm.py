from llms.ollama_model import llm

from tools.tool_registry import (
    TOOLS
)

agent_llm = llm.bind_tools(
    TOOLS
)
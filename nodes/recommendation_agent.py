from llms.agent_llm import (
    agent_llm
)

def recommend_agent(state):
    response = (
        agent_llm.invoke(
            state["messages"]
        )
    )
    return {
        "messages": [
            response
        ]
    }
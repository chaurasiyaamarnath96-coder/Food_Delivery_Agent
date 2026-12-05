from llms.agent_llm import (
    llm
)

def planner(state):

    goal = (
        state["messages"][-1].content
    )

    prompt = f"""
You are a Planning expert.

Create a detailed plan.

Goal: 

{goal}

"""

    response = llm.invoke(
        prompt
    )

    return {
        "plan": response.content
    }
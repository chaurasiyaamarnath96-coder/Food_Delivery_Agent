from llms.ollama_model import (
    llm
)


def planner(state):

    goal = (
        state["messages"][-1]
        .content
    )

    prompt = f"""
Create a workflow plan.

Goal:

{goal}

Return short execution steps.
"""

    response = llm.invoke(
        prompt
    )

    return {
        "plan":
            response.content
    }
from llms.ollama_model import (
    llm
)


def critic(state):

    plan = state["plan"]

    prompt = f"""
You are a critic.

Review this plan.

Plan:

{plan}

Find weaknesses and
suggest improvements.
"""

    response = llm.invoke(
        prompt
    )

    return {
        "critique":
            response.content
    }
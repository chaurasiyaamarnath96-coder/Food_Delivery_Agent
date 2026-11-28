from llms.ollama_model import (
    llm
)
from utils.logger import log_state

def planner(state):
    log_state("planner",state)

    goal = (
        state["messages"][-1].content
    )

    prompt = f"""
You are an expert planning agent.

Break the following goal into numbered steps.

Example:

Goal:
Organize a birthday party

Plan:
1. Determine budget
2. Create guest list
3. Choose venue
4. Select food
5. Send invitations

Now create a plan for:

Goal:
{goal}

Return ONLY the numbered plan.
"""
    response = llm.invoke(prompt)
    print("\nPLAN GENERATED:")
    print(response.content)
    return {
        "plan":
        response.content
    }
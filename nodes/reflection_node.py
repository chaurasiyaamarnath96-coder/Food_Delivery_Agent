from llms.ollama_model import (
    llm
)

def reflector(state):
    result = state["result"]

    prompt= f"""
You are a critic.
Review the answer.
Answer:
{result}
Identify:
1. Missing details
2. Weaknesses
3. Improvements
"""

    response = llm.invoke(
        prompt
    )
    return {
        "reflection":
        response.content
    }
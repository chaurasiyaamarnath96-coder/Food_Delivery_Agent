from llms.ollama_model import (
    llm
)

def reviser(state):

    result = state["result"]

    reflection = (
        state["reflection"]
    )

    prompt = f"""
Improve the answer.
Original Answer:
{result}
critique:
{reflection}
Generate an improved answer.
"""
    response = llm.invoke(prompt)
    return {
        "final_answer":
        response.content
    }

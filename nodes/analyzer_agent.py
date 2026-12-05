from llms.ollama_model import (
    llm
)


def analyzer(state):

    notes = (
        state["research_notes"]
    )

    prompt = f"""
Analyze the research notes.

Research Notes:

{notes}

Create key findings and insights.
"""

    response = llm.invoke(
        prompt
    )

    return {
        "analysis":
            response.content
    }
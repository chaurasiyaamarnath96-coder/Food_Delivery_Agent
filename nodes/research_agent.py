from llms.ollama_model import (
    llm
)


def researcher(state):

    question = (
        state["messages"][-1]
        .content
    )

    prompt = f"""
You are a research assistant.

Research the following topic.

Question:

{question}

Generate research notes.

Be detailed.
"""

    response = llm.invoke(
        prompt
    )

    return {
        "research_notes":
            response.content
    }
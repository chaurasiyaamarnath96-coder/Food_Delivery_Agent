from llms.ollama_model import (
    llm
)

from langchain_core.messages import (
    AIMessage
)


def final_generator(state):

    question = (
        state["messages"][-1].content
    )

    prompt = f"""

User Request:
{question}

Workflow Results:

{state["tool_results"]}

Generate final response.

"""

    response = llm.invoke(
        prompt
    )

    return {
        "final_answer":
        response.content,

        "messages": [
            AIMessage(
                content=response.content
            )
        ]
    }
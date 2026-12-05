from llms.ollama_model import (
    llm
)

from langchain_core.messages import (
    AIMessage
)


def executor(state):

    prompt = f"""
Execute this plan:

{state['plan']}
"""

    response = llm.invoke(
        prompt
    )

    return {

        "result":
            response.content,

        "messages": [
            AIMessage(
                content=response.content
            )
        ]
    }
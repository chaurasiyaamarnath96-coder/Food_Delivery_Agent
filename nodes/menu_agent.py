from llms.agent_llm import agent_llm
from langchain_core.messages import AIMessage


def menu1_agent(state):

    try:

        response = agent_llm.invoke(
            state["messages"]
        )

        return {
            "messages": [
                response
            ]
        }

    except Exception as e:

        print(
            f"Gemini Error: {e}"
        )

        return {
            "messages": [
                AIMessage(
                    content=(
                        "Gemini is currently busy. "
                        "Please try again in a few moments."
                    )
                )
            ]
        }
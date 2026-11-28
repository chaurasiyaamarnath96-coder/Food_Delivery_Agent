from llms.agent_llm import (
    agent_llm
)


# def run_agent(state):

#     response = agent_llm.invoke(
#         state["user_input"]
#     )
#     print("\n===== RAW RESPONSE ========")
#     print(response)

#     return {
#         "ai_response":
#             response.content
#     }

def call_model(state):
    response = agent_llm.invoke(
        state["messages"]
    )

    return {
        "messages":[
            response
        ]
    }
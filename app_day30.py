from langchain_core.messages import (
    HumanMessage
)

from graph.day30_graph import (
    graph
)


while True:

    q = input("\nGoal: ")

    if q == "exit":
        break

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=q
                )
            ]
        }
    )

    print("\nFINAL ANSWER:\n")

    print(
        result["messages"][-1]
        .content
    )
from langchain_core.messages import (
    HumanMessage
)

from graph.day27_graph import (
    graph
)


while True:

    q = input(
        "\nYou: "
    )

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

    print(
        "\nAI:"
    )

    print(
        result["messages"][-1]
        .content
    )
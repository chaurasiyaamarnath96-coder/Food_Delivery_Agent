from langchain_core.messages import (
    HumanMessage
)

from graph.day33_graph import (
    graph
)

while True:

    q = input(
        "\nSQL Question: "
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
        "\nANSWER:\n"
    )

    print(
        result["messages"][-1]
        .content
    )
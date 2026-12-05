from langchain_core.messages import (
    HumanMessage
)

from graph.day29_graph import (
    graph
)

while True:

    q = input(
        "\nGoal: "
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
        "\nPLAN:\n"
    )

    print(
        result["plan"]
    )

    print(
    "\nAPPROVED:\n"
    )

    print(
        result["approved"]
    )

    if result["approved"]:

        print(
            "\nRESULT:\n"
        )

        print(
            result["result"]
        )

    else:

        print(
            "\nRESULT:\n"
        )

        print(
            result["messages"][-1].content
        )

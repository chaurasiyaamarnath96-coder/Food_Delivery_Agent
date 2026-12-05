from langchain_core.messages import (
    HumanMessage
)

from graph.day28_graph import (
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
        "\nCRITIQUE:\n"
    )

    print(
        result["critique"]
    )

    print(
        "\nFINAL:\n"
    )

    print(
        result["final_answer"]
    )

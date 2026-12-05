from langchain_core.messages import (
    HumanMessage
)

from graph.day31_graph import (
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
    print(result["plan"])

    print(
        "\nTOOL RESULTS:\n"
    )
    print(result["tool_results"])

    print(
        "\nFINAL:\n"
    )
    print(result["final_answer"])
from langchain_core.messages import (
    HumanMessage
)

from graph.day24_graph import (
    graph
)

while True:

    goal = input(
        "\nGoal: "
    )

    if goal == "exit": 
        break

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=goal
                )
            ]
        }
    )

    print(
        "\nPLAN:\n"
    )

    print(result["plan"])

    print(
        "\nEXECUTION:\n"
    )

    print(result["result"])

    print(
        "\nREFLECTION:\n"
    )

    print(result["reflection"])

    print(
        "\nFINAL ANSWER:\n"
    )

    print(
        result["final_answer"]
    )
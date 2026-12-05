from langchain_core.messages import (
    HumanMessage
)

from graph.day34_graph import (
    graph
)

while True:

    q = input(
        "\nResearch Topic: "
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

    print("\nRESEARCH NOTES:\n")
    print(result["research_notes"])

    print("\nANALYSIS:\n")
    print(result["analysis"])

    print("\nFINAL REPORT:\n")
    print(result["final_answer"])
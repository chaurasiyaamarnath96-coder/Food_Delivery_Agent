from langchain_core.messages import (
    HumanMessage
)

from graph.day14_graph import (
    graph
)

THREAD_ID = "amar"


def main():

    print(
        "\n=== DAY 15 MULTI AGENT SYSTEM ===\n"
    )

    while True:

        question = input(
            "\nYou: "
        )

        if question.lower() == "exit":
            break

        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(
                        content=question
                    )
                ]
            },

            config={
                "configurable": {
                    "thread_id":
                        THREAD_ID
                }
            }
        )

        last_message = (
            result["messages"][-1]
        )

        content = last_message.content

        if isinstance(
            content,
            list
        ):

            output = ""

            for part in content:

                if isinstance(
                    part,
                    dict
                ):
                    output += (
                        part.get(
                            "text",
                            ""
                        )
                    )

            print(
                "\nAI:",
                output
            )

        else:

            print(
                "\nAI:",
                content
            )


if __name__ == "__main__":
    main()
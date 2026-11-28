from langchain_core.messages import (
    HumanMessage,
    AIMessage
)


def main():

    messages = []

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        messages.append(
            HumanMessage(
                content=user_input
            )
        )

        ai_response = (
            f"You said: {user_input}"
        )

        messages.append(
            AIMessage(
                content=ai_response
            )
        )

        print(
            f"Agent: {ai_response}"
        )

    print("\n\nCOMPLETE CHAT HISTORY\n")

    for msg in messages:
        print(msg)


if __name__ == "__main__":
    main()
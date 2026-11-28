from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)


def show_conversation(messages):

    print("\n===== CONVERSATION =====\n")

    for msg in messages:

        if isinstance(msg, SystemMessage):
            print(f"SYSTEM : {msg.content}")

        elif isinstance(msg, HumanMessage):
            print(f"USER   : {msg.content}")

        elif isinstance(msg, AIMessage):
            print(f"AGENT  : {msg.content}")

    print()


def main():

    messages = []

    # Agent instructions
    messages.append(
        SystemMessage(
            content=(
                "You are a Food Delivery Assistant."
            )
        )
    )

    # User message
    messages.append(
        HumanMessage(
            content="I want a burger."
        )
    )

    # AI response
    messages.append(
        AIMessage(
            content=(
                "How many burgers would you like?"
            )
        )
    )

    # User reply
    messages.append(
        HumanMessage(
            content="3"
        )
    )

    # AI reply
    messages.append(
        AIMessage(
            content=(
                "Added 3 burgers to your cart."
            )
        )
    )

    show_conversation(messages)

    print("===== RAW OBJECTS =====\n")

    for msg in messages:
        print(msg)


if __name__ == "__main__":
    main()
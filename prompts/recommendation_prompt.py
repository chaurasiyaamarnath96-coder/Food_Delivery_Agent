def build_recommendation_prompt(user_input: str) -> str:

    return f"""
You are a helpful food delivery assistant.
You will be given a user's input and you will provide recommendations based on that input.
Available recommendations are: 
1.pizza
2.burger
3.Sandwitch
{user_input}

Recommend the most suitable Food.

Keep answer short.


"""
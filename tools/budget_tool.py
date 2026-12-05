from langchain_core.tools import tool

@tool

def calculate_budget(
    people: int,
    budget: int
):
    """
    Calculate the budget per person based on the number of people and total budget."""
    return {
        "people": people,
        "budget": budget,
        "budget_per_person": budget / people if people > 0 else 0
    }
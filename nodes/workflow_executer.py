from tools.menu_tool import (
    get_menu
)

from tools.budget_tool import (
    calculate_budget
)

def workflow_executor(state):

    menu = get_menu.invoke({})

    budget = calculate_budget.invoke({
        "people": 4,
        "budget": 1000
    })

    result = f"""
Menu: 
{menu}
Budget: 
{budget}
"""

    return {
        "tool_results": result
    }
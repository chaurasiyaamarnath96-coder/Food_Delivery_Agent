from llms.gemini_llm import client

from prompts.recommendation_prompt import build_recommendation_prompt

from utils.logger import log_state

def recommend_food(state):
    log_state("RECOMMENDATION NODE",
              state
              )


    prompt = build_recommendation_prompt(
        state["user_input"]
        )
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return {
        "answer":response.text
    }
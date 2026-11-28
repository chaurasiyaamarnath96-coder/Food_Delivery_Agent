from typing import  TypedDict

class RecommendationState(TypedDict,total=False):

    user_input: str

    intent: str

    answer: str

    recommendations: str
from .base_agent import BaseAgent
from tools.recommendation_tool import recommend_action


class RecommendationAgent(BaseAgent):

    def run(self, query: str):

        area = "Bengaluru"
        crime_type = "Theft"

        return recommend_action.invoke({
            "area": area,
            "crime_type": crime_type
        })
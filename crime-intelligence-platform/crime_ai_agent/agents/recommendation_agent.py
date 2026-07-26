from .base_agent import BaseAgent
from ..tools.recommendation_tool import recommend_action
from ..utils.parser import parse_search_query


class RecommendationAgent(BaseAgent):

    def run(self, query: str):

        filters = parse_search_query(query)
        area = filters["area"] or "Bengaluru"
        crime_type = filters["crime_type"] or "Theft"

        return recommend_action.invoke({
            "area": area,
            "crime_type": crime_type
        })
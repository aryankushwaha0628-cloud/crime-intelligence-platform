from .base_agent import BaseAgent
from .search_agent import SearchAgent
from .analytics_agent import AnalyticsAgent
from .prediction_agent import PredictionAgent
from .report_agent import ReportAgent
from .recommendation_agent import RecommendationAgent


class CommanderAgent(BaseAgent):

    def __init__(self):
        self.search_agent = SearchAgent()
        self.analytics_agent = AnalyticsAgent()
        self.prediction_agent = PredictionAgent()
        self.report_agent = ReportAgent()
        self.recommendation_agent = RecommendationAgent()

    def run(self, query: str):

        query = query.lower()

        if any(word in query for word in ["search", "find", "investigate"]):
            return self.search_agent.run(query)

        elif any(word in query for word in ["analytics", "analysis", "hotspot", "trend"]):
            return self.analytics_agent.run(query)

        elif "predict" in query:
            return self.prediction_agent.run(query)

        elif any(word in query for word in ["report", "briefing"]):
            return self.report_agent.run(query)

        elif any(word in query for word in ["recommend", "suggest", "prevent", "deployment"]):
            return self.recommendation_agent.run(query)

        return "I couldn't understand your request."
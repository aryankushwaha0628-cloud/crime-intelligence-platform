from ..core.intent_classifier import IntentClassifier
from ..utils.console import enable_utf8_console
from .base_agent import BaseAgent
from .search_agent import SearchAgent
from .analytics_agent import AnalyticsAgent
from .prediction_agent import PredictionAgent
from .report_agent import ReportAgent
from .recommendation_agent import RecommendationAgent
from ..core.constants import Intent

class CommanderAgent(BaseAgent):

    def __init__(self):

        # Ensure console can handle UTF-8 (emoji) when running locally
        try:
            enable_utf8_console()
        except Exception:
            pass

        self.classifier = IntentClassifier()

        self.search_agent = SearchAgent()

        self.analytics_agent = AnalyticsAgent()

        self.prediction_agent = PredictionAgent()

        self.report_agent = ReportAgent()

        self.recommendation_agent = RecommendationAgent()
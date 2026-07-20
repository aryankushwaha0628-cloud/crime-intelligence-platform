from .base_agent import BaseAgent
from .search_agent import SearchAgent
from .analytics_agent import AnalyticsAgent
from .prediction_agent import PredictionAgent
from .report_agent import ReportAgent
from .recommendation_agent import RecommendationAgent

from ..core.intent_classifier import IntentClassifier
from ..core.constants import Intent


class CommanderAgent(BaseAgent):

    def __init__(self):

        self.classifier = IntentClassifier()

        self.search_agent = SearchAgent()
        self.analytics_agent = AnalyticsAgent()
        self.prediction_agent = PredictionAgent()
        self.report_agent = ReportAgent()
        self.recommendation_agent = RecommendationAgent()

    def run(self, query: str):

        query = query.strip()

        # ------------------------------------
        # Detect Intent
        # ------------------------------------
        intent_result = self.classifier.classify(query)

        # ------------------------------------
        # Greeting
        # ------------------------------------
        if intent_result.intent == Intent.GREETING:

            return """
👋 Hello! Welcome to the Crime Intelligence AI Assistant.

I can help you with:

• 🔍 Crime Search
• 📊 Crime Analytics
• 📍 Crime Hotspots
• 📈 Crime Prediction
• 📄 Intelligence Reports
• 🚔 Deployment Recommendations

Try asking:

• Show crime hotspots
• Search robbery cases
• Predict crimes in Delhi
• Generate intelligence report
"""

        # ------------------------------------
        # Search
        # ------------------------------------
        elif intent_result.intent == Intent.SEARCH:
            return self.search_agent.run(query)

        # ------------------------------------
        # Analytics
        # ------------------------------------
        elif intent_result.intent == Intent.ANALYTICS:
            return self.analytics_agent.run(query)

        # ------------------------------------
        # Hotspot
        # ------------------------------------
        elif intent_result.intent == Intent.HOTSPOT:
            return self.analytics_agent.run(query)

        # ------------------------------------
        # Prediction
        # ------------------------------------
        elif intent_result.intent == Intent.PREDICTION:
            return self.prediction_agent.run(query)

        # ------------------------------------
        # Report
        # ------------------------------------
        elif intent_result.intent == Intent.REPORT:
            return self.report_agent.run(query)

        # ------------------------------------
        # Recommendation
        # ------------------------------------
        elif intent_result.intent == Intent.RECOMMENDATION:
            return self.recommendation_agent.run(query)

        # ------------------------------------
        # Goodbye / Thanks
        # ------------------------------------
        elif intent_result.intent == Intent.GOODBYE:

            return """
😊 You're welcome!

If you need further assistance, just ask.

Stay Safe 🚔
"""

        # ------------------------------------
        # Unknown Intent
        # ------------------------------------
        else:

            return """
❌ I couldn't understand your request.

You can ask things like:

• Search robbery cases in Delhi
• Show crime hotspots
• Show crime analytics
• Predict crimes in Kanpur
• Generate intelligence report
• Recommend police deployment
"""
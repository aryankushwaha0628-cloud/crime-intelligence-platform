from .base_agent import BaseAgent

from tools.analytics import analytics
from tools.hotspot import hotspot
from tools.trend_analysis_tool import explain_crime_trend


ANALYTICS_KEYWORDS = [
    "analytics",
    "statistics",
    "stats",
    "summary",
    "dashboard"
]

HOTSPOT_KEYWORDS = [
    "hotspot",
    "hotspots",
    "dangerous",
    "risk"
]

TREND_KEYWORDS = [
    "trend",
    "increase",
    "decrease",
    "why",
    "analysis"
]


class AnalyticsAgent(BaseAgent):

    def run(self, query: str):

        query = query.lower()

        if any(word in query for word in TREND_KEYWORDS):
            return explain_crime_trend.invoke(query)

        if any(word in query for word in HOTSPOT_KEYWORDS):
            return hotspot.invoke({})

        return analytics.invoke({})
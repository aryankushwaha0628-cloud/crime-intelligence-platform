from .base_agent import BaseAgent

from ..tools.report_generator import generate_crime_report
from ..tools.briefing_tool import crime_briefing


REPORT_KEYWORDS = [
    "report",
    "daily report",
    "crime report",
    "weekly report"
]

BRIEFING_KEYWORDS = [
    "briefing",
    "intelligence briefing",
    "police briefing",
    "daily briefing"
]


class ReportAgent(BaseAgent):

    def run(self, query: str):

        query = query.lower()

        if any(word in query for word in BRIEFING_KEYWORDS):
            return crime_briefing.invoke({})

        return generate_crime_report.invoke({})
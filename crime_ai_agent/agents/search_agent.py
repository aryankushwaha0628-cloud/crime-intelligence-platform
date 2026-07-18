from .base_agent import BaseAgent
from tools.crime_search import search_crimes
from tools.investigation_tool import investigate_cases


class SearchAgent(BaseAgent):

    def run(self, query: str):

        query = query.lower()

        if "investigate" in query or "analyze" in query or "summary" in query:
            return investigate_cases.invoke(query)

        return search_crimes.invoke(query)
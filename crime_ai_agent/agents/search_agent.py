from .base_agent import BaseAgent
from ..tools.crime_search import search_crimes
from ..tools.investigation_tool import investigate_cases
from ..utils.parser import parse_search_query


class SearchAgent(BaseAgent):

    def run(self, query: str):

        query_lower = query.lower()

        if "investigate" in query_lower or "analyze" in query_lower or "summary" in query_lower:
            return investigate_cases.invoke(query)

        filters = parse_search_query(query)

        return search_crimes.invoke(filters)
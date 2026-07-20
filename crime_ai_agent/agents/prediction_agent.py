from .base_agent import BaseAgent
from ..tools.prediction import predict_crime
from ..utils.parser import parse_query


class PredictionAgent(BaseAgent):

    def run(self, query: str):

        data = parse_query(query)

        area = data["area"] or "Bengaluru"
        severity = data["severity"] or "High"
        day = data["day"] or "Monday"
        month = data["month"] or "July"
        hour = data["hour"] or 18

        return predict_crime.invoke({
            "area": area,
            "severity": severity,
            "day": day,
            "month": month,
            "hour": hour
        })
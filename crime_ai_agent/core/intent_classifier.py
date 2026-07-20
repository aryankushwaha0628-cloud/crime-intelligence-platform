from .constants import Intent
from .schemas import IntentResult
from .entity_extractor import EntityExtractor


class IntentClassifier:

    def __init__(self):
        self.extractor = EntityExtractor()

    def classify(self, query):

        q = query.lower()

        entities = self.extractor.extract(q)

        if q in ["hi","hello","hey"]:
            return IntentResult(
                intent=Intent.GREETING,
                confidence=1.0,
                entities=entities
            )

        if any(word in q for word in [
            "search",
            "find",
            "show",
            "list"
        ]):
            return IntentResult(
                intent=Intent.SEARCH,
                confidence=0.95,
                entities=entities
            )

        if any(word in q for word in [
            "analytics",
            "analysis",
            "trend"
        ]):
            return IntentResult(
                intent=Intent.ANALYTICS,
                confidence=0.92,
                entities=entities
            )

        if "hotspot" in q:
            return IntentResult(
                intent=Intent.HOTSPOT,
                confidence=0.95,
                entities=entities
            )

        if any(word in q for word in [
            "predict",
            "forecast"
        ]):
            return IntentResult(
                intent=Intent.PREDICTION,
                confidence=0.96,
                entities=entities
            )

        if any(word in q for word in [
            "report",
            "summary"
        ]):
            return IntentResult(
                intent=Intent.REPORT,
                confidence=0.93,
                entities=entities
            )

        if any(word in q for word in [
            "recommend",
            "deployment"
        ]):
            return IntentResult(
                intent=Intent.RECOMMENDATION,
                confidence=0.90,
                entities=entities
            )

        return IntentResult(
            intent=Intent.UNKNOWN,
            confidence=0.40,
            entities=entities
        )
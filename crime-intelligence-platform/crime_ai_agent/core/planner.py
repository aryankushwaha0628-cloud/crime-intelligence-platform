from .constants import Intent
from .schemas import ExecutionPlan


class Planner:

    def create_plan(self, intent):

        if intent.intent == Intent.SEARCH:

            return ExecutionPlan(
                agents=["search"]
            )

        if intent.intent == Intent.ANALYTICS:

            return ExecutionPlan(
                agents=["analytics"]
            )

        if intent.intent == Intent.HOTSPOT:

            return ExecutionPlan(
                agents=["analytics"]
            )

        if intent.intent == Intent.PREDICTION:

            return ExecutionPlan(
                agents=["prediction"]
            )

        if intent.intent == Intent.REPORT:

            return ExecutionPlan(
                agents=["report"]
            )

        if intent.intent == Intent.RECOMMENDATION:

            return ExecutionPlan(
                agents=["recommendation"]
            )

        return ExecutionPlan()
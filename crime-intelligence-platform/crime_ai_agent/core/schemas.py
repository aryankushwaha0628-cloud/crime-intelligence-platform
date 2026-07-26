from dataclasses import dataclass, field

@dataclass
class ExecutionPlan:

    agents: list = field(default_factory=list)


@dataclass
class IntentResult:

    intent: str
    confidence: float
    entities: dict = field(default_factory=dict)
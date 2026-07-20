from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages


class CrimeState(TypedDict):
    query: str
    response: str


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

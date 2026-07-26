from langgraph.graph import StateGraph, END

from .state import CrimeState
from crime_ai_agent.agents.commander_agent import CommanderAgent

commander = CommanderAgent()


def commander_node(state: CrimeState):

    result = commander.run(state["query"])

    return {
        "response": result
    }


builder = StateGraph(CrimeState)

builder.add_node("commander", commander_node)

builder.set_entry_point("commander")

builder.add_edge("commander", END)

crime_graph = builder.compile()
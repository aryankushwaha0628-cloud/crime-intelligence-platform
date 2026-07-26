from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from langchain_ollama import ChatOllama

from graph.state import AgentState
from tools.registry import TOOLS

# Create LLM
llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0
)

# Bind tools
llm_with_tools = llm.bind_tools(TOOLS)


# Assistant Node
def assistant(state: AgentState):

    response = llm_with_tools.invoke(state["messages"])

    return {
        "messages": [response]
    }


# Tool Node
tool_node = ToolNode(TOOLS)


# Build Graph
builder = StateGraph(AgentState)

builder.add_node("assistant", assistant)
builder.add_node("tools", tool_node)

builder.add_edge(START, "assistant")

builder.add_conditional_edges(
    "assistant",
    tools_condition,
)

builder.add_edge("tools", "assistant")

graph = builder.compile()
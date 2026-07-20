from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from tools.registry import TOOLS

from tools.crime_search import search_crimes
from utils.extractor import extract_location
from prompts import SYSTEM_PROMPT


# Initialize the Local LLM (Ollama)
llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0
)
llm_with_tools = llm.bind_tools(TOOLS)


def ask_agent(question):
    """
    Main AI Agent Function
    """
    # Simple inline query routing
    q_lower = question.lower()
    tools = "crime_search" if any(w in q_lower for w in ["search", "find", "cases", "crime", "record"]) else "chat"

    # -------------------------------
    # Crime Search Tool
    # -------------------------------
    if tools == "crime_search":

        # Extract location from user query
        location = extract_location(question)

        # Default location if nothing found
        if location is None:
            location = "Mysuru"

        # Call Crime Search Tool
        data = search_crimes(location)

        # Format Output
        result = "========== Crime Records ==========\n\n"

        for crime in data:
            result += (
                f"Crime Type : {crime['Crime Type']}\n"
                f"Location   : {crime['Location']}\n"
                f"Date       : {crime['Date']}\n"
                f"Status     : {crime['Status']}\n"
                "--------------------------------------\n"
            )

        return result

    # -------------------------------
    # Default Chat
    # -------------------------------
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=question)
    ]

    response = llm.invoke(messages)

    return response.content
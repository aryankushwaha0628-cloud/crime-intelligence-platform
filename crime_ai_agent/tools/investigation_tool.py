from langchain_core.tools import tool
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

SEARCH_API = "http://127.0.0.1:8000/api/crimes/"


@tool
def investigate_cases(query: str):
    """
    Investigate crime cases.

    Use when user asks about

    • robbery
    • theft
    • fraud
    • assault
    • active cases
    • solved cases
    • crime investigation
    """

    try:

        response = requests.get(
            SEARCH_API,
            params={
                "crime_type": query
            }
        )

        if response.status_code != 200:
            return response.text

        crimes = response.json()

        if len(crimes) == 0:
            return "No matching crime records found."

        prompt = f"""
You are a Senior Crime Investigation Officer.

Analyze the following crime records.

{json.dumps(crimes, indent=4)}

Generate

1. Investigation Summary

2. Patterns

3. Key Findings

4. Possible Reasons

5. Recommended Police Actions

Keep the answer professional.
"""

        payload = {
            "model": "qwen2.5:7b",
            "prompt": prompt,
            "stream": False
        }

        llm = requests.post(
            OLLAMA_URL,
            json=payload
        )

        return llm.json()["response"]

    except Exception as e:
        return str(e)
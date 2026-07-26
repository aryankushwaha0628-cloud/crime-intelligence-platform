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

        try:
            llm = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=5
            )

            if llm.status_code == 200:
                return llm.json()["response"]
        except Exception:
            pass

        # Fallback structured response
        fallback = f"🕵️ Crime Investigation Summary (System Fallback)\n"
        fallback += "=" * 45 + "\n\n"
        fallback += "1. Investigation Summary\n"
        fallback += f"   - Searched and analyzed {len(crimes)} crime records.\n\n"

        fallback += "2. Criminal Activity Patterns\n"
        fallback += f"   - Identified Areas: {', '.join(set([c['area'] for c in crimes]))}\n"
        fallback += f"   - Identified Crime Types: {', '.join(set([c['crime_type'] for c in crimes]))}\n\n"

        fallback += "3. Key Findings\n"
        high_severity_count = len([c for c in crimes if c['severity'] in ['High', 'Critical']])
        fallback += f"   - High/Critical Severity cases: {high_severity_count} out of {len(crimes)}\n"
        fallback += f"   - Active status count: {len([c for c in crimes if c['status'].lower() == 'active'])} cases\n\n"

        fallback += "4. Possible Reasons\n"
        fallback += "   - High crime rate in specific sectors may indicate target-rich environments or surveillance gaps.\n\n"

        fallback += "5. Recommended Police Actions\n"
        fallback += "   - Deploy targeted patrols to the areas identified.\n"
        fallback += "   - Speed up resolution of critical and active cases.\n"

        return fallback

    except Exception as e:
        return f"Error occurred: {str(e)}"
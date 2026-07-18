from langchain_core.tools import tool
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

ANALYTICS_API = "http://127.0.0.1:8000/api/analytics/"
HOTSPOT_API = "http://127.0.0.1:8000/api/hotspots/"


@tool
def crime_briefing():
    """
    Generate a professional crime intelligence briefing.

    Use this tool whenever the user asks:

    - Give today's briefing
    - Crime briefing
    - Intelligence briefing
    - Police briefing
    - Daily briefing
    """

    try:

        analytics = requests.get(ANALYTICS_API).json()

        hotspots = requests.get(HOTSPOT_API).json()

        prompt = f"""
You are a Senior Police Intelligence Officer.

Crime Analytics:

{json.dumps(analytics, indent=4)}

Crime Hotspots:

{json.dumps(hotspots, indent=4)}

Generate a professional intelligence briefing.

Use this format:

🚔 Crime Intelligence Briefing

1. Overall Situation

2. Crime Statistics

3. Top Hotspots

4. High Risk Assessment

5. Deployment Strategy

6. Officer Recommendations

Keep the briefing concise and professional.
"""

        payload = {
            "model": "qwen2.5:7b",
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            OLLAMA_URL,
            json=payload
        )

        if response.status_code != 200:
            return response.text

        return response.json()["response"]

    except Exception as e:
        return str(e)
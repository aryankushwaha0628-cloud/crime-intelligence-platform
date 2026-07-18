from langchain_core.tools import tool
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

ANALYTICS_API = "http://127.0.0.1:8000/api/analytics/"
HOTSPOT_API = "http://127.0.0.1:8000/api/hotspots/"


@tool
def explain_crime_trend(area: str):
    """
    Explain crime trends in an area.

    Use when user asks:

    - Why is crime increasing?
    - Explain crime trend
    - Crime analysis
    - Area analysis
    - Risk analysis
    """

    try:

        analytics = requests.get(ANALYTICS_API).json()

        hotspots = requests.get(HOTSPOT_API).json()

        hotspot = next(
            (h for h in hotspots if h["area"].lower() == area.lower()),
            None
        )

        prompt = f"""
You are a Senior Crime Intelligence Analyst.

Area:
{area}

Crime Analytics:
{json.dumps(analytics, indent=2)}

Hotspot Information:
{json.dumps(hotspot, indent=2)}

Explain:

1. Current Situation
2. Why crime may be increasing
3. Risk Level
4. Likely causes
5. Recommended actions
6. Future outlook

Keep the explanation professional and concise.
"""

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "qwen2.5:7b",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception as e:
        return str(e)
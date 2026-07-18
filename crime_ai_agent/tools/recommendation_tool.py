from langchain_core.tools import tool
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

ANALYTICS_API = "http://127.0.0.1:8000/api/analytics/"
HOTSPOT_API = "http://127.0.0.1:8000/api/hotspots/"


@tool
def recommend_action(area: str, crime_type: str):
    """
    Generate police recommendations.

    Use when the user asks:

    - What should we do?
    - Suggest action plan
    - Recommend deployment
    - Reduce crime
    - Improve security
    """

    try:

        analytics = requests.get(ANALYTICS_API).json()
        hotspots = requests.get(HOTSPOT_API).json()

        prompt = f"""
You are a Senior Police Commissioner.

Area:
{area}

Crime Type:
{crime_type}

Crime Analytics:
{json.dumps(analytics, indent=2)}

Hotspots:
{json.dumps(hotspots, indent=2)}

Generate:

1. Situation Analysis
2. Risk Level
3. Immediate Actions
4. Officer Deployment Plan
5. Technology Recommendations
6. Community Measures
7. Long-Term Strategy

Return the response professionally.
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
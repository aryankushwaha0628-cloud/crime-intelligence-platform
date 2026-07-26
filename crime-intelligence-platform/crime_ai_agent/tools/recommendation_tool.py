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

        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": "qwen2.5:7b",
                    "prompt": prompt,
                    "stream": False
                },
                timeout=5
            )

            if response.status_code == 200:
                return response.json()["response"]
        except Exception:
            pass

        # Fallback structured response
        fallback = f"🚔 AI Police Action Plan (System Fallback)\n"
        fallback += "=" * 45 + "\n"
        fallback += f"Target Area: {area}\n"
        fallback += f"Target Crime Type: {crime_type}\n\n"

        fallback += "1. Situation Analysis\n"
        fallback += f"   Reviewing safety measures for {crime_type} in the {area} region.\n\n"

        fallback += "2. Risk Level\n"
        hotspot_match = next((h for h in hotspots if h["area"].lower() == area.lower()), None)
        risk_label = hotspot_match["risk"] if hotspot_match else "Medium"
        fallback += f"   - Evaluated Area Risk: {risk_label}\n\n"

        fallback += "3. Immediate Actions\n"
        fallback += f"   - Increase police visibility and presence in {area}.\n"
        fallback += f"   - Set up vehicle inspection checkpoints.\n\n"

        fallback += "4. Officer Deployment Plan\n"
        fallback += f"   - Deploy specialized officers and night beats to high-risk parts of {area}.\n\n"

        fallback += "5. Technology Recommendations\n"
        fallback += f"   - Integrate smart CCTV network surveillance around {area}.\n\n"

        fallback += "6. Community Measures\n"
        fallback += "   - Form neighborhood watch and crime awareness programs.\n\n"

        fallback += "7. Long-Term Strategy\n"
        fallback += f"   - Establish deep database intelligence reports on local crime dynamics in {area}.\n"

        return fallback

    except Exception as e:
        return f"Error occurred: {str(e)}"
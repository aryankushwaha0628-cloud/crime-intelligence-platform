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
        crime_count = hotspot["crime_count"] if hotspot else "N/A"
        risk_level = hotspot["risk"] if hotspot else "Unknown"

        fallback = f"📈 Crime Trend Explanation (System Fallback)\n"
        fallback += "=" * 45 + "\n"
        fallback += f"Area of Study: {area}\n\n"

        fallback += "1. Current Situation\n"
        fallback += f"   The area {area} has {crime_count} registered crimes with a risk level of {risk_level}.\n\n"

        fallback += "2. Why crime may be increasing\n"
        fallback += "   - Increased concentration of valuable assets or transport routes.\n"
        fallback += "   - Gaps in police patrol cycles or high local delinquency rate.\n\n"

        fallback += "3. Risk Level\n"
        fallback += f"   - Evaluated Area Risk: {risk_level}\n\n"

        fallback += "4. Likely Causes\n"
        fallback += "   - Low lighting in neighborhood back-alleys.\n"
        fallback += "   - Ease of escape routes due to traffic proximity.\n\n"

        fallback += "5. Recommended Actions\n"
        fallback += f"   - Set up scheduled police checkposts near {area}.\n"
        fallback += "   - Install smart security cameras linked to the local precinct.\n\n"

        fallback += "6. Future Outlook\n"
        fallback += "   Expected to reduce once deployment recommendations are executed and active cases are solved.\n"

        return fallback

    except Exception as e:
        return f"Error occurred: {str(e)}"
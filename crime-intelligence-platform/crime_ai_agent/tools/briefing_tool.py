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

        try:
            response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=5
            )

            if response.status_code == 200:
                return response.json()["response"]
        except Exception:
            pass

        # Fallback structured briefing
        fallback = "🚔 Crime Intelligence Briefing (System Fallback)\n"
        fallback += "=" * 45 + "\n\n"
        fallback += "1. Overall Situation\n"
        fallback += f"   - Total Registered Crimes: {analytics.get('total_crimes', 0)}\n"
        fallback += f"   - Active Investigations: {analytics.get('active_cases', 0)}\n"
        fallback += f"   - Solved Cases: {analytics.get('solved_cases', 0)}\n\n"

        fallback += "2. Crime Statistics & Severity\n"
        fallback += f"   - High Severity Crimes: {analytics.get('high_severity', 0)}\n"
        fallback += f"   - Critical Severity Crimes: {analytics.get('critical_severity', 0)}\n\n"

        fallback += "3. Top Hotspots\n"
        for i, hotspot in enumerate(hotspots[:3], 1):
            fallback += f"   {i}. Area: {hotspot['area']} ({hotspot['risk']} Risk, {hotspot['crime_count']} crimes)\n"

        fallback += "\n4. High Risk Assessment\n"
        fallback += "   Critical areas show elevated criminal activity. High vigilance is required.\n\n"

        fallback += "5. Deployment Strategy\n"
        fallback += "   Prioritize personnel deployment, regular beats, and CCTV check drives in 'High' and 'Very High' risk areas.\n\n"

        fallback += "6. Officer Recommendations\n"
        fallback += "   - Monitor suspicious activities at hotspots.\n"
        fallback += "   - Coordinate with assigned investigation officers.\n"

        return fallback

    except Exception as e:
        return f"Error occurred: {str(e)}"
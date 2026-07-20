from langchain_core.tools import tool
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
DJANGO_ANALYTICS_API = "http://127.0.0.1:8000/api/analytics/"


@tool
def generate_crime_report():
    """
    Generate a professional AI crime intelligence report.

    Use this tool whenever the user asks:

    - Generate crime report
    - Daily report
    - Intelligence report
    - Police report
    - Crime summary
    """

    try:

        # Fetch analytics from Django
        response = requests.get(DJANGO_ANALYTICS_API)

        if response.status_code != 200:
            return f"Analytics API Error:\n{response.text}"

        analytics = response.json()

        prompt = f"""
You are an expert Police Crime Intelligence Officer.

Using the following crime analytics:

{json.dumps(analytics, indent=4)}

Generate a professional report.

The report must contain:

1. Crime Overview
2. Active vs Solved Cases
3. Top Crime Types
4. Crime Hotspots
5. Risk Assessment
6. Police Recommendations

Keep the report professional.
"""

        payload = {
            "model": "qwen2.5:7b",
            "prompt": prompt,
            "stream": False
        }

        try:
            llm_response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=5
            )

            if llm_response.status_code == 200:
                return llm_response.json()["response"]
        except Exception:
            pass

        # Fallback structured report
        fallback = "=============================================\n"
        fallback += "POLICE CRIME INTELLIGENCE REPORT (FALLBACK)\n"
        fallback += "=============================================\n\n"

        fallback += "1. Crime Overview\n"
        fallback += f"   Total Registered Crimes: {analytics.get('total_crimes', 0)}\n\n"

        fallback += "2. Active vs Solved Cases\n"
        fallback += f"   Active Cases: {analytics.get('active_cases', 0)}\n"
        fallback += f"   Solved Cases: {analytics.get('solved_cases', 0)}\n\n"

        fallback += "3. Top Crime Types\n"
        for ct, count in analytics.get('top_crime_types', []):
            fallback += f"   - {ct}: {count} cases\n"

        fallback += "\n4. Crime Hotspots\n"
        for area, count in analytics.get('top_areas', []):
            fallback += f"   - {area}: {count} cases\n"

        fallback += """
5. Risk Assessment
   Areas with high density of reported crime are evaluated as High Risk. Routine patrols should be scheduled.

6. Police Recommendations
   - Increase night patrols in hotspot neighborhoods.
   - Expand surveillance systems and public lighting.
============================================="""

        return fallback

    except Exception as e:
        return f"Error:\n{str(e)}"
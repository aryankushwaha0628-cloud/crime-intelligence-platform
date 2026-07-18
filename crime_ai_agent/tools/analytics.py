from langchain_core.tools import tool
import requests

@tool
def analytics():
    """
    Get crime analytics and summary information.

    Use this tool whenever the officer asks about:
    - total crimes
    - crime statistics
    - crime summary
    - top crime types
    - top crime areas
    - active cases
    - solved cases
    - high severity crimes
    """

    url = "http://127.0.0.1:8000/api/analytics/"

    try:
        response = requests.get(url)

        if response.status_code != 200:
            return "Unable to fetch crime analytics."

        data = response.json()

        report = f"""
Crime Analytics Summary

📊 Total Crimes: {data['total_crimes']}

🚔 Active Cases: {data['active_cases']}

✅ Solved Cases: {data['solved_cases']}

⚠ High Severity Crimes: {data['high_severity']}

🚨 Critical Severity Crimes: {data['critical_severity']}

🏆 Top Crime Types:
"""

        for crime_type, count in data["top_crime_types"]:
            report += f"\n- {crime_type}: {count}"

        report += "\n\n📍 Top Crime Areas:\n"

        for area, count in data["top_areas"]:
            report += f"\n- {area}: {count}"

        return report

    except Exception as e:
        return f"Error: {e}"
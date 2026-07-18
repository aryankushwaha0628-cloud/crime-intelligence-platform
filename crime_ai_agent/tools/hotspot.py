from langchain_core.tools import tool
import requests


@tool
def hotspot():
    """
    Fetch crime hotspot information from the Django backend.

    Use this tool whenever the officer asks about:
    - crime hotspots
    - dangerous areas
    - high-risk locations
    - police deployment
    - patrol recommendations
    - crime density
    - crime-prone districts
    """

    url = "http://127.0.0.1:8000/api/hotspots/"

    try:
        response = requests.get(url)

        if response.status_code != 200:
            return "Unable to fetch hotspot information."

        hotspots = response.json()

        if not hotspots:
            return "No hotspot data found."

        report = "🔥 CRIME HOTSPOT INTELLIGENCE REPORT\n"
        report += "=" * 45 + "\n\n"

        # Display hotspot details
        for index, hotspot in enumerate(hotspots, start=1):

            report += (
                f"{index}. Area          : {hotspot['area']}\n"
                f"   Crime Count   : {hotspot['crime_count']}\n"
                f"   Risk Level    : {hotspot['risk']}\n\n"
            )

        report += "=" * 45 + "\n"
        report += "🚔 AI DEPLOYMENT RECOMMENDATIONS\n"
        report += "=" * 45 + "\n\n"

        for hotspot in hotspots:

            risk = hotspot["risk"]

            if risk == "Very High":
                report += (
                    f"🔴 {hotspot['area']}\n"
                    "- Deploy additional police personnel.\n"
                    "- Increase night patrols.\n"
                    "- Activate CCTV surveillance.\n"
                    "- Conduct vehicle checking drives.\n\n"
                )

            elif risk == "High":
                report += (
                    f"🟠 {hotspot['area']}\n"
                    "- Increase police visibility.\n"
                    "- Schedule regular patrols.\n"
                    "- Monitor suspicious activities.\n\n"
                )

            elif risk == "Medium":
                report += (
                    f"🟡 {hotspot['area']}\n"
                    "- Continue routine patrol.\n"
                    "- Monitor crime trends weekly.\n\n"
                )

            else:
                report += (
                    f"🟢 {hotspot['area']}\n"
                    "- Maintain normal surveillance.\n\n"
                )

        top_area = hotspots[0]

        report += "=" * 45 + "\n"
        report += "📌 SUMMARY\n"
        report += "=" * 45 + "\n\n"

        report += (
            f"The area requiring immediate attention is "
            f"{top_area['area']} with "
            f"{top_area['crime_count']} reported crimes.\n\n"
        )

        report += (
            "Recommendation:\n"
            "Prioritize deployment of police personnel, "
            "increase surveillance, and conduct preventive "
            "patrolling in this area."
        )

        return report

    except Exception as e:
        return f"Error while fetching hotspot data: {str(e)}"
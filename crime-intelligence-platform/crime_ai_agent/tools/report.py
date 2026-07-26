from langchain_core.tools import tool
import requests


@tool
def report():
    """
    Generate a crime intelligence report from the Django backend.

    Use this tool whenever the officer asks for:
    - daily report
    - weekly report
    - monthly report
    - crime summary
    - intelligence report
    """

    url = "http://127.0.0.1:8000/api/crimes/"

    try:
        response = requests.get(url)

        if response.status_code != 200:
            return "Unable to generate report."

        crimes = response.json()

        total = len(crimes)

        active = len(
            [c for c in crimes if c["status"] == "Active"]
        )

        solved = len(
            [c for c in crimes if c["status"] == "Solved"]
        )

        investigation = len(
            [c for c in crimes if c["status"] == "Under Investigation"]
        )

        high = len(
            [c for c in crimes if c["severity"] == "High"]
        )

        critical = len(
            [c for c in crimes if c["severity"] == "Critical"]
        )

        report = f"""
==============================
Crime Intelligence Report
==============================

Total Crimes : {total}

Active Cases : {active}

Solved Cases : {solved}

Under Investigation : {investigation}

High Severity : {high}

Critical Severity : {critical}

==============================
End of Report
==============================
"""

        return report

    except Exception as e:
        return f"Error: {e}"
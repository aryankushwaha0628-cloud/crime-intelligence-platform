from langchain_core.tools import tool
import requests


@tool
def predict_crime(
    area: str,
    severity: str,
    day: str,
    month: str,
    hour: int
):
    """
    Predict the most likely crime.

    Use this tool whenever the user asks about:
    - Predict crimes
    - Future crimes
    - Crime forecast
    - Crime prediction
    """
    print("Prediction Tool Called")

    url = "http://127.0.0.1:8000/api/predict/"

    payload = {
        "area": area,
        "severity": severity,
        "day": day,
        "month": month,
        "hour": hour
    }

    try:
        response = requests.post(url, json=payload)
        print("=" * 50)
        print("Status Code:", response.status_code)
        print("Response Body:")
        print(response.text)
        print("=" * 50)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print("FULL ERROR:", repr(e))
        return f"FULL ERROR: {repr(e)}"
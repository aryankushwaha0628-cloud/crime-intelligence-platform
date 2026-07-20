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
        response = requests.post(url, json=payload, timeout=5)
        response.raise_for_status()
        data = response.json()

        badge_color = "success" if data["confidence"] >= 75 else "warning text-dark" if data["confidence"] >= 50 else "danger"

        html = f"""
<div class="card border-primary my-2 shadow-sm">
  <div class="card-header bg-primary text-white py-2">🔮 AI Crime Prediction Result</div>
  <div class="card-body">
    <h5 class="card-title mb-3">Predicted Crime Type: <strong class="text-primary">{data['predicted_crime']}</strong></h5>
    <p class="card-text mb-3">
      <strong>Model Confidence:</strong> <span class="badge bg-{badge_color}">{data['confidence']}%</span>
    </p>
    <div class="alert alert-info py-2 mb-0 small">
      <strong>Recommendation:</strong> {data['recommendation']}
    </div>
  </div>
</div>
"""
        return html
    except Exception as e:
        return f"Error executing prediction (connection failed: {str(e)})"
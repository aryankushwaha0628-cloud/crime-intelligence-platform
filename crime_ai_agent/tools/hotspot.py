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

        report = """
<div class="card border-danger my-2 shadow-sm">
  <div class="card-header bg-danger text-white py-2 font-weight-bold">🔥 Crime Hotspot Intelligence Report</div>
  <div class="card-body">
    <div class="table-responsive">
      <table class="table table-sm table-striped align-middle bg-white shadow-sm small">
        <thead class="table-dark">
          <tr>
            <th>#</th>
            <th>Area</th>
            <th>Crimes</th>
            <th>Risk Level</th>
          </tr>
        </thead>
        <tbody>
"""
        for index, hotspot in enumerate(hotspots, start=1):
            risk_badge = "bg-danger" if hotspot['risk'] == "Very High" else "bg-warning text-dark" if hotspot['risk'] == "High" else "bg-info text-dark" if hotspot['risk'] == "Medium" else "bg-success"
            report += f"""
          <tr>
            <td>{index}</td>
            <td>{hotspot['area']}</td>
            <td>{hotspot['crime_count']}</td>
            <td><span class="badge {risk_badge}">{hotspot['risk']}</span></td>
          </tr>
"""
        report += """
        </tbody>
      </table>
    </div>

    <h6 class="mt-3 border-bottom pb-1">🚔 AI Deployment Recommendations</h6>
    <div class="list-group list-group-flush mb-3">
"""
        for hotspot in hotspots:
            risk = hotspot["risk"]
            if risk == "Very High":
                recs = "Deploy additional police personnel, increase night patrols, activate CCTV surveillance, conduct vehicle checking drives."
                badge_class = "bg-danger"
            elif risk == "High":
                recs = "Increase police visibility, schedule regular patrols, monitor suspicious activities."
                badge_class = "bg-warning text-dark"
            elif risk == "Medium":
                recs = "Continue routine patrol, monitor crime trends weekly."
                badge_class = "bg-info text-dark"
            else:
                recs = "Maintain normal surveillance."
                badge_class = "bg-success"

            report += f"""
      <div class="list-group-item py-2 px-0 bg-transparent small">
        <div class="d-flex w-100 justify-content-between">
          <strong class="mb-1">{hotspot['area']}</strong>
          <span class="badge {badge_class}">{risk}</span>
        </div>
        <p class="mb-0 text-muted">{recs}</p>
      </div>
"""
        top_area = hotspots[0]
        report += f"""
    </div>
    <div class="alert alert-warning mt-2 mb-0 small">
      <strong>📌 SUMMARY:</strong> The area requiring immediate attention is <strong>{top_area['area']}</strong> with {top_area['crime_count']} reported crimes. Prioritize deployment of police personnel, increase surveillance, and conduct preventive patrolling in this area.
    </div>
  </div>
</div>
"""
        return report

    except Exception as e:
        return f"Error while fetching hotspot data: {str(e)}"
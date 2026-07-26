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
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return "Unable to fetch crime analytics."

        data = response.json()

        report = f"""
<div class="card border-info my-2 shadow-sm">
  <div class="card-header bg-info text-dark py-2 font-weight-bold">📊 Crime Analytics Dashboard Summary</div>
  <div class="card-body">
    <div class="row text-center mb-3">
      <div class="col-4">
        <div class="p-2 border rounded bg-light">
          <small class="text-muted d-block">Total Crimes</small>
          <span class="fs-4 fw-bold text-dark">{data['total_crimes']}</span>
        </div>
      </div>
      <div class="col-4">
        <div class="p-2 border rounded bg-light">
          <small class="text-muted d-block">Active Cases</small>
          <span class="fs-4 fw-bold text-primary">{data['active_cases']}</span>
        </div>
      </div>
      <div class="col-4">
        <div class="p-2 border rounded bg-light">
          <small class="text-muted d-block">Solved Cases</small>
          <span class="fs-4 fw-bold text-success">{data['solved_cases']}</span>
        </div>
      </div>
    </div>
    
    <div class="row text-center mb-3">
      <div class="col-6">
        <div class="p-2 border rounded bg-light">
          <small class="text-muted d-block">High Severity</small>
          <span class="fs-5 fw-bold text-warning">{data['high_severity']}</span>
        </div>
      </div>
      <div class="col-6">
        <div class="p-2 border rounded bg-light">
          <small class="text-muted d-block">Critical Severity</small>
          <span class="fs-5 fw-bold text-danger">{data['critical_severity']}</span>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col-md-6 mb-2">
        <h6 class="border-bottom pb-1">🏆 Top Crime Types</h6>
        <ul class="list-group list-group-flush small">
"""
        for crime_type, count in data["top_crime_types"]:
            report += f"""
          <li class="list-group-item d-flex justify-content-between align-items-center py-1 px-0 bg-transparent">
            <span>{crime_type}</span>
            <span class="badge bg-secondary rounded-pill">{count}</span>
          </li>
"""
            
        report += """
        </ul>
      </div>
      <div class="col-md-6 mb-2">
        <h6 class="border-bottom pb-1">📍 Top Crime Areas</h6>
        <ul class="list-group list-group-flush small">
"""
        for area, count in data["top_areas"]:
            report += f"""
          <li class="list-group-item d-flex justify-content-between align-items-center py-1 px-0 bg-transparent">
            <span>{area}</span>
            <span class="badge bg-secondary rounded-pill">{count}</span>
          </li>
"""

        report += """
        </ul>
      </div>
    </div>
  </div>
</div>
"""
        return report

    except Exception as e:
        return f"Error: {e}"
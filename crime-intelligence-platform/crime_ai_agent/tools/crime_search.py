from langchain_core.tools import tool
import requests


@tool
def search_crimes(
    area: str = "",
    crime_type: str = "",
    status: str = "",
    severity: str = "",
    date: str=""
):
    """
    Search crime records.

    Use this tool whenever the officer asks about
    crime records, theft, robbery, areas,
    districts, status or severity.
    """

    url = "http://127.0.0.1:8000/api/crimes/"

    params = {}

    if area:
        params["area"] = area

    if crime_type:
        params["crime_type"] = crime_type

    if status:
        params["status"] = status

    if severity:
        params["severity"] = severity

    if date:
        params["date"] = date

    try:
        response = requests.get(url, params=params, timeout=5)
        if response.status_code != 200:
            return "Unable to fetch crime records."
        crimes = response.json()
    except Exception as e:
        return f"Unable to fetch crime records (connection failed: {str(e)})"

    if not crimes:
        return "No matching crime records found."
    result = """
<div class="table-responsive my-2">
  <table class="table table-sm table-striped table-bordered table-hover align-middle bg-white shadow-sm small">
    <thead class="table-dark">
      <tr>
        <th>ID</th>
        <th>Title</th>
        <th>Type</th>
        <th>Area</th>
        <th>Status</th>
        <th>Severity</th>
        <th>Date</th>
      </tr>
    </thead>
    <tbody>
"""
    for crime in crimes:
        status_lower = crime['status'].lower()
        status_class = "bg-danger" if "active" in status_lower else "bg-success" if "solved" in status_lower or "closed" in status_lower or "complete" in status_lower else "bg-warning text-dark"

        severity_lower = crime['severity'].lower()
        severity_class = "bg-danger" if "critical" in severity_lower else "bg-warning text-dark" if "high" in severity_lower else "bg-info text-dark" if "medium" in severity_lower else "bg-secondary"

        result += f"""
      <tr>
        <td><code>{crime['crime_id']}</code></td>
        <td><strong>{crime['title']}</strong></td>
        <td>{crime['crime_type']}</td>
        <td>{crime['area']}</td>
        <td><span class="badge {status_class}">{crime['status']}</span></td>
        <td><span class="badge {severity_class}">{crime['severity']}</span></td>
        <td class="text-nowrap">{crime['date']}</td>
      </tr>
"""
    result += """
    </tbody>
  </table>
</div>
"""
    return result
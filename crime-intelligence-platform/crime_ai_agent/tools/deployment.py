from langchain_core.tools import tool
import requests


@tool
def deployment():
    """
    Recommend police deployment based on crime hotspots and predictions.
    """
    url = "http://127.0.0.1:8000/api/deployment/"

    try:
        response = requests.get(url, timeout=5)
        if response.status_code != 200:
            return "Unable to recommend deployment."
        data = response.json()

        html = """
<div class="card border-primary my-2 shadow-sm">
  <div class="card-header bg-primary text-white py-2 font-weight-bold">🚔 Police Patrol & Deployment Strategy</div>
  <div class="card-body">
    <div class="list-group list-group-flush">
"""
        for item in data:
            html += f"""
      <div class="list-group-item py-2 px-0 bg-transparent small">
        <div class="d-flex w-100 justify-content-between">
          <strong>{item['area']}</strong>
          <span class="badge bg-secondary">{item['crime_count']} Crimes</span>
        </div>
        <p class="mb-0 text-muted">{item['recommendation']}</p>
      </div>
"""
        html += """
    </div>
  </div>
</div>
"""
        return html
    except Exception as e:
        return f"Unable to recommend deployment (connection failed: {str(e)})"
from langchain_core.tools import tool
import requests


@tool
def criminal_network():
    """
    Find relationships between suspects and criminal networks.
    """
    url = "http://127.0.0.1:8000/api/suspects/"

    try:
        response = requests.get(url, timeout=5)
        if response.status_code != 200:
            return "Unable to fetch criminal network."
        suspects = response.json()

        html = """
<div class="card border-secondary my-2 shadow-sm">
  <div class="card-header bg-secondary text-white py-2 font-weight-bold">👥 Suspects & Criminal Networks</div>
  <div class="card-body">
    <div class="table-responsive">
      <table class="table table-sm table-striped align-middle bg-white small mb-0">
        <thead class="table-dark">
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Age</th>
            <th>Address</th>
            <th>Phone</th>
          </tr>
        </thead>
        <tbody>
"""
        for s in suspects:
            html += f"""
          <tr>
            <td><code>{s['suspect_id']}</code></td>
            <td><strong>{s['name']}</strong></td>
            <td>{s['age']}</td>
            <td>{s['address']}</td>
            <td>{s['phone']}</td>
          </tr>
"""
        html += """
        </tbody>
      </table>
    </div>
  </div>
</div>
"""
        return html
    except Exception as e:
        return f"Unable to fetch criminal network (connection failed: {str(e)})"
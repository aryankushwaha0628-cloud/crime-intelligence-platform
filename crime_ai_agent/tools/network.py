from langchain_core.tools import tool
import requests


@tool
def criminal_network():
    """
    Find relationships between suspects and criminal networks.
    """
    url = "http://127.0.0.1:8000/api/suspects/"

    response = requests.get(url)

    return response.json()
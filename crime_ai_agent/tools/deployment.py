from langchain_core.tools import tool
import requests


@tool
def deployment():
    """
    Recommend police deployment based on crime hotspots and predictions.
    """
    url = "http://127.0.0.1:8000/api/deployment/"

    response = requests.get(url)

    return response.json()
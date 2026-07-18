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

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return "Unable to fetch crime records."

    crimes = response.json()

    if not crimes:
        return "No matching crime records found."
    if date:
        params["date"] = date

    if not crimes:
        return "No crime records found."
    result = []
    for crime in crimes:
        result.append(
        f"""
Crime ID : {crime['crime_id']}
Title : {crime['title']}
Type : {crime['crime_type']}
Area : {crime['area']}
Status : {crime['status']}
Severity : {crime['severity']}
Date : {crime['date']}
"""
    )

    return "\n".join(result)
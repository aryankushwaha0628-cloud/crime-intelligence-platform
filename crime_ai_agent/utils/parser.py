import re


AREAS = [
    "Ballari",
    "Belagavi",
    "Bengaluru",
    "Davanagere",
    "Hubballi",
    "Mangaluru",
    "Mysuru",
    "Udupi"
]

SEVERITIES = [
    "Low",
    "Medium",
    "High",
    "Critical"
]

DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]


def parse_query(query: str):

    query_lower = query.lower()

    data = {
        "area": None,
        "severity": None,
        "day": None,
        "month": None,
        "hour": None
    }

    # Area
    for area in AREAS:
        if area.lower() in query_lower:
            data["area"] = area
            break

    # Severity
    for severity in SEVERITIES:
        if severity.lower() in query_lower:
            data["severity"] = severity
            break

    # Day
    for day in DAYS:
        if day.lower() in query_lower:
            data["day"] = day
            break

    # Month
    for month in MONTHS:
        if month.lower() in query_lower:
            data["month"] = month
            break

    # Hour
    match = re.search(r"\b(\d{1,2})\b", query)

    if match:
        data["hour"] = int(match.group(1))

    return data
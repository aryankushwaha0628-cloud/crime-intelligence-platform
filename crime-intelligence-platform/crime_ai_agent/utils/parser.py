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


CRIME_TYPES = [
    "theft",
    "robbery",
    "fraud",
    "assault",
    "murder",
    "burglary",
    "cybercrime"
]

STATUSES = [
    "active",
    "solved",
    "pending",
    "under investigation"
]


def parse_search_query(query: str):

    query_lower = query.lower()

    # Area
    area = None
    for a in AREAS:
        if a.lower() in query_lower:
            area = a
            break

    # Fallback: capture patterns like "in kanpur" or "of kanpur"
    if not area:
        m = re.search(r"\b(?:in|of)\s+([a-z ]+?)(?:\b(?:cases|records|crimes|show|search|predict|hotspots|for|on|at)\b|$)", query_lower)
        if m:
            candidate = m.group(1).strip()
            # cleanup trailing stopwords
            candidate = re.sub(r"\b(cases|records|crimes|show|search|predict|hotspots|for|on|at)\b", "", candidate).strip()
            if candidate:
                # Title-case for consistency with stored area names
                area = candidate.title()

    # Crime Type
    crime_type = None
    for ct in CRIME_TYPES:
        if ct in query_lower:
            crime_type = ct.title()
            break

    # Status
    status = None
    for st in STATUSES:
        if st in query_lower:
            status = st.title()
            break

    # Severity
    severity = None
    for sev in SEVERITIES:
        if sev.lower() in query_lower:
            severity = sev
            break

    return {
        "area": area or "",
        "crime_type": crime_type or "",
        "status": status or "",
        "severity": severity or ""
    }

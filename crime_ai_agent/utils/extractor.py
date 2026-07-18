def extract_location(query):

    locations = [
        "mysuru",
        "bangalore",
        "mangalore",
        "hubli",
        "belagavi",
        "shivamogga"
    ]

    query = query.lower()

    for location in locations:

        if location in query:
            return location.title()

    return None
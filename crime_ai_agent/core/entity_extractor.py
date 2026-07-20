import re

CITIES = [
    "delhi",
    "kanpur",
    "lucknow",
    "agra",
    "noida",
    "ghaziabad"
]

CRIME_TYPES = [
    "theft",
    "robbery",
    "murder",
    "assault",
    "fraud",
    "cyber"
]


class EntityExtractor:

    def extract(self, query):

        query = query.lower()

        entities = {}

        for city in CITIES:
            if city in query:
                entities["city"] = city.title()

        for crime in CRIME_TYPES:
            if crime in query:
                entities["crime_type"] = crime.title()

        return entities
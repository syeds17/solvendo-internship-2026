
import re
import unicodedata


CITY_ALIASES = {
    "par": "paris",
    "hyd": "hyderabad",
    "fuk": "fukuoka",
    "gla": "glasgow",
    "hou": "houston",
    "sin": "singapore",
}


def normalize_city(value):
    if not value:
        return ""

    value = unicodedata.normalize("NFKC", str(value))
    value = value.casefold().strip()

    value = re.sub(r"[^a-z0-9\s]", " ", value)
    value = re.sub(r"\s+", " ", value).strip()

    return CITY_ALIASES.get(value, value)


if __name__ == "__main__":
    tests = [
        "PAR", "Paris",
        "HYD", "Hyderabad",
        "FUK", "Fukuoka",
        "GLA", "Glasgow",
        "HOU", "Houston",
        "SIN", "Singapore",
    ]

    for city in tests:
        print(f"{city:15} -> {normalize_city(city)}")

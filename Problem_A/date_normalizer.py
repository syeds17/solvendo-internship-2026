
import re
from datetime import datetime


def normalize_incorporation_date(value: str) -> dict:
    """
    Returns:
      {
          "precision": "day" | "year" | "invalid" | "missing",
          "candidates": [...]
      }

    Ambiguous slash dates retain both possible interpretations.
    """

    if value is None or not str(value).strip():
        return {
            "precision": "missing",
            "candidates": []
        }

    value = str(value).strip()

    # Case 1: Year only, e.g. 1991
    if re.fullmatch(r"\d{4}", value):
        return {
            "precision": "year",
            "candidates": [value]
        }

    # Case 2: ISO format, YYYY-MM-DD
    try:
        parsed = datetime.strptime(value, "%Y-%m-%d")
        return {
            "precision": "day",
            "candidates": [parsed.strftime("%Y-%m-%d")]
        }
    except ValueError:
        pass

    # Case 3: Month-name formats, e.g. 19 Jul 1956
    for date_format in ("%d %b %Y", "%d %B %Y"):
        try:
            parsed = datetime.strptime(value, date_format)
            return {
                "precision": "day",
                "candidates": [parsed.strftime("%Y-%m-%d")]
            }
        except ValueError:
            pass

    # Case 4: Slash-separated dates.
    # The dataset contains both DD/MM/YYYY and MM/DD/YYYY.
    slash_match = re.fullmatch(
        r"(\d{1,2})/(\d{1,2})/(\d{4})",
        value
    )

    if slash_match:
        first, second, year = map(int, slash_match.groups())

        # Both numbers must be valid month/day possibilities.
        if not (1 <= first <= 31 and 1 <= second <= 31):
            return {
                "precision": "invalid",
                "candidates": []
            }

        candidates = set()

        # First number must be the day.
        if first > 12 and second <= 12:
            try:
                parsed = datetime(year, second, first)
                candidates.add(parsed.strftime("%Y-%m-%d"))
            except ValueError:
                pass

        # Second number must be the day.
        elif second > 12 and first <= 12:
            try:
                parsed = datetime(year, first, second)
                candidates.add(parsed.strftime("%Y-%m-%d"))
            except ValueError:
                pass

        # Both numbers could be months: preserve both interpretations.
        elif first <= 12 and second <= 12:
            try:
                parsed = datetime(year, first, second)
                candidates.add(parsed.strftime("%Y-%m-%d"))
            except ValueError:
                pass

            try:
                parsed = datetime(year, second, first)
                candidates.add(parsed.strftime("%Y-%m-%d"))
            except ValueError:
                pass

        return {
            "precision": "day" if candidates else "invalid",
            "candidates": sorted(candidates)
        }

    return {
        "precision": "invalid",
        "candidates": []
    }


if __name__ == "__main__":
    test_dates = [
        "19 Jul 1956",
        "1956-07-19",
        "08/04/1991",
        "02/24/1972",
        "19/09/1954",
        "08/08/1960",
        "1991",
        "",
        "31/02/1991",
    ]

    for date in test_dates:
        result = normalize_incorporation_date(date)
        print(f"{date!r:20} -> {result}")

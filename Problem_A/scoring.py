
import re

from rapidfuzz import fuzz

from normalizer import normalize_company_name
from city_normalizer import normalize_city
from date_normalizer import normalize_incorporation_date


WEIGHTS = {
    "name": 5.0,
    "registry": 6.0,
    "address": 2.0,
    "date": 2.0,
    "jurisdiction": 0.5,
    "city": 0.5,
}


def normalize_registry(value):
    if not value:
        return ""

    value = str(value).casefold().strip()
    value = re.sub(r"[^a-z0-9]", "", value)

    if len(value) > 1 and value[0] in ("a", "b"):
        if value[1:].isdigit():
            value = value[1:]

    return value


def normalize_address(value):
    if not value:
        return ""

    value = str(value).casefold().strip()
    value = re.sub(r"[^a-z0-9\s]", " ", value)
    value = re.sub(r"\s+", " ", value)

    return value.strip()


def name_similarity(value_a, value_b):
    a = normalize_company_name(value_a or "")
    b = normalize_company_name(value_b or "")

    if not a or not b:
        return None

    if a == b:
        return 100.0

    return float(fuzz.WRatio(a, b))


def text_similarity(value_a, value_b):
    if not value_a or not value_b:
        return None

    a = normalize_address(value_a)
    b = normalize_address(value_b)

    if not a or not b:
        return None

    if a == b:
        return 100.0

    return float(fuzz.WRatio(a, b))


def registry_similarity(value_a, value_b):
    a = normalize_registry(value_a)
    b = normalize_registry(value_b)

    if not a or not b:
        return None

    return 1.0 if a == b else 0.0


def exact_agreement(value_a, value_b):
    if not value_a or not value_b:
        return None

    a = str(value_a).strip().casefold()
    b = str(value_b).strip().casefold()

    if not a or not b:
        return None

    return 1.0 if a == b else 0.0


def city_agreement(value_a, value_b):
    a = normalize_city(value_a or "")
    b = normalize_city(value_b or "")

    if not a or not b:
        return None

    return 1.0 if a == b else 0.0


def date_agreement(value_a, value_b):
    a = normalize_incorporation_date(value_a)
    b = normalize_incorporation_date(value_b)

    if a["precision"] in ("missing", "invalid"):
        return None

    if b["precision"] in ("missing", "invalid"):
        return None

    candidates_a = set(a["candidates"])
    candidates_b = set(b["candidates"])

    if not candidates_a or not candidates_b:
        return None

    years_a = {item[:4] for item in candidates_a}
    years_b = {item[:4] for item in candidates_b}

    if a["precision"] == "day" and b["precision"] == "day":
        return (
            1.0
            if candidates_a.intersection(candidates_b)
            else 0.0
        )

    return 1.0 if years_a.intersection(years_b) else 0.0


def score_candidate(record_a, record_b):
    features = {
        "name": name_similarity(
            record_a.get("name", ""),
            record_b.get("name", ""),
        ),
        "registry": registry_similarity(
            record_a.get("registry_ref", ""),
            record_b.get("registry_ref", ""),
        ),
        "address": text_similarity(
            record_a.get("address_line", ""),
            record_b.get("address_line", ""),
        ),
        "date": date_agreement(
            record_a.get("incorporated", ""),
            record_b.get("incorporated", ""),
        ),
        "jurisdiction": exact_agreement(
            record_a.get("jurisdiction", ""),
            record_b.get("jurisdiction", ""),
        ),
        "city": city_agreement(
            record_a.get("city", ""),
            record_b.get("city", ""),
        ),
    }

    weighted_total = 0.0
    available_weight = 0.0
    evidence_count = 0

    for feature, value in features.items():
        if value is None:
            continue

        normalized_value = (
            value / 100.0
            if feature in ("name", "address")
            else value
        )

        weight = WEIGHTS[feature]

        weighted_total += normalized_value * weight
        available_weight += weight
        evidence_count += 1

    score = (
        (weighted_total / available_weight) * 100.0
        if available_weight
        else 0.0
    )

    has_identity_evidence = (
        features["name"] is not None
        or features["registry"] is not None
    )

    return {
        "score": round(score, 2),
        "features": features,
        "evidence_count": evidence_count,
        "eligible": has_identity_evidence,
    }

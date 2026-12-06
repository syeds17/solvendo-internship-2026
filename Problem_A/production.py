
import argparse
import csv
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

from rapidfuzz import fuzz

from matcher import STOPWORDS
from normalizer import normalize_company_name
from city_normalizer import normalize_city
from date_normalizer import normalize_incorporation_date


RARE_TOKEN_LIMIT = 250
MATCH_THRESHOLD = 90.0

WEIGHTS = {
    "name": 5.0,
    "registry": 6.0,
    "address": 2.0,
    "date": 2.0,
    "jurisdiction": 0.5,
    "city": 0.5,
}


def clean(value):
    return (value or "").strip().casefold()

def blocking_tokens_from_normalized(name):
    return {
        token
        for token in name.split()
        if len(token) >= 3 and token not in STOPWORDS
    }

def registry_key(value):
    value = clean(value).replace(" ", "")

    if len(value) > 1 and value[0] in ("a", "b"):
        if value[1:].isdigit():
            value = value[1:]

    return value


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


def prepare_record(row):
    """Normalize fields once per record."""

    name = normalize_company_name(row.get("name", "") or "")
    address = normalize_address(row.get("address_line", "") or "")

    date_info = normalize_incorporation_date(
        row.get("incorporated", "")
    )

    date_candidates = set(date_info["candidates"])

    return {
        "name": name,
        "registry": normalize_registry(
            row.get("registry_ref", "")
        ),
        "address": address,
        "date_precision": date_info["precision"],
        "date_candidates": date_candidates,
        "date_years": {item[:4] for item in date_candidates},
        "jurisdiction": clean(row.get("jurisdiction", "")),
        "city": normalize_city(row.get("city", "") or ""),
        "blocking_date": date_info,
    }


def add_to_index(index, key, record_index):
    if key:
        index[key].add(record_index)


def date_similarity(a, b):
    if a["date_precision"] in ("missing", "invalid"):
        return None

    if b["date_precision"] in ("missing", "invalid"):
        return None

    dates_a = a["date_candidates"]
    dates_b = b["date_candidates"]

    if not dates_a or not dates_b:
        return None

    if (
        a["date_precision"] == "day"
        and b["date_precision"] == "day"
    ):
        return (
            1.0
            if dates_a.intersection(dates_b)
            else 0.0
        )

    return (
        1.0
        if a["date_years"].intersection(b["date_years"])
        else 0.0
    )



def score_prepared(a, b):
    """Optimized scoring with the same weights and feature logic."""

    weighted_total = 0.0
    available_weight = 0.0

    # 1. Company name — weight 5.0
    a_name = a["name"]
    b_name = b["name"]

    if not a_name or not b_name:
        name_score = None
    elif a_name == b_name:
        name_score = 100.0
    else:
        name_score = float(fuzz.WRatio(a_name, b_name))

    if name_score is not None:
        weighted_total += (name_score / 100.0) * 5.0
        available_weight += 5.0

    # 2. Registry — weight 6.0
    a_registry = a["registry"]
    b_registry = b["registry"]

    if not a_registry or not b_registry:
        registry_score = None
    else:
        registry_score = 1.0 if a_registry == b_registry else 0.0

    if registry_score is not None:
        weighted_total += registry_score * 6.0
        available_weight += 6.0

    # 3. Address — weight 2.0
    a_address = a["address"]
    b_address = b["address"]

    if not a_address or not b_address:
        address_score = None
    elif a_address == b_address:
        address_score = 100.0
    else:
        address_score = float(fuzz.WRatio(a_address, b_address))

    if address_score is not None:
        weighted_total += (address_score / 100.0) * 2.0
        available_weight += 2.0

    # 4. Incorporation date — weight 2.0
    a_precision = a["date_precision"]
    b_precision = b["date_precision"]

    date_score = None

    if (
        a_precision not in ("missing", "invalid")
        and b_precision not in ("missing", "invalid")
    ):
        a_dates = a["date_candidates"]
        b_dates = b["date_candidates"]

        if a_dates and b_dates:
            if a_precision == "day" and b_precision == "day":
                date_score = (
                    1.0 if a_dates.intersection(b_dates) else 0.0
                )
            else:
                date_score = (
                    1.0
                    if a["date_years"].intersection(b["date_years"])
                    else 0.0
                )

    if date_score is not None:
        weighted_total += date_score * 2.0
        available_weight += 2.0

    # 5. Jurisdiction — weight 0.5
    a_jurisdiction = a["jurisdiction"]
    b_jurisdiction = b["jurisdiction"]

    if a_jurisdiction and b_jurisdiction:
        jurisdiction_score = (
            1.0 if a_jurisdiction == b_jurisdiction else 0.0
        )
        weighted_total += jurisdiction_score * 0.5
        available_weight += 0.5

    # 6. City — weight 0.5
    a_city = a["city"]
    b_city = b["city"]

    if a_city and b_city:
        city_score = 1.0 if a_city == b_city else 0.0
        weighted_total += city_score * 0.5
        available_weight += 0.5

    # Final score
    if available_weight:
        score = (weighted_total / available_weight) * 100.0
    else:
        score = 0.0

    # Eligibility: name or registry must be available on both records.
    eligible = (
        name_score is not None
        or registry_score is not None
    )

    return score, eligible


def read_records(path):
    records = []

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            records.append(row)

    return records


def build_indexes(b_rows):
    print("Preparing Register B records and building indexes...")

    prepared_b = [
        prepare_record(row)
        for row in b_rows
    ]

    token_frequency = defaultdict(int)
    token_lists = []

    for i, prepared in enumerate(prepared_b, 1):
        tokens = blocking_tokens_from_normalized(
            prepared["name"]
        )
        token_lists.append(tokens)

        for token in tokens:
            token_frequency[token] += 1

        if i % 10000 == 0:
            print(f"Counted tokens: {i:,}/{len(b_rows):,}")

    token_index = defaultdict(set)
    registry_index = defaultdict(set)
    address_index = defaultdict(set)
    date_index = defaultdict(set)

    for i, (row, prepared) in enumerate(
        zip(b_rows, prepared_b)
    ):
        for token in token_lists[i]:
            if token_frequency[token] <= RARE_TOKEN_LIMIT:
                add_to_index(token_index, token, i)

        registry = registry_key(row.get("registry_ref", ""))
        add_to_index(registry_index, registry, i)

        address = normalize_address(row.get("address_line", ""))
        add_to_index(address_index, address, i)

        date_info = prepared["blocking_date"]

        if date_info["precision"] == "day":
            jurisdiction = clean(row.get("jurisdiction", ""))
            city = clean(row.get("city", ""))

            for date in date_info["candidates"]:
                if jurisdiction:
                    add_to_index(
                        date_index,
                        (date, "jurisdiction", jurisdiction),
                        i,
                    )

                if city:
                    add_to_index(
                        date_index,
                        (date, "city", city),
                        i,
                    )

        if (i + 1) % 10000 == 0:
            print(f"Indexed: {i + 1:,}/{len(b_rows):,}")

    print(f"Unique rare-name tokens: {len(token_index):,}")
    print(f"Registry keys: {len(registry_index):,}")
    print(f"Address keys: {len(address_index):,}")
    print(f"Date keys: {len(date_index):,}")

    return (
        prepared_b,
        token_frequency,
        token_index,
        registry_index,
        address_index,
        date_index,
    )


def generate_candidates(
    row,
    prepared,
    token_frequency,
    token_index,
    registry_index,
    address_index,
    date_index,
):
    candidates = set()

    for token in blocking_tokens_from_normalized(
        prepared["name"]
    ):
        if token_frequency.get(token, 0) <= RARE_TOKEN_LIMIT:
            candidates.update(token_index.get(token, ()))

    registry = registry_key(row.get("registry_ref", ""))

    if registry:
        candidates.update(registry_index.get(registry, ()))

    address = normalize_address(row.get("address_line", ""))

    if address:
        candidates.update(address_index.get(address, ()))

    date_info = prepared["blocking_date"]

    if date_info["precision"] == "day":
        jurisdiction = clean(row.get("jurisdiction", ""))
        city = clean(row.get("city", ""))

        for date in date_info["candidates"]:
            if jurisdiction:
                candidates.update(
                    date_index.get(
                        (date, "jurisdiction", jurisdiction),
                        (),
                    )
                )

            if city:
                candidates.update(
                    date_index.get((date, "city", city), ())
                )

    return candidates

def run(input_a, input_b, output_file):
    start_time = time.perf_counter()

    print("=" * 60)
    print("SOLVENDO - COMPANY ENTITY RESOLUTION")
    print("=" * 60)

    print("\nLoading datasets...")

    a_rows = read_records(input_a)
    b_rows = read_records(input_b)

    print(f"Register A: {len(a_rows):,} records")
    print(f"Register B: {len(b_rows):,} records")

    if not a_rows or not b_rows:
        raise ValueError("Input registers must not be empty.")

    (
        prepared_b,
        token_frequency,
        token_index,
        registry_index,
        address_index,
        date_index,
    ) = build_indexes(b_rows)

    print("\nPreparing Register A records...")

    prepared_a = [
        prepare_record(row)
        for row in a_rows
    ]

    print("\nGenerating and scoring matches...")

    total_candidates = 0
    eligible_candidates = 0
    matched_pairs = 0

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)

        for i, row in enumerate(a_rows):
            candidates = generate_candidates(
                row,
                prepared_a[i],
                token_frequency,
                token_index,
                registry_index,
                address_index,
                date_index,
            )

            total_candidates += len(candidates)

            a_features = prepared_a[i]

            for b_index in candidates:
                b_features = prepared_b[b_index]

                score, eligible = score_prepared(
                    a_features,
                    b_features,
                )

                if not eligible:
                    continue

                eligible_candidates += 1

                if score >= MATCH_THRESHOLD:
                    writer.writerow([
                        row["record_id"],
                        b_rows[b_index]["record_id"],
                    ])
                    matched_pairs += 1

            if (i + 1) % 5000 == 0:
                elapsed = time.perf_counter() - start_time

                print(
                    f"Processed {i + 1:,}/{len(a_rows):,} "
                    f"A records | "
                    f"Candidates: {total_candidates:,} | "
                    f"Matches: {matched_pairs:,} | "
                    f"Elapsed: {elapsed:.2f}s"
                )

    elapsed = time.perf_counter() - start_time

    print("\n" + "=" * 60)
    print("PRODUCTION RUN SUMMARY")
    print("=" * 60)
    print(f"Register A records : {len(a_rows):,}")
    print(f"Register B records : {len(b_rows):,}")
    print(f"Candidate pairs    : {total_candidates:,}")
    print(f"Eligible pairs     : {eligible_candidates:,}")
    print(f"Final matches      : {matched_pairs:,}")
    print(f"Threshold          : {MATCH_THRESHOLD}")
    print(f"Execution time     : {elapsed:.2f} seconds")
    print(f"Output file        : {output_path.resolve()}")

    if elapsed < 90:
        print("Runtime target     : UNDER 90 SECONDS")
    else:
        print("Runtime target     : EXCEEDED 90 SECONDS")

    return elapsed


def main():
    parser = argparse.ArgumentParser(
        description="Offline company entity resolution"
    )

    parser.add_argument("register_a")
    parser.add_argument("register_b")
    parser.add_argument("output")

    args = parser.parse_args()

    run(
        args.register_a,
        args.register_b,
        args.output,
    )


if __name__ == "__main__":
    main()

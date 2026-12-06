
import csv
import statistics
from collections import defaultdict, Counter

from normalizer import normalize_company_name


FILE_A = "datasets/problem_a/register_a.csv"
FILE_B = "datasets/problem_a/register_b.csv"
SAMPLE_KEY = "datasets/problem_a/sample_key.csv"

# Legal suffixes and generic connector words are weak blocking tokens.
STOPWORDS = {
    "and", "the", "of",
    "inc", "incorporated",
    "plc", "limited", "ltd",
    "llc", "llp",
    "company", "co",
    "corporation", "corp",
    "private", "pte", "pvt",
    "gmbh", "bv", "sa", "sarl",
    "ag", "kg", "lp",
}


def read_records(path):
    records = {}

    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            records[row["record_id"]] = row

    return records


def get_blocking_tokens(name):
    normalized = normalize_company_name(name or "")

    return {
        token
        for token in normalized.split()
        if len(token) >= 3 and token not in STOPWORDS
    }


def build_inverted_index(records):
    """
    Maps each informative name token to the B record IDs
    containing that token.
    """
    index = defaultdict(set)

    for record_id, row in records.items():
        tokens = get_blocking_tokens(row.get("name", ""))

        for token in tokens:
            index[token].add(record_id)

    return index


def get_candidates(name, index):
    """Return B record IDs sharing at least one informative token."""
    candidates = set()

    for token in get_blocking_tokens(name):
        candidates.update(index.get(token, ()))

    return candidates


def load_gold_pairs():
    gold_by_a = defaultdict(set)

    with open(SAMPLE_KEY, "r", encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            a_id = row["a_record_id"].strip()
            b_id = row["b_record_id"].strip()

            if b_id:
                gold_by_a[a_id].add(b_id)

    return gold_by_a


def percentile(sorted_values, fraction):
    if not sorted_values:
        return 0

    index = round((len(sorted_values) - 1) * fraction)
    return sorted_values[index]


def main():
    print("Loading datasets...")

    records_a = read_records(FILE_A)
    records_b = read_records(FILE_B)

    print(f"Register A records: {len(records_a):,}")
    print(f"Register B records: {len(records_b):,}")

    print("\nBuilding B-side inverted index...")
    index = build_inverted_index(records_b)

    print(f"Unique blocking tokens: {len(index):,}")

    largest_tokens = sorted(
        index.items(),
        key=lambda item: len(item[1]),
        reverse=True
    )[:10]

    print("\nMost common blocking tokens:")
    for token, record_ids in largest_tokens:
        print(f"{token:20} {len(record_ids):,} records")

    print("\nMeasuring candidate counts...")

    candidate_counts = []
    zero_candidate_records = 0
    total_candidates = 0

    for row in records_a.values():
        candidates = get_candidates(row.get("name", ""), index)

        count = len(candidates)
        candidate_counts.append(count)
        total_candidates += count

        if count == 0:
            zero_candidate_records += 1

    sorted_counts = sorted(candidate_counts)

    print("\nCANDIDATE GENERATION SUMMARY")
    print("-" * 45)
    print(f"A records processed : {len(candidate_counts):,}")
    print(f"Total candidate pairs: {total_candidates:,}")
    print(f"Average candidates   : {statistics.mean(candidate_counts):.2f}")
    print(f"Median candidates    : {statistics.median(candidate_counts):.0f}")
    print(f"95th percentile      : {percentile(sorted_counts, 0.95)}")
    print(f"99th percentile      : {percentile(sorted_counts, 0.99)}")
    print(f"Maximum candidates   : {max(candidate_counts, default=0):,}")
    print(f"Zero-candidate A rows: {zero_candidate_records:,}")

    print("\nChecking candidate recall against sample key...")

    gold_by_a = load_gold_pairs()
    covered_pairs = 0
    total_gold_pairs = 0
    uncovered_examples = []

    for a_id, correct_b_ids in gold_by_a.items():
        row = records_a.get(a_id)

        if row is None:
            continue

        candidates = get_candidates(row.get("name", ""), index)
        total_gold_pairs += len(correct_b_ids)

        for b_id in correct_b_ids:
            if b_id in candidates:
                covered_pairs += 1
            elif len(uncovered_examples) < 10:
                uncovered_examples.append((a_id, b_id, row.get("name", "")))

    coverage = (
        covered_pairs / total_gold_pairs
        if total_gold_pairs else 0
    )

    print(f"Gold pairs covered: {covered_pairs:,}/{total_gold_pairs:,}")
    print(f"Candidate recall  : {coverage:.4%}")

    print("\nExamples of missed gold pairs:")
    for a_id, b_id, name in uncovered_examples:
        print(f"{a_id} -> {b_id} | {name}")


if __name__ == "__main__":
    main()

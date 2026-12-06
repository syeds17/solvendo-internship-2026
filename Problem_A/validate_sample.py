
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

KEY_FILE = ROOT / "datasets" / "problem_a" / "sample_key.csv"
MATCHES_FILE = ROOT / "Problem_A" / "matches.csv"


def read_pairs(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return {
            (row[0].strip(), row[1].strip())
            for row in csv.reader(f)
            if len(row) == 2
        }


def main():
    with open(KEY_FILE, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    sample_a_ids = {
        row["a_record_id"].strip()
        for row in rows
        if row["a_record_id"].strip()
    }

    gold_pairs = {
        (row["a_record_id"].strip(), row["b_record_id"].strip())
        for row in rows
        if row["a_record_id"].strip() and row["b_record_id"].strip()
    }

    predictions = read_pairs(MATCHES_FILE)

    sample_predictions = {
        pair for pair in predictions if pair[0] in sample_a_ids
    }

    tp = len(sample_predictions & gold_pairs)
    fp = len(sample_predictions - gold_pairs)
    fn = len(gold_pairs - sample_predictions)

    precision = tp / len(sample_predictions) if sample_predictions else 0
    recall = tp / len(gold_pairs) if gold_pairs else 0
    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    print("\nOPTIMIZED PRODUCTION VALIDATION")
    print("=" * 45)
    print(f"Total production matches : {len(predictions):,}")
    print(f"Sample A records         : {len(sample_a_ids):,}")
    print(f"Sample gold pairs        : {len(gold_pairs):,}")
    print(f"Sample predictions       : {len(sample_predictions):,}")
    print(f"True positives           : {tp:,}")
    print(f"False positives          : {fp:,}")
    print(f"False negatives          : {fn:,}")
    print(f"Precision                : {precision:.2%}")
    print(f"Recall                   : {recall:.2%}")
    print(f"F1                       : {f1:.4f}")


if __name__ == "__main__":
    main()

# Problem A — The Reconciler

## 1. Overview

The Reconciler is an offline Python-based company entity resolution system. It identifies matching company records across two registers using candidate generation, multiple blocking strategies, record normalization and weighted similarity scoring.

The system is designed to process large datasets efficiently while balancing matching precision and recall.

## 2. Requirements

- Python 3.11–3.13 for the bundled offline Linux dependencies.
- 64-bit Linux x86-64 for the bundled Linux wheels.
- RapidFuzz 3.14.7.
- A single CPU core.
- No internet connection required during matching execution.

### Install dependencies on Linux (offline)

The `wheels/` directory contains RapidFuzz 3.14.7 wheels for CPython 3.11, 3.12 and 3.13 on compatible Linux x86-64 systems.

From the `Problem_A` directory, run:

```bash
python3 -m pip install --no-index --find-links wheels rapidfuzz==3.14.7
```

This installs the dependency from the bundled wheelhouse without accessing the internet.

### Install dependencies on Windows (development)

If you are setting up the development environment on Windows with internet access, run:

```cmd
python -m pip install rapidfuzz==3.14.7
```

## 3. Required Files

The following implementation files must remain together inside the `Problem_A` directory:

```text
Problem_A/
├── run.sh
├── production.py
├── matcher.py
├── normalizer.py
├── city_normalizer.py
├── date_normalizer.py
├── scoring.py
├── check_format.py
├── validate_sample.py
├── matches.csv
├── claims.json
├── SETUP.md
└── wheels/
    ├── rapidfuzz-3.14.7-cp311-cp311-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
    ├── rapidfuzz-3.14.7-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
    └── rapidfuzz-3.14.7-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
```

Additional deliverables:

- `matches.csv` — predicted matching pairs.
- `claims.json` — expected precision, recall, F1 and measurement methodology.
- `SETUP.md` — setup and implementation documentation.
- `wheels/` — locally bundled RapidFuzz dependencies for offline Linux installation.

## 4. Input Files

The program accepts three command-line arguments:

1. Register A CSV file.
2. Register B CSV file.
3. Output matches CSV file.

The input registers contain company record information, including:

- Record IDs
- Company names
- Jurisdictions
- Cities
- Addresses
- Incorporation dates
- Registry references

The input CSV files must be supplied in the format expected by the production implementation.

## 5. Matching Approach

The matching process consists of candidate generation, feature-based scoring and threshold-based selection.

### 5.1 Candidate Generation and Blocking

Candidate generation uses multiple blocking strategies to reduce unnecessary comparisons:

1. Rare informative company-name tokens.
2. Normalized registry references.
3. Exact normalized addresses.
4. Incorporation dates combined with jurisdiction or city.

These strategies generate candidate pairs that are subsequently evaluated by the scoring system.

Address blocking uses the same address normalization approach as address similarity scoring. This keeps candidate generation consistent with the address comparison logic.

### 5.2 Feature-Based Scoring

Candidate pairs are evaluated using six features:

- Company name similarity.
- Registry reference agreement.
- Address similarity.
- Incorporation date agreement.
- Jurisdiction agreement.
- City agreement.

The system uses weighted similarity scoring to calculate an overall matching score.

### 5.3 Matching Threshold

The production matching threshold is:

```text
90.0
```

Candidates meeting the threshold are selected as predicted matches, subject to the eligibility rules.

Geographic agreement alone is not sufficient to make a candidate eligible.

The system permits multiple matches for a single record.

## 6. Execution

Run the program using the required three-argument interface.

From the `Problem_A` directory, execute:

```bash
chmod +x run.sh
./run.sh register_a.csv register_b.csv matches.csv
```

Alternatively, provide the input file paths explicitly:

```bash
./run.sh ../datasets/problem_a/register_a.csv ../datasets/problem_a/register_b.csv matches.csv
```

The execution script invokes the production implementation in `production.py`.

RapidFuzz must be installed before execution. The matching process itself does not require internet access.

## 7. Output Format

The output file is `matches.csv`.

It contains exactly two columns and does not include a header:

| Column | Description |
|---|---|
| First column | Register A record ID |
| Second column | Register B record ID |

Each row represents one predicted matching pair.

The output must contain no additional columns or header row.

## 8. Measured Results

### 8.1 Full Dataset Benchmark

The production implementation was evaluated using the supplied development datasets.

| Measurement | Result |
|---|---:|
| Register A records | 50,000 |
| Register B records | 50,000 |
| Candidate pairs | 6,004,470 |
| Eligible pairs | 6,004,263 |
| Predicted matches | 30,254 |
| Matching threshold | 90.0 |

#### Runtime measurements

| Run | Execution time |
|---|---:|
| Earlier optimized production benchmark | 76.91 seconds |
| Address-normalized production benchmark | 76.21 seconds |
| Additional CMD benchmark | 77.94 seconds |
| Additional CMD benchmark | 89.51 seconds |

The updated production implementation completed successfully in under 90 seconds in all four recorded CMD runs.

The latest address-normalized benchmark completed in 76.21 seconds.

Runtime may vary depending on the execution environment and system conditions. These measurements were obtained on the development machine and are not a guarantee of identical performance on every machine.

### 8.2 Labelled Sample Evaluation

The updated matching output was evaluated against the supplied `sample_key.csv`, containing 2,500 sampled Register A records and 1,649 known matching pairs.

| Metric | Result |
|---|---:|
| Sample A records | 2,500 |
| Gold matching pairs | 1,649 |
| True positives | 1,455 |
| False positives | 86 |
| False negatives | 194 |
| Precision | 94.42% |
| Recall | 88.24% |
| F1 score | 0.9122 |

The metrics were calculated by comparing predicted matching pairs with the known labelled pairs.

These results represent performance on the supplied labelled sample only. They do not establish matching accuracy across the complete 50,000-record registers.

### 8.3 Output Consistency

The updated address-normalized production output was compared against the previously validated production output after sorting their matching pairs.

Both outputs contained identical sets of 30,254 matching pairs.

The labelled sample evaluation also retained the same precision, recall and F1 score after the address-normalization update.

This verifies that the address-normalization improvement preserved the predicted matching pairs on the supplied development datasets.

## 9. Validation Utilities

Two supporting scripts are included.

### Sample evaluation

```bash
python validate_sample.py
```

This evaluates the production matching output against the supplied labelled sample and reports:

- True positives
- False positives
- False negatives
- Precision
- Recall
- F1 score

### Output format validation

```bash
python check_format.py matches.csv
```

This checks the output CSV structure and validates that the matching pairs are unique and correctly formatted.

Format validation does not establish whether predicted matches are correct.

## 10. Limitations

- Candidate generation may miss valid matches when identifying information is substantially different or missing.
- The matching threshold represents a trade-off between precision and recall.
- Full-dataset matching accuracy cannot be established without ground-truth labels for the complete registers.
- Runtime depends on the execution environment and system conditions.
- The reported precision, recall and F1 values are based on the supplied labelled sample, not the complete dataset.
- Linux execution has not yet been tested.
- Offline RapidFuzz wheels for CPython 3.11–3.13 on compatible Linux x86-64 systems are bundled. Execution on a clean Linux environment remains to be verified.

## 11. Implementation

The main production entry point is:

```text
production.py
```

Supporting modules:

| Module | Responsibility |
|---|---|
| `matcher.py` | Matching utilities and supporting logic |
| `normalizer.py` | Company-name normalization |
| `city_normalizer.py` | City normalization |
| `date_normalizer.py` | Incorporation-date normalization |
| `scoring.py` | Scoring-related functionality |
| `validate_sample.py` | Labelled sample evaluation |
| `check_format.py` | Output format validation |
| `run.sh` | Production execution entry point |

The implementation performs matching locally without requiring external APIs or online services during execution.

---

**End of Problem A — The Reconciler documentation.**
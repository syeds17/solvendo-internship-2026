# Problem A — The Reconciler

## 1. Project Overview

The Reconciler is a Python-based company entity resolution system developed for the Solvendo Internship 2026 technical assessment.

Its purpose is to identify records representing the same real-world company across two separate company registers, even when their names, addresses, dates or other attributes are written differently.

### Input files

- `register_a.csv`
- `register_b.csv`

### Output file

- `matches.csv`

The output contains two columns:

- `a_record_id`
- `b_record_id`

There must be no header row.

## 2. Assessment Requirements

The implementation was designed around the following requirements from the official assessment:

| Requirement | Specification |
|---|---|
| Input | Two company register CSV files |
| Dataset size | Approximately 50,000 records per file |
| Output | Matching record ID pairs |
| Output format | Two columns, no header |
| Runtime | Under 90 seconds |
| CPU | One CPU core |
| Network | No internet access during execution |
| Portability | Must run on a clean Linux computer |

The program must identify matches in data it has not previously encountered.

## 3. Technical Stack

| Technology | Purpose |
|---|---|
| Python | Main implementation language |
| RapidFuzz 3.14.7 | Fuzzy string similarity |
| CSV processing | Reading and writing register data |
| Shell scripting | Execution through `run.sh` |
| JSON | Assessment-related structured data and configuration where applicable |

The implementation is modular so that normalization, candidate generation, matching and scoring can be maintained separately.

## 4. System Architecture

The solution follows a multi-stage entity resolution pipeline.

```text
register_a.csv       register_b.csv
      │                     │
      └──────────┬──────────┘
                 │
                 ▼
          Data Loading
                 │
                 ▼
          Data Normalization
                 │
                 ▼
        Candidate Generation
             / Blocking
                 │
                 ▼
          Candidate Pairs
                 │
                 ▼
       Similarity Calculation
                 │
                 ▼
         Weighted Scoring
                 │
                 ▼
         Threshold Filtering
                 │
                 ▼
             matches.csv
```

The objective is to avoid comparing every record in one register against every record in the other register.

Instead, candidate generation reduces the number of pairs that need detailed comparison.

## 5. Data Normalization

Company information can contain differences in capitalization, punctuation, spacing, abbreviations, city names and date formats.

Normalization standardizes these values before comparison.

The implementation separates normalization into dedicated modules:

### `normalizer.py`

Provides shared text normalization functionality used by the matching pipeline.

### `city_normalizer.py`

Handles city-name normalization and common city-name variations or aliases.

### `date_normalizer.py`

Standardizes date information to make comparisons more consistent across different date formats.

### Why normalization matters

Consider these company names:

- `Reliance Industries Ltd.`
- `RELIANCE INDUSTRIES LIMITED`
- `Reliance Inds`

A direct string comparison would treat them as different strings.

Normalization and fuzzy comparison help identify similarities despite formatting differences.

## 6. Candidate Generation and Blocking

### 6.1 Why blocking is necessary

If every record in register A were compared against every record in register B, the number of comparisons would grow dramatically.

For two datasets containing 50,000 records each, an exhaustive comparison would require:

\[
50,000 \times 50,000 = 2,500,000,000
\]

possible comparisons.

This is impractical under the assessment's runtime constraint.

### 6.2 Multi-route candidate generation

The implementation uses multiple candidate-generation routes.

The recorded development work includes:

- Rare-token name blocking.
- Registry-reference-based candidate generation.
- Address-based candidate generation.
- Date-related candidate generation.
- Jurisdiction-based candidate generation.
- City-related candidate generation.

The candidate routes are combined so that a pair can still be considered when one attribute is missing or inconsistent.

### 6.3 Development experiments

During development, alternative blocking strategies were investigated, including:

- Rare name-token blocking.
- Combined candidate-generation routes.
- City alias handling.
- Jurisdiction-plus-city blocking.
- Exact-date and year-based candidate generation.

The objective was to improve candidate coverage while keeping execution time within the required limit.

## 7. Matching and Similarity Scoring

After candidate generation, each candidate pair is evaluated using multiple company attributes.

The implementation uses RapidFuzz for fuzzy string comparisons.

The recorded matching signals include:

| Attribute | Purpose |
|---|---|
| Company name | Measures similarity between company names |
| Registry reference | Provides an additional identifying signal |
| Address | Compares available address information |
| Incorporated date | Compares normalized date information |
| Jurisdiction | Provides country-level context |
| City | Helps distinguish companies with similar names |

### Weighted scoring

The implementation combines evidence from multiple attributes into a weighted score.

A candidate is accepted when its score reaches the configured matching threshold.

The final recorded threshold is:

\[
90
\]

The exact scoring weights are defined in the implementation and should be inspected in `scoring.py` and `matcher.py`.

**Important:** A high similarity score is evidence of a likely match, not a mathematical guarantee that two records represent the same company.

## 8. One-to-Many Matching

The implementation does not impose a strict one-to-one assignment constraint.

It allows multiple candidate matches where the data and scoring process produce them.

This is important because the assessment output is a collection of matching record pairs, not necessarily a one-to-one mapping.

## 9. Project File Structure

```text
Problem_A/
│
├── production.py
├── matcher.py
├── normalizer.py
├── city_normalizer.py
├── date_normalizer.py
├── scoring.py
│
├── run.sh
├── check_format.py
├── validate_sample.py
├── SETUP.md
│
├── matches.csv
│
└── wheels/
    ├── RapidFuzz wheel for CPython 3.11
    ├── RapidFuzz wheel for CPython 3.12
    └── RapidFuzz wheel for CPython 3.13
```

### Main implementation files

| File | Responsibility |
|---|---|
| `production.py` | Main production execution pipeline |
| `matcher.py` | Candidate matching logic |
| `normalizer.py` | Shared text normalization |
| `city_normalizer.py` | City normalization |
| `date_normalizer.py` | Date normalization |
| `scoring.py` | Similarity scoring |
| `run.sh` | Command-line execution |
| `check_format.py` | Output format validation |
| `validate_sample.py` | Sample-key evaluation |
| `SETUP.md` | Setup and execution instructions |
| `wheels/` | Offline dependency installation resources |

## 10. Execution Instructions

Run the program using the required command from the repository root:

```bash
./Problem_A/run.sh datasets/problem_a/register_a.csv datasets/problem_a/register_b.csv Problem_A/matches.csv
```

The execution script invokes the Python implementation and generates the requested output file.

### Offline dependency installation

When installing the dependency manually from the `Problem_A` directory:

```bash
python3 -m pip install --no-index --find-links wheels rapidfuzz==3.14.7
```

The `--no-index` option prevents pip from accessing online package indexes.

The `--find-links wheels` option tells pip to look for the dependency in the local wheel directory.

Refer to `Problem_A/SETUP.md` for the detailed setup instructions and supported environment information.

## 11. Testing and Validation

The implementation was evaluated using the supplied sample key.

### Recorded sample evaluation

| Metric | Result |
|---|---:|
| Sample records in register A | 2,500 |
| Gold matching pairs | 1,649 |
| Predicted pairs | 1,541 |
| True positives | 1,455 |
| False positives | 86 |
| False negatives | 194 |
| Precision | 94.42% |
| Recall | 88.24% |
| F1 score | 0.9122 |

### Metric definitions

**Precision**

\[
Precision = \frac{TP}{TP+FP}
\]

Precision measures how many predicted matches were correct.

**Recall**

\[
Recall = \frac{TP}{TP+FN}
\]

Recall measures how many actual matches were identified.

**F1 Score**

\[
F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall}
\]

F1 balances precision and recall.

### Additional recorded checks

- The Problem A output format checker passed for the recorded `matches.csv`.
- The recorded output contained 30,254 unique pairs.
- The shell script syntax was checked using `bash -n` in Git Bash.
- Recorded Windows runtime measurements ranged approximately from 76 to 90 seconds.

## 12. Performance Considerations

The system uses candidate generation to avoid exhaustive pairwise comparison.

Performance depends on:

- Number of generated candidate pairs.
- Normalization overhead.
- Fuzzy similarity calculations.
- Number of available attributes.
- Input data quality.

The recorded Windows benchmark was close to the assessment's 90-second limit.

The benchmark should not be interpreted as proof of identical performance on Linux.

## 13. Limitations and Verification Status

The following limitations are important:

1. Sample-key metrics do not guarantee the same accuracy on hidden evaluation data.
2. The Windows runtime does not establish Linux runtime performance.
3. A clean Linux end-to-end execution was not confirmed in the recorded development history.
4. Format validation confirms output structure, not the correctness of every predicted pair.
5. Candidate generation may miss matches when records share insufficient blocking information.

The Linux execution and offline installation path should be verified on a clean Linux environment before claiming fully tested portability.

## 14. Conclusion

The Reconciler was developed as a modular company entity resolution system using data normalization, multi-route candidate generation, fuzzy string comparison and weighted scoring.

The recorded sample evaluation achieved:

- 94.42% precision.
- 88.24% recall.
- 0.9122 F1 score.

The output format and shell-script syntax checks passed in the recorded development environment.

The solution was designed around the assessment's offline and single-core execution constraints. Clean Linux end-to-end validation remains an outstanding verification item.

---

**End of Problem A Documentation**
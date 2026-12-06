# Solvendo Internship 2026 — Technical Assessment

Solutions to the Solvendo Internship 2026 technical assessment, covering two problems:

1. **The Reconciler** — Company entity resolution using Python.
2. **The Verifier** — Verification of geopolitical and treaty-related claims using structured evidence and confidence scores.

This repository contains the implementations, output files, validation scripts, technical documentation, and development history for both problems.

## Repository Structure

```text
solvendo-internship-2026/
│
├── AI_Conversation_History/
│   ├── Problem_A/
│   └── Problem_B/
│
├── Documentation/
│   ├── README.md
│   ├── PROBLEM_A_DOCUMENTATION.md
│   ├── PROBLEM_B_DOCUMENTATION.md
│   └── TESTING_AND_VALIDATION.md
│
├── Problem_A/
│   ├── wheels/
│   ├── matcher.py
│   ├── normalizer.py
│   ├── scoring.py
│   ├── production.py
│   ├── claims.json
│   ├── matches.csv
│   ├── run.sh
│   ├── SETUP.md
│   └── check_format.py
│
├── Problem_B/
│   ├── answers.json
│   ├── claims.json
│   ├── claims_check.json
│   └── check_format.py
│
├── PROMPT_HISTORY.md
└── .gitignore
```

## Problem A — The Reconciler

A Python-based company entity resolution system designed to identify matching company records across two CSV registers.

**Key components:**
- Data normalization and preprocessing.
- Candidate generation to identify potential matches.
- Similarity-based matching and weighted scoring.
- Threshold-based match selection.
- Single-core processing.
- CSV output generation.

**Input:** `register_a.csv` and `register_b.csv`

**Output:** `matches.csv`, containing matched record pairs in two-column format without a header.

### Running the Reconciler

From the repository root on a compatible Linux environment:

```bash
chmod +x Problem_A/run.sh

./Problem_A/run.sh \
  /path/to/register_a.csv \
  /path/to/register_b.csv \
  Problem_A/matches.csv
```

The input CSV files are not included in this repository. They must be supplied separately.

For offline dependency setup and additional instructions, see [`Problem_A/SETUP.md`](Problem_A/SETUP.md).

## Problem B — The Verifier

A structured claim-verification solution covering 30 geopolitical and treaty-related claims.

Each answer includes:
- A verdict: `supported`, `contradicted`, or `unverifiable`.
- A confidence score.
- Supporting source information.
- A concise explanation of the reasoning.

**Input:** `Problem_B/claims.json`

**Output:** `Problem_B/answers.json`

### Validating the Output

Run the format checker from the repository root:

```bash
python Problem_B/check_format.py \
  Problem_B/answers.json \
  Problem_B/claims.json
```

The checker validates the structure and formatting of the submitted answers. It does not independently establish factual correctness.

## Documentation

Detailed implementation and validation information is available in the `Documentation/` directory:

| Document | Description |
|---|---|
| [Problem A Documentation](Documentation/PROBLEM_A_DOCUMENTATION.md) | Reconciler architecture, methodology, and implementation |
| [Problem B Documentation](Documentation/PROBLEM_B_DOCUMENTATION.md) | Verifier methodology and answer structure |
| [Testing and Validation](Documentation/TESTING_AND_VALIDATION.md) | Testing procedures and validation results |
| [Detailed README](Documentation/README.md) | Project overview and navigation |

## Development History

- `PROMPT_HISTORY.md` contains the consolidated prompt history.
- `AI_Conversation_History/` contains the development-history documents for both problems.

The development-history documents are reconstructed summaries rather than complete verbatim conversation exports.

## Technologies Used

- Python
- RapidFuzz
- CSV and JSON
- Shell scripting
- Git and GitHub

## Important Notes

- The assessment datasets are excluded from this public repository.
- Problem A requires the original input CSV files to execute.
- Offline dependency wheels and setup instructions are provided in `Problem_A/`.
- Validation scripts are included for checking output formats.
- Reported testing results are documented in `Documentation/TESTING_AND_VALIDATION.md`.

---

**Solvendo Internship 2026 — Technical Assessment**

Developed by [Syed Sadath](https://github.com/syeds17).

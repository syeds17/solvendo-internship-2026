# Solvendo Internship 2026 — Assessment Documentation

**Candidate:** Syed Sadath
**Assessment:** Solvendo Internship 2026
**Projects:** The Reconciler and The Verifier

---

## 1. Overview

This repository contains the implementation of both technical problems assigned as part of the Solvendo Internship 2026 assessment.

The assessment consists of two independent projects:

| Project | Name | Objective |
|---|---|---|
| Problem A | The Reconciler | Identify matching company records across two datasets. |
| Problem B | The Verifier | Verify geopolitical and treaty-related claims using authoritative sources. |

Both projects have been organized separately to keep their implementations, dependencies, outputs and validation procedures independent.

## 2. Repository Structure

```text
Solvendo_Assessment/
│
├── PROMPT_HISTORY.md
│
├── AI_Conversation_History/
│   ├── Problem_A/
│   │   └── Problem_A_Development_History.docx
│   │
│   └── Problem_B/
│       └── Problem_B_Development_History.docx
│
├── Documentation/
│   ├── README.md
│   ├── PROBLEM_A_DOCUMENTATION.md
│   ├── PROBLEM_B_DOCUMENTATION.md
│   └── TESTING_AND_VALIDATION.md
│
├── Problem_A/
│   ├── run.sh
│   ├── production.py
│   ├── matcher.py
│   ├── normalizer.py
│   ├── city_normalizer.py
│   ├── date_normalizer.py
│   ├── scoring.py
│   ├── check_format.py
│   ├── validate_sample.py
│   ├── SETUP.md
│   ├── matches.csv
│   └── wheels/
│
├── Problem_B/
│   ├── answers.json
│   ├── claims.json
│   ├── claims_check.json
│   └── check_format.py
│
├── datasets/
│   ├── problem_a/
│   │   ├── register_a.csv
│   │   ├── register_b.csv
│   │   └── sample_key.csv
│   │
│   └── problem_b/
│       ├── claims.json
│       └── check_format.py
│
└── Development_Archive/
    └── Problem_A/
```

**Note:** The `datasets/` and `Development_Archive/` directories are local development resources and are excluded from Git using `.gitignore`.

## 3. Problem A — The Reconciler

The Reconciler is a Python-based entity resolution system designed to identify matching company records across two CSV datasets.

**Inputs:**
- `register_a.csv`
- `register_b.csv`

**Output:**
- `matches.csv`

The implementation uses text normalization, candidate generation, fuzzy similarity matching and weighted scoring to identify potential matches.

### Execution

From the repository root, run:

```bash
./Problem_A/run.sh /path/to/register_a.csv /path/to/register_b.csv Problem_A/matches.csv
```

Provide the two input CSV files separately before running the script. The original assessment datasets are excluded from this repository.

The script uses Python and the required RapidFuzz dependency.

For dependency installation, offline setup and environment requirements, refer to:

`Problem_A/SETUP.md`

For the algorithm and implementation details, refer to:

`Documentation/PROBLEM_A_DOCUMENTATION.md`

## 4. Problem B — The Verifier

The Verifier evaluates 30 geopolitical and treaty-related claims.

Each answer contains:
- Claim identifier
- Verdict
- Confidence score
- Source
- Short reasoning

The permitted verdicts are:

- `supported`
- `contradicted`
- `unverifiable`

**Main files:**

| File | Purpose |
|---|---|
| `Problem_B/claims.json` | Claim definitions |
| `Problem_B/answers.json` | Final structured answers |
| `Problem_B/claims_check.json` | Estimated scoring analysis |
| `Problem_B/check_format.py` | Output format validation |

### Validation

From the repository root, execute:

```bash
python Problem_B/check_format.py Problem_B/answers.json Problem_B/claims.json
```

Expected recorded result:

```text
OK: Problem_B/answers.json is well-formed — 30 answers.
```

This confirms that the output follows the expected structure. It does not independently establish factual correctness.

For the research methodology and verdict decisions, refer to:

`Documentation/PROBLEM_B_DOCUMENTATION.md`

## 5. Testing and Validation

The projects were tested independently.

### Problem A

Recorded validation includes:
- Sample-key evaluation.
- Precision, recall and F1 calculation.
- Output format checking.
- Duplicate pair inspection.
- Shell script syntax checking.
- Runtime measurements on the Windows development environment.

### Problem B

Recorded validation includes:
- JSON structure checking.
- Claim count checking.
- Verdict and confidence format checking.
- Review of source references and reasoning.

Detailed results and limitations are documented in:

`Documentation/TESTING_AND_VALIDATION.md`

## 6. AI Assistance and Development History

AI assistance was used during development for technical learning, algorithm exploration, debugging, research support, code review and documentation.

The following records are included:

- `PROMPT_HISTORY.md` — Consolidated prompt and AI usage history.
- `AI_Conversation_History/Problem_A/` — Problem A development history.
- `AI_Conversation_History/Problem_B/` — Problem B development history.

The development history documents reconstructed summaries where exact original prompt transcripts are unavailable. It does not claim to be a verbatim export.

## 7. Development Environment

The primary development environment was:

| Component | Configuration |
|---|---|
| Operating System | Windows 10 |
| Python | 3.13.7 |
| RAM | 16 GB |
| Storage | 256 GB SSD |
| GPU | Integrated graphics |
| IDE | Visual Studio Code |

Problem A also includes offline dependency installation resources. Clean Linux end-to-end execution was not confirmed in the recorded development tests.

## 8. Important Notes

1. The official assessment PDF is the primary source of project requirements.
2. Problem A and Problem B are independent implementations.
3. Development datasets and experimental archives are excluded from Git.
4. Recorded benchmark results describe the tested development environment only.
5. Format validation should not be confused with factual or hidden-test correctness.
6. Estimated scoring values are not official assessment results.

---

**End of README**
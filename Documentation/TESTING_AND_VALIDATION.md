# Solvendo Internship 2026 — Testing and Validation Report

**Candidate:** Syed Sadath
**Assessment:** Solvendo Internship 2026
**Projects:** Problem A — The Reconciler | Problem B — The Verifier

---

## 1. Purpose

This document records the testing and validation performed during the development of both assessment problems.

It distinguishes between:

- Tests that were executed and passed.
- Measured experimental results.
- Estimated results.
- Requirements that have not yet been independently verified.

The purpose is to provide a transparent account of the implementation's current validation status.

## 2. Development Environment

The primary development environment was:

| Component | Configuration |
|---|---|
| Operating System | Windows 10 |
| Python | 3.13.7 |
| RAM | 16 GB |
| Storage | 256 GB SSD |
| GPU | Integrated graphics |
| IDE | Visual Studio Code |
| CPU execution | Single-core execution intended |

The recorded performance measurements were obtained in the Windows development environment.

---

## 3. Problem A — The Reconciler

### 3.1 Functional validation

The following checks were performed during development:

| Test | Purpose | Recorded result |
|---|---|---|
| Sample dataset evaluation | Compare predicted pairs with the supplied sample key | Executed |
| Output format validation | Check generated matching-pair format | Passed |
| Duplicate pair inspection | Check uniqueness of generated pairs | Passed |
| Shell script syntax | Check `run.sh` syntax using `bash -n` | Passed |
| Runtime benchmark | Measure execution time | Executed |

### 3.2 Sample evaluation results

The recorded sample evaluation produced:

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

### 3.3 Metric calculations

**Precision**

\[
Precision = \frac{TP}{TP+FP}
\]

\[
= \frac{1455}{1455+86}
\]

\[
\approx 94.42\%
\]

**Recall**

\[
Recall = \frac{TP}{TP+FN}
\]

\[
= \frac{1455}{1455+194}
\]

\[
\approx 88.24\%
\]

**F1 score**

\[
F1 = 2 \times \frac{Precision \times Recall}{Precision+Recall}
\]

\[
\approx 0.9122
\]

### 3.4 Output validation

The generated output was checked using:

```bash
python Problem_A/check_format.py Problem_A/matches.csv
```

Recorded result:

- Format checker passed.
- 30,254 unique matching pairs were recorded.

The output format check confirms structural compliance. It does not prove that every predicted pair is a correct company match.

### 3.5 Shell script validation

The execution script was checked using:

```bash
bash -n Problem_A/run.sh
```

The syntax check passed in Git Bash.

This validates shell syntax, not successful execution on every Linux distribution.

### 3.6 Runtime measurements

The recorded Windows benchmark runs were:

| Run | Execution time |
|---|---:|
| 1 | 76.21 seconds |
| 2 | 76.91 seconds |
| 3 | 77.94 seconds |
| 4 | 89.51 seconds |

The measurements show that runtime varied between executions and approached the assessment's 90-second limit.

These values are observations from the development environment, not guarantees of performance on other machines.

### 3.7 Problem A outstanding verification

The following items were not confirmed in the recorded development tests:

- Clean Linux end-to-end execution.
- Offline dependency installation on a clean Linux machine.
- Runtime performance on the assessment's actual evaluation environment.
- Hidden evaluation accuracy.

These must not be reported as passed tests.

---

## 4. Problem B — The Verifier

### 4.1 Structural validation

The official Problem B format checker was executed using:

```bash
python Problem_B/check_format.py Problem_B/answers.json Problem_B/claims.json
```

Recorded output:

```text
OK: Problem_B/answers.json is well-formed — 30 answers.
```

<badge color="success">Format validation passed</badge>

This confirms that the prepared answer file contains 30 answers and satisfies the checker's structural requirements.

It does not independently verify the truth of the claims or the correctness of the selected verdicts.

### 4.2 Verdict distribution

The recorded answer file contains:

| Verdict | Number of claims |
|---|---:|
| Supported | 13 |
| Contradicted | 11 |
| Unverifiable | 6 |
| **Total** | **30** |

### 4.3 Research validation approach

The research process reviewed authoritative public records, including:

- United Nations Treaty Collection records.
- Official WTO membership and accession information.
- NATO membership and accession records.
- Official treaty texts and depositary notifications.
- Government communications.
- United Nations institutional documents.
- Public IAEA Board materials.

The research focused on exact dates, membership counts, treaty status, accession, ratification and withdrawal information.

Claims involving private meetings, confidential documents or internal assessments were treated cautiously when the necessary evidence was not publicly established.

### 4.4 Estimated scoring analysis

The prepared `claims_check.json` records:

| Metric | Estimate |
|---|---:|
| Expected correct | 29 |
| Expected Brier score | 0.0458 |

These values are estimates based on the prepared verdicts and confidence assignments.

They are not official scores, independently confirmed ground-truth results or guarantees of assessment performance.

### 4.5 Problem B outstanding verification

The following remain unknown:

- The hidden evaluation answer key.
- The actual factual accuracy score.
- The official Brier score.
- The evaluator's assessment of source quality and reasoning.

Passing the format checker must not be interpreted as passing the factual evaluation.

---

## 5. Combined Validation Summary

| Validation area | Problem A | Problem B |
|---|---|---|
| Main implementation | Developed | Answers prepared |
| Output generated | Yes | Yes |
| Format checker | Passed | Passed |
| Sample evaluation | Executed | Not applicable |
| Performance benchmark | Executed | Not applicable |
| Primary-source research | Not applicable | Conducted |
| Hidden evaluation | Unknown | Unknown |
| Full clean Linux validation | Not confirmed | Not applicable |

---

## 6. Reproducibility

The following commands can be used to repeat the recorded checks from the repository root.

### Problem A — Output format

```bash
python Problem_A/check_format.py Problem_A/matches.csv
```

### Problem A — Sample evaluation

```bash
python Problem_A/validate_sample.py
```

Refer to the script's command-line usage and `Problem_A/SETUP.md` if the local invocation requires additional arguments.

### Problem A — Shell syntax

```bash
bash -n Problem_A/run.sh
```

### Problem B — Output format

```bash
python Problem_B/check_format.py Problem_B/answers.json Problem_B/claims.json
```

**Note:** The sample evaluation, runtime benchmark and format checks may depend on the original development datasets and environment. The datasets directory is excluded from Git.

---

## 7. Testing Integrity and Limitations

The following principles were followed when recording results:

1. Only recorded test results are described as completed.
2. Estimated scores are explicitly labelled as estimates.
3. Format validation is distinguished from factual correctness.
4. Windows benchmark results are not presented as Linux benchmark results.
5. Clean Linux execution is not claimed without a successful test.
6. Hidden evaluation performance is not assumed.
7. Publicly unavailable information is not automatically treated as false.
8. No official assessment score is claimed before evaluation.

---

## 8. Final Assessment Readiness Checklist

| Item | Recorded status |
|---|---|
| Problem A implementation | Prepared |
| Problem A output generated | Prepared |
| Problem A format validation | Passed |
| Problem A sample evaluation | Executed |
| Problem A runtime measurement | Recorded |
| Problem A clean Linux test | Not confirmed |
| Problem B answers prepared | Yes |
| Problem B contains 30 answers | Yes |
| Problem B format validation | Passed |
| Problem B factual evaluation | Not independently confirmed |
| Prompt history | Prepared |
| Problem development histories | Prepared |
| Main README | Prepared |
| Problem A documentation | Prepared |
| Problem B documentation | Prepared |

---

## 9. Conclusion

Both Solvendo assessment problems have been developed and their recorded validation activities documented.

Problem A has a recorded sample F1 score of 0.9122, passed output-format validation and has recorded Windows runtime measurements.

Problem B contains 30 structured answers and passed the official format checker.

The remaining limitations, particularly clean Linux execution for Problem A and the unknown hidden evaluation results for both problems, are explicitly acknowledged.

This report is intended to provide a reproducible and honest record of the development and testing work completed.

---

**End of Testing and Validation Report**
# Solvendo Internship 2026 — AI Prompt & Development History

**Candidate:** Syed Sadath
**Assessment:** Solvendo Internship 2026
**Projects:** Problem A — The Reconciler | Problem B — The Verifier
**Purpose:** Transparent documentation of AI assistance, prompts, technical decisions, research, debugging, experiments and validation.

---

## 1. Purpose and Record-Keeping Approach

This document records how AI assistance was used during the development of both Solvendo assessment problems.

The goal was not to rely blindly on generated solutions. AI was used as a technical guide, Python mentor, research assistant and code-review partner while the candidate worked through implementation, testing, debugging and validation.

This document distinguishes between:

- **Reconstructed prompts:** Summaries of original instructions where exact wording is unavailable.
- **Recorded development activities:** Technical work and decisions documented during the project.
- **Reusable prompt templates:** Examples intended for future use, not historical interactions.

This is not a verbatim export of the complete ChatGPT conversation history.

---

## 2. Initial Project Instructions

### Prompt 1 — Initial Project Instructions

**Status:** Reconstructed from the original instructions shared by the candidate. Not a verbatim transcript.

> You are my senior AI/ML engineer, Python mentor and technical project guide.
>
> I am working on the Solvendo Internship 2026 technical assessment. Treat the official assessment PDF as the primary specification and follow its requirements carefully.
>
> I need to complete both assigned problems:
>
> - **Problem A — The Reconciler:** Build a system to match company records between two datasets. Follow the specified input, output, performance, accuracy and execution requirements.
> - **Problem B — The Verifier:** Verify geopolitical statements using authoritative primary sources and produce the required structured answers and confidence scores.
>
> I want to build both projects from scratch while learning the technologies and concepts involved. Explain the reasoning behind important decisions instead of simply giving me code.
>
> My development environment:
>
> - Operating system: Windows 10
> - RAM: 16 GB
> - Storage: 256 GB SSD
> - GPU: Integrated graphics
> - Python: 3.13.7
> - IDE: Visual Studio Code
>
> Follow a structured, step-by-step development approach. Do not invent requirements, fabricate test results or provide large unexplained code dumps. Write modular, testable code and measure performance through actual experiments.
>
> Guide me one step at a time and explain what each command does.

**Note:** This is a reconstruction of the initial project instructions, not the original verbatim prompt.

---

## 3. Problem A — The Reconciler

### 3.1 Development objective

Build a Python-based company entity resolution system that identifies records referring to the same company across:

- `register_a.csv`
- `register_b.csv`

The required output is `matches.csv`, containing two columns without a header.

The assessment specifies approximately 50,000 records, a runtime target below 90 seconds, single-core execution and offline operation on a clean Linux environment.

### 3.2 AI-assisted development activities

The following activities summarize the documented development work. They are not presented as exact historical prompts.

| No. | Development activity | Work performed |
|---|---|---|
| A1 | Environment and project setup | Organized the project structure and Python environment. |
| A2 | Data normalization | Developed text, city and date normalization modules. |
| A3 | Candidate generation | Explored multiple blocking strategies to reduce unnecessary pair comparisons. |
| A4 | Matching algorithm | Developed fuzzy matching and weighted multi-field scoring. |
| A5 | Error analysis | Investigated false positives, false negatives and missed candidates. |
| A6 | Optimization | Compared blocking and scoring approaches using benchmark experiments. |
| A7 | Validation | Evaluated the implementation using the supplied sample key and format checker. |
| A8 | Packaging | Prepared the execution script, offline dependency wheels and setup instructions. |

### 3.3 Technologies and implementation

- Python
- RapidFuzz 3.14.7
- Text and date normalization
- Multi-route candidate generation
- Weighted fuzzy matching
- CSV processing
- Shell scripting

### 3.4 Recorded validation results

The recorded sample evaluation produced:

| Metric | Result |
|---|---:|
| Sample records | 2,500 |
| Gold matching pairs | 1,649 |
| Predicted pairs | 1,541 |
| True positives | 1,455 |
| False positives | 86 |
| False negatives | 194 |
| Precision | 94.42% |
| Recall | 88.24% |
| F1 score | 0.9122 |

The recorded Windows benchmark runs were approximately 76–90 seconds.

The Problem A format checker passed for the recorded output, and the shell script syntax was checked using `bash -n`.

**Limitation:** A clean Linux end-to-end execution was not confirmed in the recorded development history. Sample metrics do not guarantee hidden-test performance.

---

## 4. Problem B — The Verifier

### 4.1 Development objective

Verify 30 geopolitical and treaty-related statements using authoritative primary sources.

Each answer requires:

- Claim ID
- Verdict: `supported`, `contradicted` or `unverifiable`
- Confidence score
- Primary source
- One-line reasoning

All claims were assessed using the specified `as_of` date of 4 December 2026.

### 4.2 AI-assisted research activities

| No. | Research activity | Work performed |
|---|---|---|
| B1 | Assessment interpretation | Reviewed the required verdicts, confidence range and output structure. |
| B2 | Primary-source research | Investigated official treaty depositary and institutional records. |
| B3 | Treaty verification | Checked treaty dates, entry-into-force provisions and membership status. |
| B4 | Organization membership | Reviewed WTO and NATO membership and accession records. |
| B5 | Withdrawal and accession research | Checked official notifications and depositary records. |
| B6 | Confidential claims | Distinguished publicly verifiable facts from private or confidential allegations. |
| B7 | Confidence assessment | Reviewed confidence values associated with selected verdicts. |
| B8 | Final validation | Ran the official Problem B format checker. |

### 4.3 Research areas

The research covered:

- BBNJ Agreement
- World Trade Organization
- NATO
- Rome Statute and International Criminal Court
- Treaty on the Prohibition of Nuclear Weapons
- Arms Trade Treaty
- Paris Agreement
- UN Secretariat staffing measures
- International Atomic Energy Agency Board materials

### 4.4 Important verification principles

1. Prefer the authoritative document over secondary reporting.
2. Distinguish treaty signatories from states parties.
3. Distinguish accession from signature and ratification.
4. Judge claims according to their specified `as_of` date.
5. Do not treat the absence of public evidence as proof that confidential information does not exist.
6. Use `unverifiable` when a claim cannot be established from available public sources.

### 4.5 Recorded validation

The official checker was executed using:

`python Problem_B\check_format.py Problem_B\answers.json Problem_B\claims.json`

Observed result:

`OK: Problem_B\answers.json is well-formed — 30 answers.`

This confirms structural validity only. It does not independently verify factual correctness or the assessment's hidden answer key.

The current `claims_check.json` records an estimated expected-correct value of 29 and an estimated Brier score of 0.0458. These are estimates, not official assessment results.

---

## 5. Debugging, Experiments and Technical Decisions

AI assistance was also used to help investigate implementation issues and evaluate alternatives.

### Problem A

The documented experiments included:

- Rare-token blocking comparisons.
- City alias and jurisdiction-city blocking.
- Date and year-based candidate generation.
- Duplicate candidate-pair inspection.
- False-positive and false-negative analysis.
- Scoring and threshold comparisons.
- Runtime profiling and benchmark comparisons.

### Problem B

The documented research and review included:

- Checking official treaty status records.
- Comparing membership and accession counts.
- Reviewing withdrawal notifications.
- Evaluating whether confidential claims could be verified publicly.
- Reviewing verdict consistency and confidence assignments.

Only recorded results are presented as completed work. Proposed tests and unconfirmed deployment checks are not represented as successful executions.

---

## 6. AI Usage and Candidate Contribution

AI assistance was used to support the following activities:

- Understanding assessment requirements.
- Exploring algorithms and implementation approaches.
- Learning Python libraries and technical concepts.
- Structuring modules and project files.
- Debugging errors.
- Reviewing implementation decisions.
- Designing experiments.
- Interpreting validation results.
- Researching authoritative sources.
- Preparing technical documentation.

The candidate remained responsible for reviewing the implementation, running commands, inspecting outputs, making project decisions and preparing the final deliverables.

AI-generated suggestions were treated as assistance requiring review and validation, not as automatic proof of correctness.

---

## 7. Reusable Professional Prompt Templates

**Important:** These are reusable templates, not historical interactions.

### Template A — Dataset Inspection

Act as a senior data engineer. Help me inspect the provided datasets before implementation. Identify schemas, data types, missing values, duplicate records, data quality issues and potential challenges. Explain each finding and wait for my confirmation before proceeding.

### Template B — Algorithm Design

Act as a senior algorithm engineer. Analyze the assessment requirements and propose an algorithm that satisfies the stated constraints. Explain the approach, complexity, trade-offs, edge cases and alternatives. Do not implement anything until the design is reviewed.

### Template C — Code Review

Review my implementation as a senior Python engineer. Look for correctness issues, edge cases, performance bottlenecks, maintainability problems and violations of the assessment requirements. Explain each issue and recommend focused changes.

### Template D — Performance Testing

Help me design a reproducible performance test. Measure actual execution time and resource usage under the specified constraints. Separate measured results from estimates and explain how to report the results honestly.

### Template E — Primary-Source Verification

Act as a research analyst. Verify the provided claim using authoritative primary sources. Check the exact wording, date, source authority and relevant historical status. Distinguish supported, contradicted and unverifiable claims. Do not treat secondary reporting as a substitute for the original document.

### Template F — Final Submission Audit

Act as an assessment reviewer. Compare my completed project against every requirement in the official specification. Check filenames, input/output formats, execution instructions, dependencies, documentation, test results and packaging. Identify missing requirements without assuming they are complete.

---

## 8. Record-Keeping Rules

1. Record actual prompts only after they have been used.
2. Preserve original prompt wording whenever an authentic transcript is available.
3. Label reconstructed prompts and summaries clearly.
4. Record meaningful debugging discussions and technical corrections.
5. Distinguish measured results from estimates.
6. Never invent AI interactions, test results, performance measurements or evaluation scores.
7. Keep reusable templates separate from historical prompt records.
8. Update this document when additional development activities are completed.

---

## 9. Final Record Status

| Document or record | Status |
|---|---|
| Initial project instructions | Reconstructed |
| Problem A development summary | Prepared separately |
| Problem B development summary | Prepared separately |
| Reusable prompt templates | Prepared |
| Complete verbatim ChatGPT transcript | Not included |
| Official assessment score | Not yet known |

**Document status:** Consolidated AI prompt and development history prepared from the available project record.

**Integrity statement:** This document is intended to transparently describe AI-assisted development. Reconstructed summaries are not represented as verbatim conversations, and estimated results are not represented as official assessment scores.

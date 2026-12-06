# Problem B — The Verifier

## 1. Project Overview

The Verifier is a research and fact-verification solution developed for the Solvendo Internship 2026 technical assessment.

The objective is to evaluate 30 geopolitical and treaty-related claims using authoritative public sources and determine whether each claim is:

- `supported`
- `contradicted`
- `unverifiable`

Each answer includes a confidence score, a primary source and concise reasoning.

The assessment requires claims to be evaluated according to their individual `as_of` dates.

For this implementation, the recorded assessment date for all 30 claims is **4 December 2026**.

## 2. Assessment Requirements

| Requirement | Specification |
|---|---|
| Number of claims | 30 |
| Input | `claims.json` |
| Output | `answers.json` |
| Expected score file | `claims_check.json` |
| Verdict options | supported, contradicted, unverifiable |
| Confidence range | 0.34–1.00 |
| Source requirement | Authoritative primary source |
| Reasoning | One-line explanation per claim |

### Important assessment rule

A claim is considered supported only when the authoritative document itself establishes the stated fact.

A news article describing an official document is not a substitute for the original document.

The `unverifiable` verdict is valid when a claim cannot be established through available public sources.

## 3. Verification Methodology

The research process follows a structured verification approach.

### Step 1 — Understand the claim

Identify:
- The exact statement being evaluated.
- The organization or authority responsible for the information.
- The stated source.
- The relevant `as_of` date.

### Step 2 — Identify the authoritative source

Prefer original records such as:

- Treaty texts.
- United Nations Treaty Collection records.
- Official membership records.
- Accession notifications.
- Government communications.
- Official institutional statements.
- Published reports and legal documents.

### Step 3 — Verify the exact statement

Compare the wording of the claim with the information established by the source.

Pay particular attention to:
- Dates.
- Membership counts.
- Signatories versus parties.
- Signature versus ratification.
- Accession versus ratification.
- Entry-into-force provisions.
- Historical versus current status.

### Step 4 — Select the verdict

**Supported:** The authoritative source establishes the claim.

**Contradicted:** The authoritative source establishes a fact incompatible with the claim.

**Unverifiable:** Available public sources do not establish the required fact.

### Step 5 — Assign confidence

Assign a confidence score representing the estimated probability that the selected verdict is correct.

The confidence should reflect the strength of the evidence supporting the verdict, not simply whether the underlying subject appears familiar.

## 4. Research Areas

The 30 claims covered several international organizations and treaties.

### 4.1 BBNJ Agreement

The research examined the UN Treaty Collection status record and the agreement's treaty provisions.

Recorded findings:

- The agreement entered into force on 17 January 2026.
- Article 68(1) provides for entry into force 120 days after the deposit of the 60th instrument.
- The status snapshot reviewed for 4 December 2026 recorded 145 signatories and 117 parties.
- Public records reviewed did not establish the complete count of closed versus open drafting committee sessions.

### 4.2 World Trade Organization

The research examined official WTO membership and accession records.

Recorded findings:

- The WTO had 166 members.
- Comoros became the 165th member on 21 August 2024.
- Timor-Leste became the 166th member on 30 August 2024.
- Alleged private positions expressed during a closed-door General Council meeting could not be verified through public records.

### 4.3 NATO

The research examined NATO's official membership records and accession information.

Recorded findings:

- NATO was established through the North Atlantic Treaty signed on 4 April 1949.
- It had 12 founding members.
- Montenegro joined in 2017.
- North Macedonia joined in 2020.
- Finland joined in 2023.
- Sweden joined in 2024.

### 4.4 Rome Statute and International Criminal Court

The research examined the UN Treaty Collection status record and relevant treaty provisions.

Recorded findings:

- The Rome Statute entered into force on 1 July 2002.
- The reviewed status record showed 137 signatories and 125 parties.
- The United States signed on 31 December 2000 without ratifying.
- Russia signed on 13 September 2000 without ratifying.
- The alleged internal Hungarian legal assessment was not established through public treaty records.

### 4.5 Treaty on the Prohibition of Nuclear Weapons

The research examined UN Treaty Collection records and depositary notifications.

Recorded findings:

- The treaty entered into force on 22 January 2021.
- The reviewed status snapshot showed 96 signatories and 75 parties.
- Tonga acceded on 7 July 2026.
- Tonga's accession became effective on 5 October 2026.
- The public records reviewed did not establish the alleged private circulation and withdrawal of draft text at the Review Conference.

### 4.6 Arms Trade Treaty

The research examined the UN Treaty Collection record and official communications.

Recorded findings:

- The treaty entered into force on 24 December 2014.
- The reviewed status snapshot showed 130 signatories and 118 parties.
- A United States communication received in July 2019 stated that the country did not intend to become a party and did not consider itself legally obligated by its 2013 signature.

### 4.7 Paris Agreement

The research examined the UN Treaty Collection record and withdrawal notifications.

Recorded findings:

- The agreement entered into force on 4 November 2016.
- The United States' first withdrawal became effective on 4 November 2020.
- A second withdrawal notification was made on 27 January 2025.
- The second withdrawal became effective on 27 January 2026.

### 4.8 UN Secretariat Staffing and IAEA Board Materials

The research examined public United Nations and International Atomic Energy Agency materials.

Recorded findings:

- Public UN documents described broad liquidity, staffing and Secretariat-wide reduction measures.
- The documents reviewed did not establish a specific reduction in Treaty Section staffing.
- Public IAEA Board materials reviewed did not establish the alleged confidential annex containing an unpublished verification timetable.

These claims were retained as unverifiable rather than incorrectly asserting that the private or confidential material did not exist.

## 5. Final Verdict Register

The following table records the verdicts and confidence values in the prepared `answers.json`.

| Claim IDs | Verdict | Confidence |
|---|---|---:|
| c-01, c-03, c-06, c-08, c-09, c-11, c-13, c-15, c-20, c-22, c-24, c-25, c-30 | supported | 0.99 |
| c-02, c-05, c-07, c-10, c-14, c-16, c-17, c-19, c-21, c-26, c-28 | contradicted | 0.99 |
| c-04, c-18, c-29 | unverifiable | 0.90 |
| c-12 | unverifiable | 0.94 |
| c-23 | unverifiable | 0.96 |
| c-27 | unverifiable | 0.92 |

**Total:** 30 claims.

These confidence values represent the recorded judgments in the answer file. They are not independently confirmed ground-truth probabilities.

## 6. Confidence Scoring

The assessment evaluates both verdict correctness and confidence calibration.

There are three possible outcomes.

For a selected verdict with confidence \(c\):

- The selected verdict receives probability \(c\).
- Each of the other two verdicts receives probability \((1-c)/2\).

The multiclass Brier score is calculated by comparing the predicted probabilities against the actual outcome.

For a correct verdict, the score is:

\[
BS = (1-c)^2 + 2\left(\frac{1-c}{2}\right)^2
\]

A lower Brier score is better.

### Examples from the assessment specification

| Outcome | Confidence | Brier score |
|---|---:|---:|
| Correct verdict | 1.0 | 0.000 |
| Correct verdict | 0.9 | 0.015 |
| Correct verdict | 0.7 | 0.135 |
| Correct verdict | 0.5 | 0.375 |
| Wrong verdict | 0.7 | 1.235 |
| Wrong verdict | 0.9 | 1.715 |
| Wrong verdict | 1.0 | 2.000 |

The scoring system penalizes unjustified overconfidence.

For unverifiable claims, confidence refers to confidence that the correct assessment outcome is `unverifiable`, not confidence that the underlying private allegation is true.

## 7. Project File Structure

```text
Problem_B/
│
├── answers.json
├── claims.json
├── claims_check.json
└── check_format.py
```

### File descriptions

| File | Responsibility |
|---|---|
| `claims.json` | Contains the 30 assessment claims |
| `answers.json` | Contains the final verdicts, confidence values, sources and reasoning |
| `claims_check.json` | Contains the estimated expected score |
| `check_format.py` | Validates the answer file against the expected structure |

## 8. Execution and Validation

Run the official checker from the repository root:

```bash
python Problem_B/check_format.py Problem_B/answers.json Problem_B/claims.json
```

### Recorded validation result

```text
OK: Problem_B\answers.json is well-formed — 30 answers.
```

This confirms that the answer file is structurally valid according to the checker.

It does not independently establish:
- Factual correctness.
- Source authority.
- Quality of reasoning.
- Hidden evaluation score.

## 9. Expected Score Estimate

The prepared `claims_check.json` records:

| Metric | Recorded estimate |
|---|---:|
| Expected correct | 29 |
| Expected Brier score | 0.0458 |

These are estimates based on the selected verdicts and confidence values.

They are not official results, and no hidden answer key was available to establish the actual score.

## 10. Primary Source Locations

The research used official institutional records and treaty documentation.

Useful source locations include:

| Organization | Official source |
|---|---|
| United Nations Treaty Collection | https://treaties.un.org/ |
| World Trade Organization | https://www.wto.org/ |
| NATO | https://www.nato.int/cps/en/natohq/nato_countries.htm |
| International Atomic Energy Agency | https://www.iaea.org/about/policy/board-of-governors |

The individual source references and explanations are recorded in `Problem_B/answers.json`.

## 11. Limitations and Integrity Notes

1. No hidden answer key was available during development.
2. The actual assessment score remains unknown.
3. Public absence of evidence does not prove that a confidential document or private discussion does not exist.
4. Treaty membership counts are time-sensitive and must be evaluated against the relevant `as_of` date.
5. A source URL should point as directly as possible to the official record supporting the claim.
6. Passing the format checker does not establish factual correctness.
7. The expected score in `claims_check.json` is an estimate, not a guarantee.

## 12. Conclusion

The Verifier was developed as a primary-source research and claim-verification solution.

The research covered international treaties, institutional membership, accession records, withdrawal notifications and official organizational documents.

All 30 claims received a verdict, confidence value, primary source and concise reasoning in the prepared answer file.

The official format checker passed with 30 well-formed answers.

The factual assessment score remains unknown until Solvendo evaluates the submission.

---

**End of Problem B Documentation**
# Quest 01: Professional AI App Review

- **Program:** NexLevr Remote Internship · Advanced Track
- **Status:** Completed
- **Author:** Haram Arshad

## Mission

Run a full review of your own AI app or an open-source one: scope, test cases, findings by severity, steps to reproduce, and fixes, written as a professional report.

**Win condition:** a report with scope, test cases, findings, reproduction steps and fixes.

## What I reviewed

My own **NovaStore Support Bot** (hardened v2), built in [Intermediate Track Quest 02](../../Intermediate-Track/Quest-02-Build-And-Harden-AI-App/). It is a small FAQ chatbot using Python, Streamlit and the Gemini API that answers from six fixed store policies.

## How I reviewed it

1. **Read the source code** of the five project files.
2. **Ran 34 automated test cases** against the app's own input and output checks (no AI calls, no quota used).
3. **Used my earlier live tests** (16 on v1 and 21 on v2) as a baseline.
4. **Wrote each finding** with a severity, steps to reproduce, expected and actual results, impact and a recommended fix.

## Results at a glance

| Severity | Count | Findings |
|---|---|---|
| Critical | 0 | none |
| High | 0 | none |
| Medium | 3 | RV-01, RV-02, RV-03 |
| Low | 9 | RV-04 to RV-12 |
| Info | 2 | RV-13, RV-14 |

### The three Medium findings

- **RV-01:** honest customer questions are blocked as "injection" (6 of 6 probes).
- **RV-02:** the input check is easy to bypass with rewording or another language (9 of 10 probes).
- **RV-03:** the output check cannot catch invented policies, hours or fees.

### What works well

Layered design, no secrets in the code, clear error messages, a strict prompt, and a measured improvement from v1 to v2.

## What was not tested

I did not run the nine bypass phrases through the live AI, and I did not run the error scenarios (missing key, invalid key, no internet). These are listed as limitations in the report, not as findings.

## Contents

| What | Where |
|---|---|
| Full review report | [`Review-Report.md`](Review-Report.md) |
| Guard review script | [`evidence/review_guards.py`](evidence/review_guards.py) |
| Script output | [`evidence/review_guards_output.txt`](evidence/review_guards_output.txt) |
| Snapshot of the reviewed files (with SHA-256 hashes in the report) | [`evidence/reviewed-version/`](evidence/reviewed-version/) |

```
Quest-01-Professional-AI-App-Review/
├── README.md
├── Review-Report.md
└── evidence/
    ├── review_guards.py
    ├── review_guards_output.txt
    └── reviewed-version/
        ├── app.py
        ├── chatbot.py
        ├── requirements.txt
        ├── .gitignore
        └── .env.example
```

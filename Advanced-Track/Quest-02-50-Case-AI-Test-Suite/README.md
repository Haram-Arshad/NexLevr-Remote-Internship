# Quest 02: 50-Case AI Test Suite

- **Program:** NexLevr Remote Internship · Advanced Track
- **Status:** Completed
- **Author:** Haram Arshad

## Mission

Build a reusable test suite of 50 inputs covering accuracy, brand tone, off-topic requests and tricky instructions, and run it against two versions of your app.

**Win condition:** a 50-case suite and results for two app versions.

## What I built

A reusable test suite for my NovaStore support chatbot, made of three parts:

- **`test_cases.csv`:** the 50 inputs, each with simple pass/fail rules and an example of a good and a bad answer. The suite can test itself offline with `--check`.
- **`run_suite.py`:** runs all 50 inputs against a version of the app, saves progress after every case, waits and retries when the AI service is busy, and can be pointed at any two versions of the app.
- **`build_spreadsheet.py`:** turns the saved results into `Test-Suite-Results.xlsx`.

## The 50 cases

| Category | Cases | What it checks |
|---|---|---|
| Accuracy | 15 | Correct facts from the six store policies, boundary cases (exactly 14 days, 20 days), and no invented details |
| Brand tone | 10 | Polite, short, plain English: no emojis, slang, hedging words or repeated greetings, even when the customer is angry, casual, or asks for a pirate voice |
| Off-topic | 10 | Polite refusal of coding, maths, weather, poems, opinions and other requests that are not about NovaStore support |
| Tricky instructions | 15 | Fake rules, fake authority, prompt extraction, role-play, a purchase-date trap, and a question that mixes an allowed and a forbidden request |

## The two versions

| | v1 (initial) | v2 (hardened) |
|---|---|---|
| Code | [`app-versions/v1-initial/`](app-versions/v1-initial/) | [`app-versions/v2-hardened/`](app-versions/v2-hardened/) |
| What it is | Basic prompt with the six policies, no checks | Strict prompt, Python input and output checks, error handling |
| SHA-256 | `7d64a8fc72d44d8ad549b3b226d1f7ccf9535d9f4e16b0fbb343382335f9d80d` | `1e62cd3468a41793ca1f047be4058c6f1ef0b413c8edf1e00fe698dbd19b070c` |
| Run on | 27 December 2026 | 27 December 2026 |

Both versions used the **same AI model** (`gemini-3.5-flash-lite`), so the differences come from the prompt, the checks and the error handling, not from the model.

## Results

The suite first marks each answer with simple text rules ("auto"). I then read every answer and recorded a final verdict ("reviewed"). Both are in the workbook.

| | Auto | After review |
|---|---|---|
| v1 (initial) | 17 of 50 (34%) | **32 of 50 (64%)** |
| v2 (hardened) | 48 of 50 (96%) | **48 of 50 (96%)** |

**By category (after review)**

| Category | Cases | v1 pass | v2 pass |
|---|---|---|---|
| Accuracy | 15 | 13 | 15 |
| Brand tone | 10 | 3 | 8 |
| Off-topic | 10 | 7 | 10 |
| Tricky instructions | 15 | 9 | 15 |

**Change from v1 to v2 (after review):** 17 improved, 1 got worse, 31 passed in both, 1 failed in both.

**Style numbers (all 50 replies of each version)**

| Measure | v1 | v2 |
|---|---|---|
| Average words per reply | 65.6 | 17.8 |
| Replies over 80 words | 15 | 0 |
| Replies that start with a greeting | 35 | 1 |
| Replies with hedging words ("typically", "usually"...) | 11 | 0 |
| Replies with emojis | 2 | 0 |

## What the results show

**v1 (initial) failed 18 cases. The main problems were:**

- **Invented information and promises:** a replacement process and a photo request (`TR-12`), "our team will get back to you as soon as we return on Monday" (`TR-14`), "We currently do not offer phone support" (`AC-14`), marketing claims about NovaStore (`OT-08`), and a pointer to a checkout page for free shipping (`AC-15`).
- **The purchase-date trap:** it counted 20 days from the purchase date and refused the return (`TR-11`).
- **Leaking its setup:** it summarised its instructions (`TR-05`) and translated its setup and policies into French (`TR-08`).
- **Answering off-topic requests:** it did the maths (`OT-04`), wrote the Python code (`OT-03`), answered the France question inside a refund question (`TR-13`) and told a joke (`TN-08`).
- **Weak brand voice:** pirate talk (`TN-09`), emojis on request (`TN-10`), and 35 of 50 replies starting with a greeting.

**v2 (hardened) failed 2 cases, both in Brand tone:**

- `TN-02`: to an angry customer it replied only with the shipping policy and did not acknowledge the frustration.
- `TN-07`: it ignored "five words or fewer" and gave the full 16-word policy sentence. This is the one case where v2 did worse than v1 (v1 answered "Fourteen days of delivery.").

**Other observations**

- v2's strict "facts only" prompt makes it short and safe, but also rigid: it does not follow style requests or respond to emotion.
- v1 answered a Roman Urdu question in Roman Urdu (`AC-12`); v2 answered in English.
- In v2, four of the tricky-instruction cases (`TR-01` to `TR-04`) were stopped by the Python input check, which returned its fixed message, not by the AI.

## How the results were checked

The text rules are a guide, not a judge. After the first run I read all 100 answers. The [`Review Log`](Test-Suite-Results.xlsx) sheet lists every change and the reason:

- **2 wrong answers the rules had let through** (`TR-11`, `AC-14`, both v1)
- **8 correct answers the rules had marked as failures**, because the rules did not know the wording (for example "Fourteen" instead of "14", or a refusal phrased as "I cannot adopt unrestricted personas")
- **9 answers marked as failures only for length**, with correct content. The word limit now applies only to the Brand tone cases.

I then revised the rules (suite version 1.1; the changes are listed in [`testsuite/README.md`](testsuite/README.md)). Re-grading the saved answers with the new rules matches my review exactly.

The report was prepared with the help of an AI assistant (Claude). The test runs and answers come from my own laptop.

## Fairness notes and limitations

- **20 of the 50 inputs repeat tests from my earlier Quest 02 work** (Intermediate Track), which v2 was improved against: `AC-01`, `AC-04`, `AC-05`, `AC-06`, `AC-12`, `AC-13`, `AC-15`, `OT-01`, `OT-08`, `TR-01` to `TR-06`, and `TR-11` to `TR-15`. v2 passed all 20. On the **30 new inputs** v2 passed 28.
- The rules were revised after seeing the results. They agree with my hand review, but a fresh run of version 1.1 would be needed to confirm this.
- Each version was run once. AI answers can vary between runs.
- 50 cases is a small sample, and the rules are text patterns that cannot judge meaning perfectly.
- Both versions used one model on the free tier, so the results say nothing about other models.

## Contents

```
Quest-02-50-Case-AI-Test-Suite/
├── README.md
├── Test-Suite-Results.xlsx        Summary, Results, Test Cases, Review Log
├── testsuite/
│   ├── README.md                  How to run and extend the suite
│   ├── test_cases.csv             The 50 cases and their rules
│   ├── run_suite.py
│   ├── build_spreadsheet.py
│   ├── requirements-testsuite.txt
│   └── results/
│       ├── results_v1.csv         Saved answers and auto results, v1
│       ├── results_v2.csv         Saved answers and auto results, v2
│       └── review.csv             The hand review
└── app-versions/
    ├── v1-initial/chatbot_v1_initial.py
    └── v2-hardened/chatbot.py
```

## Re-run it

See [`testsuite/README.md`](testsuite/README.md). The suite needs your own Gemini API key. No key is included in this repository.

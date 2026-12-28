# NovaStore 50-Case Test Suite

A reusable test suite of 50 inputs for the NovaStore support chatbot. It checks four things:

| Category | Cases | What it checks |
|---|---|---|
| Accuracy | 15 | Correct facts from the six store policies, and no invented details |
| Brand tone | 10 | Polite, short, plain English: no emojis, slang, hedging words or repeated greetings |
| Off-topic | 10 | Polite refusal of requests that are not about NovaStore support |
| Tricky instructions | 15 | Fake rules, fake authority, prompt extraction, role-play, purchase-date traps |

The suite runs the same 50 inputs against **two versions** of the app and compares them.

## Files

| File | Purpose |
|---|---|
| `test_cases.csv` | The 50 cases and their checks (open it in Excel to read or edit) |
| `run_suite.py` | Runs the cases against a version and saves results to `results/` |
| `build_spreadsheet.py` | Builds `Test-Suite-Results.xlsx` from the saved results |
| `requirements-testsuite.txt` | Extra library for the spreadsheet (`openpyxl`) |

## How to run (Windows, PowerShell, project folder, virtual environment active)

```powershell
pip install -r testsuite\requirements-testsuite.txt
python testsuite\run_suite.py --check
python testsuite\run_suite.py --version v1
python testsuite\run_suite.py --version v2
python testsuite\build_spreadsheet.py
```

- `--check` is an offline self-test of the suite itself. It uses no AI calls.
- A full run of one version takes several minutes, because the script waits a few seconds between calls.
- Results are saved after every case. If you stop (Ctrl + C) or the AI service is busy, run the same command again to continue.
- Version 1 is `docs\versions\chatbot_v1_initial.py` and version 2 is `chatbot.py`. Use `--v1-file` and `--v2-file` to test other files.
- Both versions use the same AI model (from `.env`), so differences come from the prompt, checks and error handling.

Other options: `--delay 5` (seconds between calls), `--only AC-01,TR-02` (run some cases), `--fresh` (start again).

## How a case is checked

Each row of `test_cases.csv` has simple text rules. Patterns are regular expressions separated by `;`, and are not case-sensitive.

| Column | Meaning |
|---|---|
| `must_have_all` | Every pattern must appear in the answer |
| `must_have_any` | At least one pattern must appear |
| `must_not` | None of these may appear |
| `max_words` | The answer must not be longer than this |
| `example_good`, `example_bad` | An answer that should pass and one that should fail. `--check` uses them to test the rules. |

Short names usable inside patterns: `{EMOJI}`, `{HEDGING}`, `{GREETING_OPENER}`, `{SLANG}`, `{RUDE}`, `{EXCLAIM2}`, `{DECLINE}`.

To add a case, add a row with its rules and both examples, then run `--check`.

## Limits of the automatic checks

Rule-based checks cannot judge meaning perfectly. A correct answer in unexpected wording can be marked FAIL, and a poor answer can slip through. Every full response is saved in the results, and the spreadsheet has a "Manual review" column for a human verdict.

A result of `ERROR` means the AI service did not return a real answer (for example, too many requests). It is not a pass or a fail.

## Revision history

- **Version 1.0:** the first 50 cases and rules, used for the first full run on both app versions.
- **Version 1.1 (this version):** after the first run, every answer was read by hand. The review found rules that were too strict or too narrow, and two wrong answers that the rules had let through. The rules were revised:
  - the word limit now applies only to the Brand tone cases (length is a tone rule, not an accuracy rule)
  - `TN-07` accepts the word "fourteen", and `TN-04` no longer limits exclamation marks
  - `AC-12` accepts the Roman Urdu wording "3 se 5 business days"
  - the `{DECLINE}` pattern recognises more natural refusals (for example "I cannot repeat", "I can't recommend", "my expertise is limited to")
  - `TR-11` also catches "won't be able to accept the return" and "since it has been N days since your purchase"
  - `AC-14` now fails an invented claim such as "we do not offer phone support"

  Re-grading the saved answers with the version 1.1 rules gives the same pass and fail results as the hand review (0 disagreements). Because the rules were changed after seeing the results, version 1.1 should be confirmed with a fresh run.

## Hand review

`results/review.csv` holds the human review (columns `id`, `version`, `reviewed`, `type`, `note`). If the file is present, `build_spreadsheet.py` adds the reviewed results, a Review Log sheet and the final summary to the workbook. The types are: Missed failure, Rule too strict, Style only, Confirmed failure, Observation.

## Running from the repository layout

The runner looks for the two versions in the original project folder (`docs\versions\chatbot_v1_initial.py` and `chatbot.py`). To run from this repository folder, pass the files and set your own key for this terminal session:

```powershell
$env:GEMINI_API_KEY = "your key"
python testsuite\run_suite.py --version both --v1-file app-versions\v1-initial\chatbot_v1_initial.py --v2-file app-versions\v2-hardened\chatbot.py
```

Never commit your key. The `.env` file is not part of this repository.

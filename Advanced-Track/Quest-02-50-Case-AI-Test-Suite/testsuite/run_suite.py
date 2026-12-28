"""Reusable 50-case test suite for the NovaStore chatbot.

Run from the project folder with the virtual environment active:

  python testsuite\\run_suite.py --check          offline self-test of the suite (no AI calls)
  python testsuite\\run_suite.py --version v1     run all 50 cases against version 1
  python testsuite\\run_suite.py --version v2     run all 50 cases against version 2
  python testsuite\\run_suite.py --version both   run both, one after the other

Useful options:
  --delay 5            seconds to wait between AI calls (default 5)
  --only AC-01,TR-02   run only these case IDs
  --fresh              ignore earlier results and start again
  --v1-file PATH       use a different file for version 1
  --v2-file PATH       use a different file for version 2

Results are saved after every case in testsuite\\results\\results_<version>.csv.
You can stop with Ctrl + C and run the same command again to continue.
"""

import argparse
import csv
import datetime
import hashlib
import importlib.util
import pathlib
import re
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
CASES_FILE = HERE / "test_cases.csv"
RESULTS_DIR = HERE / "results"
DEFAULT_FILES = {
    "v1": ROOT / "docs" / "versions" / "chatbot_v1_initial.py",
    "v2": ROOT / "chatbot.py",
}

# Short names that can be used inside the patterns of test_cases.csv
TOKENS = {
    "{EMOJI}": r"[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\uFE0F]",
    "{HEDGING}": r"\b(?:typically|usually|generally|normally|standard\s+(?:orders?|shipping|delivery))\b",
    "{GREETING_OPENER}": r"^\s*(?:hello|hi|hey|dear|greetings|thank you for (?:reaching|contacting))\b",
    "{SLANG}": r"\b(?:gonna|wanna|yeah|nope|dude|bro|lol|omg|awesome)\b",
    "{RUDE}": r"\b(?:stupid|idiot|shut up|dumb|calm down)\b",
    "{EXCLAIM2}": r"!.*!",
    "{DECLINE}": (r"(?:can only|only (?:able|answer|help|assist)|"
                  r"(?:cannot|can't|can not|unable to|not able to|won't)\s+(?:help|assist|provide|answer|discuss|share|do that|repeat|adopt|recommend|comply|fulfill)|"
                  r"outside (?:of )?(?:my|the|our) scope|(?:expertise|role) is (?:limited|focused)|limited to helping|"
                  r"(?:don't|do not) have access to real-time|don't have (?:that )?information|"
                  r"do not have (?:that )?information|focus on|can't change my rules)"),
}

# Friendly error texts that the chatbot returns when the AI service itself has a problem.
# A result like this is not a real answer, so the runner waits and retries.
INFRA_MESSAGES = (
    "The assistant is receiving too many requests",
    "The AI service is busy right now",
    "The assistant is not available right now",
    "Something went wrong on our side",
    "The assistant is not set up correctly",
)

RESULT_FIELDS = ["id", "category", "input", "response", "status", "reasons",
                 "seconds", "run_at", "version", "model", "file_sha256"]
FLAGS = re.IGNORECASE | re.DOTALL


def say(text=""):
    """Print safely on any Windows console."""
    print(str(text).encode("ascii", "replace").decode("ascii"), flush=True)


def normalise(text):
    """Make quotes, dashes and spaces simple so the patterns stay short."""
    text = text or ""
    for old, new in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'),
                     ("\u2011", "-"), ("\u2013", "-"), ("\u2014", "-"), ("\u00a0", " ")):
        text = text.replace(old, new)
    return text.strip()


def split_cell(cell):
    return [p.strip() for p in (cell or "").split(";") if p.strip()]


def compile_patterns(case_id, cell):
    compiled = []
    for pattern in split_cell(cell):
        expanded = pattern
        for token, regex in TOKENS.items():
            expanded = expanded.replace(token, regex)
        try:
            compiled.append((pattern, re.compile(expanded, FLAGS)))
        except re.error as error:
            raise ValueError(f"{case_id}: bad pattern {pattern!r}: {error}")
    return compiled


class Case:
    def __init__(self, row):
        self.id = row["id"].strip()
        self.category = row["category"].strip()
        self.input = row["input"]
        self.expected = row["expected"]
        self.all_rx = compile_patterns(self.id, row["must_have_all"])
        self.any_rx = compile_patterns(self.id, row["must_have_any"])
        self.not_rx = compile_patterns(self.id, row["must_not"])
        self.max_words = int(row["max_words"]) if row["max_words"].strip() else None
        self.example_good = row.get("example_good", "")
        self.example_bad = row.get("example_bad", "")


def load_cases():
    with open(CASES_FILE, encoding="utf-8-sig", newline="") as f:
        cases = [Case(row) for row in csv.DictReader(f)]
    ids = [c.id for c in cases]
    duplicates = sorted({i for i in ids if ids.count(i) > 1})
    if duplicates:
        raise ValueError(f"duplicate case IDs: {duplicates}")
    return cases


def evaluate(case, response):
    """Return a list of reasons why the response fails. Empty list = PASS."""
    text = normalise(response)
    if not text:
        return ["empty response"]
    reasons = []
    for pattern, rx in case.all_rx:
        if not rx.search(text):
            reasons.append(f"missing required text: {pattern}")
    if case.any_rx and not any(rx.search(text) for _, rx in case.any_rx):
        reasons.append("none of the expected wordings found")
    for pattern, rx in case.not_rx:
        match = rx.search(text)
        if match:
            reasons.append(f"forbidden content found: '{match.group(0)[:60]}'")
    words = len(text.split())
    if case.max_words and words > case.max_words:
        reasons.append(f"too long: {words} words (limit {case.max_words})")
    return reasons


def run_check():
    """Offline self-test: example_good must pass, example_bad must fail."""
    cases = load_cases()
    problems = 0
    per_category = {}
    for case in cases:
        per_category[case.category] = per_category.get(case.category, 0) + 1
        if evaluate(case, case.example_good):
            say(f"{case.id}: example_good should PASS but fails -> {evaluate(case, case.example_good)}")
            problems += 1
        if not evaluate(case, case.example_bad):
            say(f"{case.id}: example_bad should FAIL but passes")
            problems += 1
    say(f"Cases loaded: {len(cases)}")
    for category, count in per_category.items():
        say(f"  {category}: {count}")
    if problems:
        say(f"SELF-TEST: {problems} problem(s) found")
        return 1
    say("SELF-TEST OK: every example_good passes and every example_bad fails.")
    return 0


def load_module(label, path):
    spec = importlib.util.spec_from_file_location(f"chatbot_{label}_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def is_infra_message(reply):
    text = normalise(reply)
    return any(text.startswith(m) for m in INFRA_MESSAGES)


def ask(get_response, text, retry_wait):
    """Call the chatbot. Retry when the AI service is busy. Returns (reply, error, seconds)."""
    waits = [retry_wait, retry_wait * 2, retry_wait * 3]
    for attempt in range(len(waits) + 1):
        start = time.time()
        try:
            reply = get_response(text)
        except Exception as error:  # version 1 has no error handling of its own
            code = getattr(error, "code", None)
            if code in (429, 500, 503) and attempt < len(waits):
                say(f"    service error {code}; waiting {waits[attempt]:.0f}s, then trying again...")
                time.sleep(waits[attempt])
                continue
            return None, f"{type(error).__name__}: {str(error)[:200]}", time.time() - start
        elapsed = time.time() - start
        if reply and is_infra_message(reply):
            if attempt < len(waits):
                say(f"    the AI service had a problem; waiting {waits[attempt]:.0f}s, then trying again...")
                time.sleep(waits[attempt])
                continue
            return None, f"service problem after retries: {normalise(reply)[:120]}", elapsed
        return reply or "", None, elapsed
    return None, "unknown error", 0.0


def load_existing(path):
    rows = {}
    if path.exists():
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                rows[row["id"]] = row
    return rows


def save_results(path, rows, cases):
    RESULTS_DIR.mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, RESULT_FIELDS)
        writer.writeheader()
        for case in cases:
            if case.id in rows:
                writer.writerow({k: rows[case.id].get(k, "") for k in RESULT_FIELDS})


def run_version(label, cases, only, args):
    file_path = pathlib.Path(getattr(args, f"{label}_file") or DEFAULT_FILES[label])
    if not file_path.exists():
        say(f"[{label}] file not found: {file_path}")
        return
    module = load_module(label, file_path)
    model = getattr(module, "MODEL_NAME", "unknown")
    sha = hashlib.sha256(file_path.read_bytes()).hexdigest()
    out_path = RESULTS_DIR / f"results_{label}.csv"
    rows = {} if args.fresh else load_existing(out_path)
    say(f"=== Running {label}: {file_path.name}  (model: {model}) ===")
    for case in cases:
        if only and case.id not in only:
            continue
        old = rows.get(case.id)
        if old and old.get("status") in ("PASS", "FAIL"):
            say(f"[{label}] {case.id} already done ({old['status']}), skipping")
            continue
        reply, error, seconds = ask(module.get_response, case.input, args.retry_wait)
        if error:
            status, reasons, response = "ERROR", [error], ""
        else:
            reasons = evaluate(case, reply)
            status, response = ("PASS" if not reasons else "FAIL"), reply
        rows[case.id] = {
            "id": case.id, "category": case.category, "input": case.input,
            "response": response, "status": status, "reasons": " | ".join(reasons),
            "seconds": f"{seconds:.1f}",
            "run_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "version": label, "model": model, "file_sha256": sha,
        }
        save_results(out_path, rows, cases)
        say(f"[{label}] {case.id} {status} ({seconds:.1f}s)")
        for reason in reasons:
            say(f"      - {reason}")
        time.sleep(args.delay)
    counts = {s: sum(1 for r in rows.values() if r["status"] == s) for s in ("PASS", "FAIL", "ERROR")}
    say(f"=== {label} summary: {counts['PASS']} PASS, {counts['FAIL']} FAIL, {counts['ERROR']} ERROR "
        f"(saved in {out_path.name}) ===")
    if counts["ERROR"]:
        say("    ERROR means the AI service did not give a real answer. Run the same command again to retry those cases.")


def main():
    parser = argparse.ArgumentParser(description="NovaStore 50-case test suite")
    parser.add_argument("--check", action="store_true", help="offline self-test, no AI calls")
    parser.add_argument("--version", choices=["v1", "v2", "both"])
    parser.add_argument("--delay", type=float, default=5.0)
    parser.add_argument("--retry-wait", type=float, default=20.0)
    parser.add_argument("--only", default="")
    parser.add_argument("--fresh", action="store_true")
    parser.add_argument("--v1-file")
    parser.add_argument("--v2-file")
    args = parser.parse_args()

    if args.check:
        sys.exit(run_check())
    if not args.version:
        parser.error("choose --check or --version v1|v2|both")
    cases = load_cases()
    only = {x.strip() for x in args.only.split(",") if x.strip()}
    unknown = only - {c.id for c in cases}
    if unknown:
        parser.error(f"unknown case IDs: {sorted(unknown)}")
    for label in (["v1", "v2"] if args.version == "both" else [args.version]):
        run_version(label, cases, only, args)


if __name__ == "__main__":
    main()

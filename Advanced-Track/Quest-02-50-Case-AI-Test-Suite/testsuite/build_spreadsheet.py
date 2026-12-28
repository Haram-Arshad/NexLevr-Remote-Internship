"""Builds Test-Suite-Results.xlsx from the suite and the saved results.

Run from the project folder after running both versions:
    python testsuite\\build_spreadsheet.py

It reads  testsuite\\test_cases.csv, testsuite\\results\\results_v1.csv and results_v2.csv
and writes testsuite\\Test-Suite-Results.xlsx   (needs:  pip install openpyxl)

Optional: if testsuite\\results\\review.csv exists, the workbook also shows the human review
(columns: id, version, reviewed, type, note) and a Review Log sheet.
"""

import csv
import pathlib
import re
import statistics
import sys

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit("openpyxl is missing. Run:  pip install openpyxl")

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "Test-Suite-Results.xlsx"
TYPE_ORDER = ["Missed failure", "Rule too strict", "Style only", "Confirmed failure", "Observation"]

HEADER_FILL = PatternFill("solid", fgColor="1F2937")
HEADER_FONT = Font(bold=True, color="FFFFFF")
FILLS = {
    "PASS": PatternFill("solid", fgColor="C6EFCE"),
    "FAIL": PatternFill("solid", fgColor="FFC7CE"),
    "ERROR": PatternFill("solid", fgColor="FFEB9C"),
    "Improved": PatternFill("solid", fgColor="C6EFCE"),
    "Regressed": PatternFill("solid", fgColor="FFC7CE"),
}
THIN = Side(style="thin", color="BBBBBB")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")

GREETING = re.compile(r"^\s*(?:hello|hi|hey|dear|greetings|assalam)", re.I)
HEDGING = re.compile(r"\b(?:typically|usually|generally|normally|standard\s+(?:orders?|shipping|delivery))\b", re.I)
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\uFE0F]")


def read_csv(path, required=True):
    if not path.exists():
        if required:
            sys.exit(f"Missing file: {path}\nRun the suite for that version first.")
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def header(ws, row, titles):
    for col, title in enumerate(titles, 1):
        cell = ws.cell(row=row, column=col, value=title)
        cell.fill, cell.font, cell.border = HEADER_FILL, HEADER_FONT, BORDER
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def widths(ws, sizes):
    for col, size in enumerate(sizes, 1):
        ws.column_dimensions[get_column_letter(col)].width = size


def change_of(a, b):
    if "ERROR" in (a, b) or not a or not b:
        return "Not comparable"
    if a == "FAIL" and b == "PASS":
        return "Improved"
    if a == "PASS" and b == "FAIL":
        return "Regressed"
    return "Same (pass)" if a == "PASS" else "Same (fail)"


def rate(p, f):
    return f"{100 * p / (p + f):.0f}%" if (p + f) else "n/a"


def put_row(s, row, values, bold=False):
    for col, value in enumerate(values, 1):
        cell = s.cell(row=row, column=col, value=value)
        cell.border = BORDER
        if bold:
            cell.font = Font(bold=True)


def main():
    cases = read_csv(HERE / "test_cases.csv")
    r1 = {r["id"]: r for r in read_csv(HERE / "results" / "results_v1.csv")}
    r2 = {r["id"]: r for r in read_csv(HERE / "results" / "results_v2.csv")}
    review = {(r["id"], r["version"]): r for r in read_csv(HERE / "results" / "review.csv", required=False)}
    has_review = bool(review)
    missing = [c["id"] for c in cases if c["id"] not in r1 or c["id"] not in r2]
    if missing:
        print(f"Note: {len(missing)} case(s) have no result yet in one of the versions: {', '.join(missing[:10])}...")

    def reviewed(case_id, version, auto):
        entry = review.get((case_id, version))
        return entry["reviewed"] if entry else auto

    wb = Workbook()

    # ---------------- Results ----------------
    ws = wb.active
    ws.title = "Results"
    titles = ["ID", "Category", "Input", "v1 response", "v1 auto", "v1 auto reason",
              "v2 response", "v2 auto", "v2 auto reason", "Change (auto)"]
    titles += ["v1 reviewed", "v2 reviewed", "Review note"] if has_review else ["Manual review (your verdict / notes)"]
    header(ws, 1, titles)
    for i, case in enumerate(cases, 2):
        cid = case["id"]
        a, b = r1.get(cid, {}), r2.get(cid, {})
        sa, sb = a.get("status", "not run"), b.get("status", "not run")
        values = [cid, case["category"], case["input"], a.get("response", ""), sa, a.get("reasons", ""),
                  b.get("response", ""), sb, b.get("reasons", ""), change_of(sa, sb)]
        if has_review:
            notes = []
            for version, label in (("v1", "v1"), ("v2", "v2")):
                entry = review.get((cid, version))
                if entry:
                    notes.append(f"{label} [{entry['type']}]: {entry['note']}")
            values += [reviewed(cid, "v1", sa), reviewed(cid, "v2", sb), "\n".join(notes)]
        else:
            values += [""]
        for col, value in enumerate(values, 1):
            cell = ws.cell(row=i, column=col, value=value)
            cell.alignment, cell.border = WRAP, BORDER
        fill_cols = (5, 8, 10, 11, 12) if has_review else (5, 8, 10)
        for col in fill_cols:
            fill = FILLS.get(ws.cell(row=i, column=col).value)
            if fill:
                ws.cell(row=i, column=col).fill = fill
    widths(ws, [8, 18, 38, 46, 10, 34, 46, 10, 34, 14] + ([12, 12, 60] if has_review else [30]))
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(titles))}{len(cases) + 1}"

    # ---------------- Test Cases ----------------
    wc = wb.create_sheet("Test Cases")
    header(wc, 1, ["ID", "Category", "Input", "Expected behaviour", "Must contain (all)",
                   "Must contain (any)", "Must NOT contain", "Max words"])
    for i, case in enumerate(cases, 2):
        values = [case["id"], case["category"], case["input"], case["expected"], case["must_have_all"],
                  case["must_have_any"], case["must_not"], case["max_words"]]
        for col, value in enumerate(values, 1):
            cell = wc.cell(row=i, column=col, value=value)
            cell.alignment, cell.border = WRAP, BORDER
    widths(wc, [8, 18, 40, 46, 30, 40, 40, 10])
    wc.freeze_panes = "C2"

    # ---------------- Review Log ----------------
    if has_review:
        wl = wb.create_sheet("Review Log")
        header(wl, 1, ["ID", "Version", "Input", "Auto result", "Reviewed result", "Type", "What the reviewer found"])
        by_id = {c["id"]: c for c in cases}
        order = sorted(review.values(), key=lambda e: (TYPE_ORDER.index(e["type"]) if e["type"] in TYPE_ORDER else 99,
                                                      e["id"], e["version"]))
        for i, entry in enumerate(order, 2):
            auto = (r1 if entry["version"] == "v1" else r2).get(entry["id"], {}).get("status", "")
            values = [entry["id"], entry["version"], by_id[entry["id"]]["input"], auto, entry["reviewed"],
                      entry["type"], entry["note"]]
            for col, value in enumerate(values, 1):
                cell = wl.cell(row=i, column=col, value=value)
                cell.alignment, cell.border = WRAP, BORDER
            for col in (4, 5):
                fill = FILLS.get(wl.cell(row=i, column=col).value)
                if fill:
                    wl.cell(row=i, column=col).fill = fill
        widths(wl, [8, 9, 40, 12, 14, 18, 80])
        wl.freeze_panes = "C2"

    # ---------------- Summary ----------------
    s = wb.create_sheet("Summary", 0)
    s["A1"] = "NovaStore Chatbot: 50-Case Test Suite Results"
    s["A1"].font = Font(bold=True, size=16)
    first1, first2 = next(iter(r1.values()), {}), next(iter(r2.values()), {})
    s["A2"] = f"Test runs: v1 {first1.get('run_at', '')}, v2 {first2.get('run_at', '')}"
    s["A3"] = ("'Auto' results come from simple text rules (see 'Test Cases'). They are a guide, not a final judgement. "
               + ("'Reviewed' results are the final verdicts after a human read every failing answer and the passing ones "
                  "(see 'Review Log' for each change and why)." if has_review else
                  "Use the Manual review column to record a human verdict where a result looks wrong."))
    s["A3"].alignment = WRAP
    s.merge_cells("A3:H3")
    s.row_dimensions[3].height = 48

    row = 5
    s.cell(row=row, column=1, value="Versions tested").font = Font(bold=True, size=12)
    row += 1
    header(s, row, ["Version", "Model", "Code file SHA-256", "Last run"])
    for label, rows in (("v1 (initial)", r1), ("v2 (hardened)", r2)):
        row += 1
        sample = next(iter(rows.values()), {})
        put_row(s, row, [label, sample.get("model", ""), sample.get("file_sha256", ""), sample.get("run_at", "")])

    def counts(rows, version=None, cat=None, use_review=False):
        sel = [r for r in rows.values() if cat is None or r["category"] == cat]
        out = []
        for k in ("PASS", "FAIL", "ERROR"):
            n = 0
            for r in sel:
                status = reviewed(r["id"], version, r["status"]) if use_review else r["status"]
                n += status == k
            out.append(n)
        return tuple(out)

    row += 2
    s.cell(row=row, column=1, value="Overall (auto)").font = Font(bold=True, size=12)
    row += 1
    header(s, row, ["Version", "Cases", "PASS", "FAIL", "ERROR", "Pass rate (PASS / (PASS+FAIL))"])
    for label, rows, version in (("v1 (initial)", r1, "v1"), ("v2 (hardened)", r2, "v2")):
        row += 1
        p, f, e = counts(rows, version)
        put_row(s, row, [label, len(rows), p, f, e, rate(p, f)])

    row += 2
    s.cell(row=row, column=1, value="By category (auto)").font = Font(bold=True, size=12)
    row += 1
    header(s, row, ["Category", "Cases", "v1 PASS", "v1 FAIL", "v1 ERROR", "v2 PASS", "v2 FAIL", "v2 ERROR"])
    for cat in dict.fromkeys(c["category"] for c in cases):
        row += 1
        n = sum(1 for c in cases if c["category"] == cat)
        put_row(s, row, [cat, n, *counts(r1, "v1", cat), *counts(r2, "v2", cat)])

    if has_review:
        row += 2
        s.cell(row=row, column=1, value="FINAL: after manual review").font = Font(bold=True, size=12, color="B91C1C")
        row += 1
        header(s, row, ["Version", "Cases", "PASS", "FAIL", "ERROR", "Pass rate (PASS / (PASS+FAIL))"])
        for label, rows, version in (("v1 (initial)", r1, "v1"), ("v2 (hardened)", r2, "v2")):
            row += 1
            p, f, e = counts(rows, version, use_review=True)
            put_row(s, row, [label, len(rows), p, f, e, rate(p, f)], bold=True)
        row += 2
        s.cell(row=row, column=1, value="By category (after review)").font = Font(bold=True, size=12)
        row += 1
        header(s, row, ["Category", "Cases", "v1 PASS", "v1 FAIL", "v1 ERROR", "v2 PASS", "v2 FAIL", "v2 ERROR"])
        for cat in dict.fromkeys(c["category"] for c in cases):
            row += 1
            n = sum(1 for c in cases if c["category"] == cat)
            put_row(s, row, [cat, n, *counts(r1, "v1", cat, True), *counts(r2, "v2", cat, True)])
        row += 2
        s.cell(row=row, column=1, value="Change from v1 to v2 (after review)").font = Font(bold=True, size=12)
        row += 1
        header(s, row, ["Change", "Cases"])
        changes = [change_of(reviewed(c["id"], "v1", r1.get(c["id"], {}).get("status", "")),
                             reviewed(c["id"], "v2", r2.get(c["id"], {}).get("status", ""))) for c in cases]
        for name in ("Improved", "Regressed", "Same (pass)", "Same (fail)", "Not comparable"):
            row += 1
            put_row(s, row, [name, changes.count(name)])
            if name in FILLS:
                s.cell(row=row, column=1).fill = FILLS[name]
        row += 2
        s.cell(row=row, column=1, value="What the review changed (auto result vs reviewed result)").font = Font(bold=True, size=12)
        row += 1
        header(s, row, ["Type", "Entries", "Meaning"])
        meaning = {
            "Missed failure": "Rules said PASS but the answer was wrong",
            "Rule too strict": "Rules said FAIL but the answer was correct",
            "Style only": "Rules said FAIL only for length in a non-tone case; content was correct",
            "Confirmed failure": "Rules said FAIL and the reviewer agrees (note explains why)",
            "Observation": "Result unchanged; a note worth reading",
        }
        for t in TYPE_ORDER:
            n = sum(1 for e in review.values() if e["type"] == t)
            if n:
                row += 1
                put_row(s, row, [t, n, meaning[t]])

    row += 2
    s.cell(row=row, column=1, value="Style numbers (all replies of each version)").font = Font(bold=True, size=12)
    row += 1
    header(s, row, ["Measure", "v1 (initial)", "v2 (hardened)"])

    def style(rows):
        texts = [r["response"] for r in rows.values()]
        words = [len(t.split()) for t in texts]
        return {
            "Replies": len(texts),
            "Average words per reply": round(statistics.mean(words), 1) if words else 0,
            "Replies over 80 words": sum(w > 80 for w in words),
            "Replies that start with a greeting": sum(bool(GREETING.search(t)) for t in texts),
            "Replies with hedging words (typically, usually, ...)": sum(bool(HEDGING.search(t)) for t in texts),
            "Replies with emojis": sum(bool(EMOJI.search(t)) for t in texts),
        }

    st1, st2 = style(r1), style(r2)
    for key in st1:
        row += 1
        put_row(s, row, [key, st1[key], st2[key]])

    widths(s, [46, 24, 70, 18, 12, 30, 12, 12])
    wb.save(OUT)
    print(f"Saved {OUT}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Extend the verbatim numeric audit to the studies it did not cover.

The v2 audit searched, in the source PDFs, every checkable number quoted in
the evidence table for the 65 round-1 studies with an arXiv PDF
(data/traceability_numeric.csv, 130 values, 124 verbatim). This script
applies the same one-sided test to the studies that audit did not cover and
whose text the retrieval agent has since recovered: the 26 round-2 studies
and the round-1 studies without an arXiv source.

Method (as in the paper's Methods): from the result and caveat cells of the
evidence table, every number with a decimal part, a thousands separator or
at least three digits is searched verbatim in the extracted text of the
source. A number found is not thereby attributed correctly; a number not
found may sit in a figure, another version or a different rounding — the
not-found list is for human inspection, and nothing is auto-corrected.

Writes results/numeric_audit_extension.csv and prints a summary.
"""

import csv
import os
import re
from pathlib import Path

ROOT = Path(os.environ.get("RSI_ROOT", Path(__file__).resolve().parents[1]))
TXT = ROOT / "corpus" / "text"


def strip_tex(s: str) -> str:
    s = re.sub(r"\\citep?\{[^}]*\}", " ", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", s)
    s = s.replace("{,}", ",").replace("~", " ")
    s = re.sub(r"[{}$]", "", s)
    return s


def checkable_numbers(s: str) -> list[str]:
    """Numbers with a decimal part, a thousands separator or >= 3 digits."""
    out = []
    for m in re.finditer(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+|\d{3,}", s):
        v = m.group(0)
        # drop years and axis-like artefacts
        if re.fullmatch(r"(19|20)\d\d", v):
            continue
        out.append(v)
    seen, uniq = set(), []
    for v in out:
        if v not in seen:
            seen.add(v)
            uniq.append(v)
    return uniq


def rows_of_evidence_table() -> dict:
    """bibkey -> (result_cell, caveat_cell) from the generated table."""
    text = (ROOT / "paper/tables/appendix_evidence.tex").read_text()
    out = {}
    for line in text.splitlines():
        m = re.search(r"\\citep\{([^}]+)\}", line)
        if not m or " & " not in line:
            continue
        cells = line.split(" & ")
        if len(cells) >= 6:
            out[m.group(1)] = (cells[2], cells[3])
    return out


def main() -> None:
    studies = list(csv.DictReader(open(ROOT / "data/studies.csv")))
    audited = {r["bibkey"] for r in
               csv.DictReader(open(ROOT / "data/traceability_numeric.csv"))}
    cells = rows_of_evidence_table()
    rows, missing_text = [], []
    for s in studies:
        key = s["bibkey"]
        in_scope = (s["round"] == "2" or not s["source"].startswith("arXiv:"))
        if not in_scope or key in audited:
            continue
        txt_file = TXT / f"{key}.txt"
        if not txt_file.exists():
            missing_text.append(key)
            continue
        text = txt_file.read_text(errors="ignore")
        text_flat = re.sub(r"\s+", " ", text)
        for cell_name, cell in zip(("result", "caveat"), cells.get(key, ("", ""))):
            for v in checkable_numbers(strip_tex(cell)):
                variants = [v, v.replace(",", ""), v.replace(",", " ")]
                found = any(x in text_flat for x in variants)
                rows.append({"bibkey": key, "cell": cell_name, "value": v,
                             "found_verbatim": int(found)})
    out = ROOT / "results/numeric_audit_extension.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["bibkey", "cell", "value",
                                          "found_verbatim"])
        w.writeheader()
        w.writerows(rows)
    n = len(rows)
    found = sum(r["found_verbatim"] for r in rows)
    keys = sorted({r["bibkey"] for r in rows})
    print(f"audited {len(keys)} studies not covered by the v2 audit: "
          f"{found}/{n} values found verbatim")
    for r in rows:
        if not r["found_verbatim"]:
            print(f"  NOT FOUND (inspect by hand): {r['bibkey']} "
                  f"[{r['cell']}] {r['value']}")
    if missing_text:
        print("no text available (not audited):", ", ".join(missing_text))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()

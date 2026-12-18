"""Append the round-2 references and add the published-version notes found by the publication audit.

Run once from the project root:  python3 tools/update_bib.py
"""
import csv
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
bib = (root / "refs.bib").read_text()
assert "surina2026waiting" not in bib, "already updated"

SPECIAL = {
    "kazdan2024collapse": "Conference version: ICML 2025; an earlier version appeared at a NeurIPS 2024 workshop.",
    "luo2023forgetting": r"Journal version: \emph{IEEE Transactions on Audio, Speech and Language Processing} 33:3776--3786, 2025, \href{https://doi.org/10.1109/taslpro.2025.3606231}{doi:10.1109/taslpro.2025.3606231}.",
    "kalai2025hallucinate": r"Journal version, under the title ``Evaluating large language models for accuracy incentivizes hallucinations'': \emph{Nature} 653:1047--1051, 2026, \href{https://doi.org/10.1038/s41586-026-10549-w}{doi:10.1038/s41586-026-10549-w}.",
    "thompson2020limits": "Version 2 (2022) is the one used here. A version appeared at the Ninth Workshop on Computing within Limits, 2023.",
}
notes = dict(SPECIAL)
for r in csv.DictReader(open(root / "data_v2" / "publication_audit.csv")):
    k = r["bibkey"]
    if r["round"] == "1" and r["route"].startswith("OpenAlex") and r["venue_found"] != "arXiv only" and k not in notes:
        notes[k] = "Conference version: %s." % r["venue_found"]

done = []
for key, note in notes.items():
    m = re.search(r"@\w+\{%s,\n(.*?)\n\}\n" % re.escape(key), bib, flags=re.S)
    assert m, key
    body = m.group(1)
    old = re.search(r"\n  note = \{(.*)\},", "\n" + body)
    if old and key in SPECIAL:
        new_body = body.replace("  note = {%s}," % old.group(1), "  note = {%s}," % note)
    elif old:
        new_body = body.replace("  note = {%s}," % old.group(1), "  note = {%s %s}," % (old.group(1), note))
    else:
        new_body = body + "\n  note = {%s}," % note
    assert new_body != body, key
    bib = bib.replace(m.group(0), m.group(0).replace(body, new_body))
    done.append(key)

bib = bib.rstrip("\n") + "\n\n% ---- references added in version 2\n" + (root / "data_v2" / "refs_additions.bib").read_text()
(root / "refs.bib").write_text(bib)
print("notes added or changed:", len(done), sorted(done))
print("entries:", len(re.findall(r"^@", bib, flags=re.M)))

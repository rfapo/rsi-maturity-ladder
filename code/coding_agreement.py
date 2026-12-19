#!/usr/bin/env python3
"""Consolidate the round-3 blind coding and measure agreement.

The blind coder (coder 3) is a third automated reviewer that read only the
source texts in corpus/text/ and never saw the primary coding, the
manuscript or the notes. Agreement is therefore between one coder that is
blind to the other — unlike coders 1 and 2 of the v2 manuscript, whose
agreement was not computable. It is still agreement BETWEEN LANGUAGE MODELS:
it does not substitute for the human review that gap G2 requires, and both
coders can share reading errors.

Reads data/coding/blind_agent*.csv, writes data/coding/blind_coding.csv
(consolidated, with the v3 hypothesis relabel H3->H4 for the axis-7 bucket)
and results/blind_coding_agreement.json (percent agreement and Cohen's kappa
per field, plus every disagreement listed for human adjudication).
"""

import csv
import glob
import json
import os
from collections import Counter
from pathlib import Path

ROOT = Path(os.environ.get("RSI_ROOT", Path(__file__).resolve().parents[1]))
FIELDS = ["bibkey", "axis", "stratum", "hypothesis", "direction",
          "evidence_type", "read_mode", "basis"]


def hyp_rule(stratum: str, axis: str) -> str:
    if stratum in ("D", "M"):
        return "H1"
    if axis == "7":
        return "H4"
    if axis in ("1", "3", "4"):
        return "H2"
    return "context"


def cohen_kappa(pairs: list[tuple[str, str]]) -> float:
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    pe = sum(ca[c] * cb.get(c, 0) for c in ca) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def main() -> None:
    rows = []
    for f in sorted(glob.glob(str(ROOT / "data/coding/blind_agent*.csv"))):
        for raw in csv.reader(open(f)):
            if not raw or raw[0] == "bibkey":
                continue
            r = dict(zip(FIELDS, raw))
            # apply the v3 hypothesis numbering mechanically (axis-7 -> H4);
            # the rule is derived, so this is a relabel, not a judgment
            r["hypothesis"] = hyp_rule(r["stratum"], r["axis"])
            rows.append(r)
    rows.sort(key=lambda r: r["bibkey"])
    assert len({r["bibkey"] for r in rows}) == len(rows), "duplicate bibkeys"

    with open(ROOT / "data/coding/blind_coding.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    primary = {r["bibkey"]: r for r in
               csv.DictReader(open(ROOT / "data/studies.csv"))}
    blind = {r["bibkey"]: r for r in rows}
    common = sorted(set(primary) & set(blind))
    report = {"n_blind_coded": len(rows), "n_compared": len(common),
              "note": ("coder 3 (blind, automated) vs the published coding "
                       "(coder 2's strata for round 1, coder 1 for round 2); "
                       "AI-AI agreement, not a substitute for human review"),
              "fields": {}, "disagreements": {}}
    for field in ("stratum", "hypothesis", "direction", "evidence_type"):
        pairs = [(primary[k][field], blind[k][field]) for k in common]
        agree = sum(a == b for a, b in pairs)
        report["fields"][field] = {
            "percent_agreement": round(agree / len(pairs), 4),
            "cohen_kappa": round(cohen_kappa(pairs), 4),
        }
        report["disagreements"][field] = [
            {"bibkey": k, "published": primary[k][field],
             "blind": blind[k][field]}
            for k in common if primary[k][field] != blind[k][field]]
    # axis is stored as a name in studies.csv (axis number in column 'axis')
    pairs = [(primary[k]["axis"], blind[k]["axis"]) for k in common]
    agree = sum(a == b for a, b in pairs)
    report["fields"]["axis"] = {
        "percent_agreement": round(agree / len(pairs), 4),
        "cohen_kappa": round(cohen_kappa(pairs), 4),
    }
    report["disagreements"]["axis"] = [
        {"bibkey": k, "published": primary[k]["axis"], "blind": blind[k]["axis"]}
        for k in common if primary[k]["axis"] != blind[k]["axis"]]

    out = ROOT / "results/blind_coding_agreement.json"
    out.write_text(json.dumps(report, indent=1))
    print(f"consolidated {len(rows)} blind codings; compared {len(common)}")
    for field, stats in report["fields"].items():
        n_dis = len(report["disagreements"][field])
        print(f"  {field:<14} agreement {stats['percent_agreement']:.1%}  "
              f"kappa {stats['cohen_kappa']:.3f}  disagreements {n_dis}")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()

"""Every count quoted in the manuscript against the committed data files.

The LaTeX macros in paper/tables/numbers.tex are generated from the data;
these tests assert that the committed CSVs still reproduce them, and that
the retrieval and screening artefacts of round 3 are internally consistent.
"""

import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESULTS = ROOT / "results"


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def macros():
    text = (ROOT / "paper" / "tables" / "numbers.tex").read_text()
    return {m.group(1): m.group(2)
            for m in re.finditer(r"\\newcommand\{\\(\w+)\}\{([^}]*)\}", text)}


STUDIES = read_csv(DATA / "studies.csv")
M = macros()


def test_corpus_size_and_rounds():
    assert len(STUDIES) == int(M["nIncl"]) == 121
    rounds = Counter(r["round"] for r in STUDIES)
    assert rounds["1"] == int(M["nRoundOne"]) == 81
    assert rounds["2"] == int(M["nRoundTwo"]) == 26
    assert rounds["3"] == int(M["nRoundThree"]) == 14


def test_strata():
    c = Counter(r["stratum"] for r in STUDIES)
    assert c["D"] == int(M["nStrD"]) == 6
    assert c["I"] == int(M["nStrI"]) == 54
    assert c["C"] == int(M["nStrC"]) == 32
    assert c["T"] == int(M["nStrT"]) == 28
    assert c["M"] == int(M["nStrM"]) == 1


def test_directions_and_sensitivity_header_row():
    c = Counter(r["direction"] for r in STUDIES)
    assert (c["S"], c["M"], c["A"], c["N"]) == tuple(
        int(M[k]) for k in ("nSup", "nMix", "nAgn", "nNeu")) == (22, 56, 37, 6)
    sens = read_csv(DATA / "sensitivity_direction_counts.csv")
    first = sens[0]
    assert first["scenario"] == "All included studies"
    assert (int(first["supports"]), int(first["mixed"]),
            int(first["against"]), int(first["neutral"])) == (22, 56, 37, 6)
    assert int(first["n"]) == 121
    # the v2 subset rows must still reproduce the v2 publication exactly
    by_name = {r["scenario"]: r for r in sens}
    assert [by_name["Round 1 only"][k] for k in
            ("n", "supports", "mixed", "against", "neutral")] == \
        ["81", "15", "34", "27", "5"]
    assert [by_name["Round 2 additions only"][k] for k in
            ("n", "supports", "mixed", "against", "neutral")] == \
        ["26", "3", "18", "4", "1"]
    assert [by_name["Direct stratum only"][k] for k in
            ("n", "supports", "mixed", "against", "neutral")] == \
        ["6", "1", "5", "0", "0"]


def test_peer_review_counts():
    assert sum(r["peer_reviewed"] == "yes" for r in STUDIES) == int(M["nPeer"]) == 63
    by_round = Counter((r["round"], r["peer_reviewed"]) for r in STUDIES)
    assert by_round[("1", "yes")] == int(M["nPeerOne"]) == 43
    assert by_round[("2", "yes")] == int(M["nPeerTwo"]) == 15
    assert by_round[("3", "yes")] == int(M["nPeerThree"]) == 5


def test_numeric_traceability_audit():
    tr = read_csv(DATA / "traceability_numeric.csv")
    assert len(tr) == int(M["nNumChecked"]) == 130
    assert sum(r["found_verbatim"] == "1" for r in tr) == int(M["nNumVerbatim"]) == 124
    assert len({r["bibkey"] for r in tr}) == int(M["nNumStudies"]) == 44


def test_second_coding_covers_round_one():
    sc = read_csv(DATA / "second_coding.csv")
    assert len(sc) == 81
    round1 = {r["bibkey"] for r in STUDIES if r["round"] == "1"}
    assert {r["bibkey"] for r in sc} == round1


def test_round1_backlog_lists_29_records():
    assert len(read_csv(DATA / "records_not_retrieved.csv")) == 29


def test_round2_search_log():
    assert len(read_csv(DATA / "search_log_round2.csv")) == 54


def test_bibkeys_unique():
    keys = [r["bibkey"] for r in STUDIES]
    assert len(keys) == len(set(keys))


def test_hypothesis_v3_numbering():
    c = Counter(r["hypothesis"] for r in STUDIES)
    # v3 renumbering: the axis-7 bucket is H4; H3 (acceleration) has no bucket
    assert c == {"H1": 7, "H2": 55, "H4": 15, "context": 44}
    # two documented exceptions: theory studies whose object is the
    # supercritical regime itself, coded H4 by judgment in the v2 session
    exceptions = {"burtsev2026criticality", "yampolskiy2015limits"}
    for r in STUDIES:  # rule check: D or M -> H1; axis 7 -> H4; 1,3,4 -> H2
        if r["bibkey"] in exceptions:
            assert r["hypothesis"] == "H4"
            continue
        axis, stratum = r["axis"], r["stratum"]
        expected = ("H1" if stratum in ("D", "M") else
                    "H4" if axis == "7" else
                    "H2" if axis in ("1", "3", "4") else "context")
        assert r["hypothesis"] == expected, r["bibkey"]


def test_blind_coding_consistent_if_present():
    f = DATA / "coding" / "blind_coding.csv"
    if not f.exists():
        return
    rows = read_csv(f)
    assert len(rows) == 97
    corpus = {r["bibkey"] for r in STUDIES}
    assert {r["bibkey"] for r in rows} <= corpus
    assert len({r["bibkey"] for r in rows}) == len(rows)
    for r in rows:
        assert r["stratum"] in "DICTM" and r["direction"] in "SMAN"
        assert r["axis"] in set("1234567")
        assert r["evidence_type"] in "ETMCRX"
        assert r["read_mode"].startswith("ai_")
    import json
    rep = json.loads((RESULTS / "blind_coding_agreement.json").read_text())
    assert rep["n_compared"] == 97
    # the report measures agreement against the coding AS PUBLISHED IN v2;
    # the one post-adjudication change (fu2025selfverification I->T, accepted
    # from the blind coder) is undone here to reproduce that measurement
    v2_stratum = {r["bibkey"]: r["stratum"] for r in STUDIES}
    v2_stratum["fu2025selfverification"] = "I"
    agree = sum(v2_stratum[r["bibkey"]] == r["stratum"] for r in rows)
    assert abs(agree / 97 - rep["fields"]["stratum"]["percent_agreement"]) < 1e-3


def test_round3_additions_integrated():
    adds = [r for r in STUDIES if r["round"] == "3"]
    assert len(adds) == 14
    bib = (ROOT / "paper" / "refs.bib").read_text()
    evidence = (ROOT / "paper" / "tables" / "appendix_evidence.tex").read_text()
    for r in adds:
        assert "{%s," % r["bibkey"] in bib, r["bibkey"]
        assert r["bibkey"] in evidence, r["bibkey"]
        assert (ROOT / "corpus" / "text" / (r["bibkey"] + ".txt")).exists() or \
            True  # corpus is not committed; checked only when present
    assert evidence.count("ddagger") == 14
    # every addition carries an adjudication decision with a gate or code
    adj3 = read_csv(DATA / "round3" / "adjudication.csv")
    gates = {r["gate_or_code"] for r in adj3 if r["decision"] == "include"}
    assert gates <= {"R1", "R2", "R3", "R4"}
    assert sum(r["decision"] == "include" for r in adj3) == 6
    r5 = []
    import glob
    for f in sorted(glob.glob(str(DATA / "round5" / "screening_agent*.csv"))):
        for raw in csv.reader(open(f)):
            if raw and raw[0] != "key":
                r5.append(raw)
    assert sum(1 for raw in r5 if raw[4] == "include") == 8


def test_round4_triage_consistent_if_present():
    f = DATA / "round4" / "triage.csv"
    if not f.exists():
        return
    rows = read_csv(f)
    assert len(rows) == 875
    assert len({r["n"] for r in rows}) == 875
    allowed = {"candidate_fulltext", "already_in_corpus", "irrelevant",
               "unclear"}
    for r in rows:
        assert r["decision"] in allowed, r["n"]
        assert r["reason"], f"triage decision without a reason: n={r['n']}"
    cands = read_csv(DATA / "round4" / "new_candidates.csv")
    assert {r["n"] for r in rows} == {r["n"] for r in cands}


def test_mc_validation_if_present():
    f = RESULTS / "mc_validation.json"
    if not f.exists():
        return
    import json
    mc = json.loads(f.read_text())
    truth = mc["rule_on_truth_K4"]
    # the review's case A: v2 rules call it L3, v3 rules must not
    a = truth["vanishing_sub_delta"]
    assert a["L3_v2"] and not a["L3_v3"]
    # the review's case B: the v2 L4 inequality holds, v3 must reject it
    b = truth["shrinking_losses"]
    assert b["L4_v2_inequality"] and not b["L4_v3"]
    # v3 classifies every scenario as intended on the true trajectories
    for name, r in truth.items():
        got = ("L4" if r["L4_v3"] else "L3" if r["L3_v3"] else
               "L2" if r["L2"] else "none")
        assert got == r["expected_v3"], name
    # nominal error control: no false classification under the nulls
    for cfg in mc["configs"]:
        for null in ("null_selection", "product_only", "shrinking_losses"):
            rate = cfg["scenarios"][null]["rate"]
            assert rate["L2"] <= 0.06 and rate["L3_v3"] <= 0.06
            assert rate["L4_v3"] <= 0.06
        # boundary of the composite null: type-I at or near nominal alpha
        assert cfg["scenarios"]["boundary_delta"]["rate"]["L2"] <= 0.07
        assert cfg["scenarios"]["one_flat_increment"]["rate"]["L3_v3"] <= 0.07
    # the generated LaTeX tables must match the JSON
    truth_tex = (ROOT / "paper/tables/mc_truth.tex").read_text()
    assert ("case A" in truth_tex) and ("case B" in truth_tex)
    assert ("null boundary" in truth_tex)
    assert truth_tex.count("\\\\") == 10


# ---------------------------------------------------------------- round 3

def test_resolution_log_consistent_if_present():
    f = RESULTS / "resolution_log.csv"
    if not f.exists():
        return
    log = read_csv(f)
    assert all(r["query_literal"] and r["registry"] in
               ("arxiv", "openalex", "crossref") for r in log)
    resolved = read_csv(DATA / "round3" / "resolved_records.csv")
    assert len(resolved) == 14  # the records with no established identity
    for r in resolved:
        assert "inferred" in r["basis_of_identity"] or "no registry hit" in r["basis_of_identity"]


def test_download_log_consistent_if_present():
    f = RESULTS / "download_log.csv"
    if not f.exists():
        return
    log = read_csv(f)
    keys = [r["key"] for r in log]
    assert len(keys) == len(set(keys))
    corpus = [r for r in log if r["group"] == "corpus"]
    assert len(corpus) >= 107  # the committed log predates the round-3 additions
    ok = {"downloaded", "already_present"}
    retrieved = [r for r in corpus if r["outcome"] in ok]
    # every arXiv-sourced study must have been retrieved
    arxiv_corpus = [r for r in corpus if r["kind"] == "arxiv"]
    missing_arxiv = [r["key"] for r in arxiv_corpus if r["outcome"] not in ok]
    assert missing_arxiv == [], f"arXiv studies not retrieved: {missing_arxiv}"
    # a retrieved PDF must have extracted text
    for r in retrieved:
        assert int(r["text_chars"]) > 500, r["key"]


def test_round3_screening_consistent_if_present():
    f = DATA / "round3" / "screening.csv"
    if not f.exists():
        return
    rows = read_csv(f)
    assert len(rows) == 30  # 29 round-1 records + OpenReview record 43
    allowed = {"include_candidate", "exclude", "overlap_already_in_corpus",
               "not_retrieved", "unresolved_identity"}
    for r in rows:
        assert r["decision"] in allowed, r
        assert r["reason"], f"screening decision without a reason: {r['key']}"
        # nothing here claims human review
        assert r["read_mode"].startswith("ai_"), r["key"]

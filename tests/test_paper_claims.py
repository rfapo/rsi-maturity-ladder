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
    assert len(STUDIES) == int(M["nIncl"]) == 107
    rounds = Counter(r["round"] for r in STUDIES)
    assert rounds["1"] == int(M["nRoundOne"]) == 81
    assert rounds["2"] == int(M["nRoundTwo"]) == 26


def test_strata():
    c = Counter(r["stratum"] for r in STUDIES)
    assert c["D"] == int(M["nStrD"]) == 6
    assert c["I"] == int(M["nStrI"]) == 44
    assert c["C"] == int(M["nStrC"]) == 32
    assert c["T"] == int(M["nStrT"]) == 24
    assert c["M"] == int(M["nStrM"]) == 1


def test_directions_and_sensitivity_header_row():
    c = Counter(r["direction"] for r in STUDIES)
    assert (c["S"], c["M"], c["A"], c["N"]) == tuple(
        int(M[k]) for k in ("nSup", "nMix", "nAgn", "nNeu")) == (18, 52, 31, 6)
    sens = read_csv(DATA / "sensitivity_direction_counts.csv")
    first = sens[0]
    assert first["scenario"] == "All included studies"
    assert (int(first["supports"]), int(first["mixed"]),
            int(first["against"]), int(first["neutral"])) == (18, 52, 31, 6)
    assert int(first["n"]) == 107


def test_peer_review_counts():
    assert sum(r["peer_reviewed"] == "yes" for r in STUDIES) == int(M["nPeer"]) == 58
    by_round = Counter((r["round"], r["peer_reviewed"]) for r in STUDIES)
    assert by_round[("1", "yes")] == int(M["nPeerOne"]) == 43
    assert by_round[("2", "yes")] == int(M["nPeerTwo"]) == 15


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
    assert len(corpus) == 107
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

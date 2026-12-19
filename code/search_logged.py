#!/usr/bin/env python3
"""Round-4 logged search (gap G1) with a coverage audit of the corpus.

The round-1 search of the paper was never logged and cannot be reproduced.
This script runs a fresh search with LITERAL query strings, one or two per
evidence axis, against four registries with public APIs (arXiv API,
OpenAlex, Crossref, DBLP; Semantic Scholar is attempted and skipped politely
if rate-limited), logs every returned record verbatim with base, date and
rank, deduplicates by arXiv id / DOI / normalized title, and audits the
yield against the review's corpus:

  in_corpus          already one of the 107 included studies
  round3_screened    one of the round-3 screened records
  known_excluded     listed in records_excluded.csv or records_not_retrieved.csv
  new_candidate      none of the above -- a record for future screening

Writes results/search_round4_log.csv (the full log) and
results/search_round4_coverage.json (counts per query/base and the list of
new candidates). The search does not change the corpus: screening of new
candidates follows the protocol in data/round3/SCREENING_PROTOCOL.md and
human adjudication.

Caveats, stated once and logged in the JSON: result counts are capped per
query (top 25 per base), registry rankings are not stable over time, ACL
Anthology has no public search API (DBLP covers its venues), and no
subscription database is searched.
"""

import csv
import json
import os
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from download_corpus import (arxiv_api_search, openalex_search,  # noqa: E402
                             crossref_search, http_get, now_utc, norm_title,
                             bib_titles)

ROOT = Path(os.environ.get("RSI_ROOT", Path(__file__).resolve().parents[1]))
TOP_N = 25

# literal query strings, one row per (axis, string); arXiv uses its own
# fielded syntax, the other bases receive the plain string
QUERIES = [
    (1, 'all:"recursive self-improvement"', "recursive self-improvement"),
    (1, 'all:"self-improving" AND all:"agent"', "self-improving agent"),
    (2, 'all:"AI research" AND all:"agent" AND all:"benchmark"',
     "AI research agent benchmark evaluation"),
    (2, 'all:"automating" AND all:"machine learning research"',
     "automating machine learning research"),
    (3, 'all:"model collapse" AND all:"synthetic data"',
     "model collapse recursive training synthetic data"),
    (3, 'all:"self-training" AND all:"language model" AND all:"iterative"',
     "iterative self-training language model"),
    (4, 'all:"reward hacking"', "reward hacking language models"),
    (4, 'all:"self-correction" AND all:"large language models"',
     "self-correction large language models"),
    (5, 'all:"limitations" AND all:"large language models" AND all:"reasoning"',
     "limitations of large language models reasoning"),
    (6, 'all:"self-reference" AND all:"self-improving"',
     "formal limits self-reference self-improving AI"),
    (6, 'all:"Godel machine"', "Godel machine self-modifying"),
    (7, 'all:"returns to" AND all:"software R\\&D"',
     "returns to software R&D research productivity"),
    (7, 'all:"intelligence explosion"', "intelligence explosion economics"),
]


def dblp_search(query: str, max_results: int = TOP_N) -> list[dict]:
    url = ("https://dblp.org/search/publ/api?format=json&h="
           f"{max_results}&q=" + urllib.parse.quote(query))
    status, body = http_get(url)
    if status != 200:
        return []
    hits = (json.loads(body).get("result", {}).get("hits", {}).get("hit")
            or [])
    out = []
    for h in hits:
        info = h.get("info", {})
        authors = info.get("authors", {}).get("author", [])
        if isinstance(authors, dict):
            authors = [authors]
        first = authors[0].get("text", "") if authors else ""
        out.append({"registry": "dblp", "id": info.get("doi", "") or
                    info.get("key", ""), "doi": info.get("doi", ""),
                    "title": info.get("title", ""), "first_author": first,
                    "published": str(info.get("year", ""))})
    return out


def s2_search(query: str, max_results: int = TOP_N) -> list[dict]:
    url = ("https://api.semanticscholar.org/graph/v1/paper/search?"
           f"limit={max_results}&fields=title,year,externalIds,authors&query="
           + urllib.parse.quote(query))
    status, body = http_get(url, retries=1)
    if status != 200:
        return []
    out = []
    for p in json.loads(body).get("data", []):
        ext = p.get("externalIds") or {}
        authors = p.get("authors") or []
        out.append({"registry": "semanticscholar",
                    "id": ext.get("ArXiv", "") or ext.get("DOI", "") or
                    str(p.get("paperId", "")),
                    "doi": ext.get("DOI", ""), "arxiv": ext.get("ArXiv", ""),
                    "title": p.get("title", ""),
                    "first_author": authors[0]["name"] if authors else "",
                    "published": str(p.get("year", ""))})
    return out


# ----------------------------------------------------------- corpus index

def corpus_index() -> dict:
    """Maps for the coverage audit: arXiv ids, DOIs, normalized titles."""
    idx = {"arxiv": {}, "doi": {}, "title": {}}
    titles = bib_titles()
    for r in csv.DictReader(open(ROOT / "data/studies.csv")):
        key = r["bibkey"]
        src = r["source"]
        if src.startswith("arXiv:"):
            idx["arxiv"][src[6:].split("v")[0]] = ("in_corpus", key)
        if src.startswith("doi:"):
            idx["doi"][src[4:].lower()] = ("in_corpus", key)
        if key in titles:
            idx["title"][norm_title(titles[key])] = ("in_corpus", key)
    for r in csv.DictReader(open(ROOT / "data/round3/screening.csv")):
        if r["id"].strip():
            aid = r["id"].replace("arXiv:", "").split("v")[0]
            bucket = "doi" if aid.startswith("10.") else "arxiv"
            idx[bucket].setdefault(aid.lower() if bucket == "doi" else aid,
                                   ("round3_screened", r["key"]))
        if r["title"].strip():
            idx["title"].setdefault(norm_title(r["title"]),
                                    ("round3_screened", r["key"]))
    for fname in ("records_excluded.csv", "records_not_retrieved.csv"):
        for r in csv.DictReader(open(ROOT / "data" / fname)):
            rec = (r.get("record") or r.get("record_as_listed_in_round_1")
                   or "")
            ident = r.get("identifier", "") or r.get("probable_identity", "")
            for m in [ident]:
                if "arXiv:" in m:
                    aid = m.split("arXiv:")[1].split(",")[0].split("v")[0]
                    idx["arxiv"].setdefault(aid.strip(),
                                            ("known_excluded", rec))
    return idx


def classify(hit: dict, idx: dict) -> tuple[str, str]:
    aid = (hit.get("arxiv") or "").split("v")[0]
    if not aid and hit["registry"] == "arxiv":
        aid = hit["id"].split("v")[0]
    if aid and aid in idx["arxiv"]:
        return idx["arxiv"][aid]
    doi = (hit.get("doi") or "").lower()
    if doi.startswith("10.48550/arxiv."):
        a2 = doi.split("arxiv.")[1]
        if a2 in idx["arxiv"]:
            return idx["arxiv"][a2]
    if doi and doi in idx["doi"]:
        return idx["doi"][doi]
    t = norm_title(hit.get("title", ""))
    if t and t in idx["title"]:
        return idx["title"][t]
    return ("new_candidate", "")


def main() -> None:
    idx = corpus_index()
    log_rows, seen, candidates = [], {}, []
    bases = [("arxiv", lambda s: arxiv_api_search(s, TOP_N), 0),
             ("openalex", lambda s: openalex_search(s, TOP_N), 1),
             ("crossref", lambda s: crossref_search(s, TOP_N), 2),
             ("dblp", dblp_search, 1),
             ("semanticscholar", s2_search, 2)]
    for axis, arxiv_q, plain_q in QUERIES:
        for base, fn, idx_q in bases:
            qs = arxiv_q if base == "arxiv" else plain_q
            hits = fn(qs)
            time.sleep(1.0 if base != "arxiv" else 0.0)
            for rank, h in enumerate(hits, 1):
                status, match = classify(h, idx)
                uid = (h.get("arxiv") or h.get("doi") or
                       norm_title(h.get("title", "")) or h.get("id", ""))
                log_rows.append({
                    "axis": axis, "base": base, "query_literal": qs,
                    "date_utc": now_utc(), "rank": rank,
                    "hit_id": h.get("id", ""), "hit_title": h.get("title", ""),
                    "hit_first_author": h.get("first_author", ""),
                    "hit_year": h.get("published", ""),
                    "status": status, "match": match,
                    "duplicate_of_earlier_hit": "yes" if uid in seen else "no",
                })
                if uid not in seen:
                    seen[uid] = status
                    if status == "new_candidate":
                        candidates.append({
                            "axis": axis, "first_seen_base": base,
                            "query_literal": qs, "id": h.get("id", ""),
                            "title": h.get("title", ""),
                            "first_author": h.get("first_author", ""),
                            "year": h.get("published", "")})
            print(f"[axis {axis}] {base}: {len(hits)} hits "
                  f"for {qs[:60]!r}")

    (ROOT / "results").mkdir(exist_ok=True)
    with open(ROOT / "results/search_round4_log.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log_rows[0].keys()))
        w.writeheader()
        w.writerows(log_rows)

    from collections import Counter
    unique_status = Counter(seen.values())
    coverage = {
        "date_utc": now_utc(), "queries": len(QUERIES),
        "bases": [b for b, _, _ in bases], "top_n_per_query_per_base": TOP_N,
        "log_rows": len(log_rows), "unique_records": len(seen),
        "unique_by_status": dict(unique_status),
        "caveats": ["results capped at top 25 per query per base",
                    "registry rankings not stable over time",
                    "no subscription database searched",
                    "ACL Anthology has no search API; DBLP covers its venues"],
        "new_candidates": candidates,
    }
    (ROOT / "results/search_round4_coverage.json").write_text(
        json.dumps(coverage, indent=1))
    print(f"\n{len(log_rows)} log rows; {len(seen)} unique records: "
          f"{dict(unique_status)}")
    print(f"wrote results/search_round4_log.csv and "
          f"results/search_round4_coverage.json "
          f"({len(candidates)} new candidates)")


if __name__ == "__main__":
    main()

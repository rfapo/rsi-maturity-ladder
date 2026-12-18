#!/usr/bin/env python3
"""Corpus retrieval agent for the RSI evidence review.

Downloads every retrievable document of the review corpus and of the
round-1 records that were never opened, extracts their text, and logs
every request so the retrieval itself is auditable.

Subcommands
-----------
  resolve    Resolve records without an established identity against the
             arXiv API, OpenAlex and Crossref, using the literal queries in
             data/round3/resolution_queries.csv.
             Writes results/resolution_log.csv and data/round3/resolved_records.csv.
  download   Download every document in the manifest (107 corpus studies +
             29 never-opened round-1 records + OpenReview record 43),
             extract text with pdftotext, and write results/download_log.csv.
  status     Summarise corpus coverage into results/corpus_status.json.

Design rules (from skill/references/*.md):
  * every query is logged literally, with base, date and hit counts;
  * an identity inferred from a registry search is recorded as inferred,
    never as verified against the round-1 screen;
  * no scraping of publisher paywalls: only arXiv, OpenAlex-listed OA
    locations, ACL Anthology and OpenReview;
  * "web" sources without a stored URL are logged as manual_required.
"""

import csv
import hashlib
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("RSI_ROOT", Path(__file__).resolve().parents[1]))
DATA = ROOT / "data"
R3 = DATA / "round3"
RESULTS = ROOT / "results"
PDF_DIR = ROOT / "corpus" / "pdf"
TXT_DIR = ROOT / "corpus" / "text"

UA = "rsi-corpus-agent/1.0 (academic literature retrieval; +https://github.com/rfapo/rsi-maturity-ladder)"
ARXIV_DELAY_S = 3.0  # arXiv API terms of use: no more than 1 request / 3 s
_last_arxiv_call = [0.0]


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def http_get(url: str, timeout: int = 60, retries: int = 2) -> tuple[int, bytes]:
    """GET with UA header; returns (status, body). Status 0 = network error."""
    if "arxiv.org" in url:
        wait = ARXIV_DELAY_S - (time.time() - _last_arxiv_call[0])
        if wait > 0:
            time.sleep(wait)
        _last_arxiv_call[0] = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < retries:
                time.sleep(10 * (attempt + 1))
                continue
            return e.code, b""
        except Exception:
            if attempt < retries:
                time.sleep(5)
                continue
            return 0, b""
    return 0, b""


# ---------------------------------------------------------------- registries

def arxiv_api_search(query: str, max_results: int = 5) -> list[dict]:
    url = ("https://export.arxiv.org/api/query?search_query="
           + urllib.parse.quote(query)
           + f"&start=0&max_results={max_results}")
    status, body = http_get(url)
    if status != 200:
        return []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for entry in ET.fromstring(body).findall("a:entry", ns):
        arxid = entry.findtext("a:id", "", ns).rsplit("/abs/", 1)[-1]
        out.append({
            "registry": "arxiv",
            "id": arxid,
            "title": re.sub(r"\s+", " ", entry.findtext("a:title", "", ns)).strip(),
            "first_author": entry.findtext("a:author/a:name", "", ns),
            "published": entry.findtext("a:published", "", ns)[:10],
        })
    return out


def openalex_search(query: str, max_results: int = 5) -> list[dict]:
    url = ("https://api.openalex.org/works?search=" + urllib.parse.quote(query)
           + f"&per-page={max_results}&select=id,doi,title,publication_year,authorships,primary_location,best_oa_location")
    status, body = http_get(url)
    if status != 200:
        return []
    out = []
    for w in json.loads(body).get("results", []):
        auth = (w.get("authorships") or [{}])[0].get("author", {}).get("display_name", "")
        oa = (w.get("best_oa_location") or {}) or {}
        out.append({
            "registry": "openalex",
            "id": (w.get("id") or "").rsplit("/", 1)[-1],
            "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
            "title": w.get("title") or "",
            "first_author": auth,
            "published": str(w.get("publication_year") or ""),
            "oa_pdf_url": oa.get("pdf_url") or "",
            "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or "",
        })
    return out


def crossref_search(query: str, max_results: int = 5) -> list[dict]:
    url = ("https://api.crossref.org/works?query.bibliographic="
           + urllib.parse.quote(query) + f"&rows={max_results}")
    status, body = http_get(url)
    if status != 200:
        return []
    out = []
    for it in json.loads(body).get("message", {}).get("items", []):
        au = (it.get("author") or [{}])[0]
        year = ""
        for k in ("published-print", "published-online", "issued"):
            dp = (it.get(k) or {}).get("date-parts")
            if dp and dp[0] and dp[0][0]:
                year = str(dp[0][0])
                break
        out.append({
            "registry": "crossref",
            "id": it.get("DOI", ""),
            "doi": it.get("DOI", ""),
            "title": (it.get("title") or [""])[0],
            "first_author": (au.get("family", "") + (", " + au.get("given", "") if au.get("given") else "")),
            "published": year,
            "venue": (it.get("container-title") or [""])[0],
        })
    return out


def openalex_oa_pdf_for_doi(doi: str) -> str:
    url = ("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi)
           + "?select=best_oa_location,open_access")
    status, body = http_get(url)
    if status != 200:
        return ""
    w = json.loads(body)
    loc = w.get("best_oa_location") or {}
    return loc.get("pdf_url") or loc.get("landing_page_url") or ""


# ---------------------------------------------------------------- manifest

def slug(record: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", record.lower()).strip("_")
    return "r1_" + s


def load_manifest() -> list[dict]:
    """One row per document to retrieve: corpus studies, never-opened
    round-1 records, and OpenReview record 43 of the round-2 search."""
    items = []

    for r in csv.DictReader(open(DATA / "studies.csv")):
        src = r["source"].strip()
        item = {"key": r["bibkey"], "group": "corpus", "source": src,
                "kind": "", "id": "", "url": ""}
        m = re.match(r"arXiv:(\S+)", src)
        if m:
            item.update(kind="arxiv", id=m.group(1),
                        url=f"https://export.arxiv.org/pdf/{m.group(1)}")
        elif src.startswith("doi:"):
            item.update(kind="doi", id=src[4:])
        elif src.startswith("ACL Anthology"):
            acl = src.split()[-1]
            item.update(kind="acl", id=acl,
                        url=f"https://aclanthology.org/{acl}.pdf")
        elif src == "web" or "proceedings" in src:
            item.update(kind="lookup", id="")  # resolve OA location by title
        items.append(item)

    for r in csv.DictReader(open(DATA / "records_not_retrieved.csv")):
        rec = r["record_as_listed_in_round_1"]
        item = {"key": slug(rec), "group": "round1_not_retrieved",
                "source": rec, "kind": "", "id": "", "url": "",
                "probable_identity": r["probable_identity"]}
        m = re.search(r"arXiv:(\S+?),", r["probable_identity"] or "")
        if m:
            item.update(kind="arxiv", id=m.group(1),
                        url=f"https://export.arxiv.org/pdf/{m.group(1)}")
        else:
            item.update(kind="unresolved")
        items.append(item)

    # resolved identities from the resolve step override "unresolved"
    resolved_file = R3 / "resolved_records.csv"
    if resolved_file.exists():
        resolved = {r["key"]: r for r in csv.DictReader(open(resolved_file))}
        for item in items:
            r = resolved.get(item["key"])
            if r and item.get("kind") == "unresolved" and r.get("pdf_url"):
                item.update(kind=r.get("kind") or "resolved", id=r.get("id") or "",
                            url=r["pdf_url"])

    # record 43 of the round-2 complementary search, never retrieved
    items.append({"key": "r2_record43_openreview", "group": "round2_not_retrieved",
                  "source": "OpenReview EEc4Pn2GSa", "kind": "openreview",
                  "id": "EEc4Pn2GSa",
                  "url": "https://openreview.net/pdf?id=EEc4Pn2GSa"})

    # curated locations (author/publisher sites) for documents that the
    # registries do not resolve to an OA PDF; each row carries its basis
    manual_file = R3 / "manual_locations.csv"
    if manual_file.exists():
        manual = {r["key"]: r for r in csv.DictReader(open(manual_file))}
        for item in items:
            r = manual.get(item["key"])
            if r:
                item.update(kind="manual", url=r["pdf_url"])
                item["basis_manual"] = r.get("basis", "")
    return items


def bib_titles() -> dict:
    """bibkey -> title, from paper/refs.bib (for registry lookups by title)."""
    bib = (ROOT / "paper" / "refs.bib").read_text()
    out = {}
    for m in re.finditer(r"@\w+\{([^,]+),(.*?)\n\}", bib, re.S):
        t = re.search(r"title\s*=\s*\{(.+?)\},?\n", m.group(2), re.S)
        if t:
            out[m.group(1).strip()] = re.sub(r"[{}\s]+", " ", t.group(1)).strip()
    return out


def norm_title(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


# ---------------------------------------------------------------- resolve

def cmd_resolve() -> None:
    qfile = R3 / "resolution_queries.csv"
    if not qfile.exists():
        sys.exit(f"missing {qfile}")
    RESULTS.mkdir(exist_ok=True)
    log_rows, resolved_rows = [], []
    for q in csv.DictReader(open(qfile)):
        key, record = q["key"], q["record"]
        best = None
        for registry, fn in (("arxiv", arxiv_api_search),
                             ("openalex", openalex_search),
                             ("crossref", crossref_search)):
            qs = q.get(f"query_{registry}", "").strip()
            if not qs:
                continue
            hits = fn(qs)
            for rank, h in enumerate(hits, 1):
                log_rows.append({
                    "key": key, "record": record, "registry": registry,
                    "query_literal": qs, "date_utc": now_utc(), "rank": rank,
                    "hit_id": h.get("id", ""), "hit_title": h.get("title", ""),
                    "hit_first_author": h.get("first_author", ""),
                    "hit_year": h.get("published", ""),
                })
            if hits and best is None:
                h = hits[0]
                surname = q["surname"].lower()
                year = q["year"]
                author_ok = surname in h.get("first_author", "").lower()
                year_ok = year in (h.get("published", "") or "")
                if author_ok:
                    best = {
                        "key": key, "record": record, "registry": registry,
                        "kind": "arxiv" if registry == "arxiv" else "oa",
                        "id": h.get("id", ""), "doi": h.get("doi", ""),
                        "title": h.get("title", ""),
                        "first_author": h.get("first_author", ""),
                        "year": h.get("published", ""),
                        "pdf_url": (f"https://export.arxiv.org/pdf/{h['id']}"
                                    if registry == "arxiv" else h.get("oa_pdf_url", "")),
                        "basis_of_identity": (
                            "top hit of the logged query in the "
                            f"{registry} registry; first-author surname match"
                            + ("; year match" if year_ok else "; YEAR MISMATCH")
                            + "; inferred, not verified against the round-1 screen"),
                    }
        if best is None:
            best = {"key": key, "record": record, "registry": "", "kind": "",
                    "id": "", "doi": "", "title": "", "first_author": "",
                    "year": "", "pdf_url": "",
                    "basis_of_identity": "no registry hit matched the first-author surname"}
        # OA fallback: a crossref/openalex hit without a PDF URL
        if best["kind"] == "oa" and not best["pdf_url"] and best.get("doi"):
            best["pdf_url"] = openalex_oa_pdf_for_doi(best["doi"])
        resolved_rows.append(best)
        print(f"[resolve] {key}: {best['title'][:70]!r} ({best['registry']})")

    with open(RESULTS / "resolution_log.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log_rows[0].keys()))
        w.writeheader()
        w.writerows(log_rows)
    with open(R3 / "resolved_records.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(resolved_rows[0].keys()))
        w.writeheader()
        w.writerows(resolved_rows)
    print(f"wrote {RESULTS/'resolution_log.csv'} ({len(log_rows)} hits logged) "
          f"and {R3/'resolved_records.csv'} ({len(resolved_rows)} records)")


# ---------------------------------------------------------------- download

def extract_text(pdf_path: Path, txt_path: Path) -> int:
    try:
        subprocess.run(["pdftotext", "-layout", str(pdf_path), str(txt_path)],
                       check=True, capture_output=True, timeout=120)
        return len(txt_path.read_text(errors="ignore"))
    except Exception:
        return 0


def cmd_download(only_group: str | None = None) -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    TXT_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS.mkdir(exist_ok=True)
    rows = []
    manifest = load_manifest()
    titles = bib_titles()
    for item in manifest:
        if only_group and item["group"] != only_group:
            continue
        key = item["key"]
        row = {"key": key, "group": item["group"], "kind": item["kind"],
               "source": item["source"], "id": item.get("id", ""),
               "url": item.get("url", ""), "date_utc": now_utc(),
               "http_status": "", "outcome": "", "bytes": 0, "sha256": "",
               "text_chars": 0}
        pdf_path = PDF_DIR / f"{key}.pdf"
        txt_path = TXT_DIR / f"{key}.txt"

        if item["kind"] == "doi" and not item.get("url"):
            url = openalex_oa_pdf_for_doi(item["id"])
            item["url"] = row["url"] = url
        if item["kind"] == "lookup" and not item.get("url"):
            # resolve an OA location by the title recorded in refs.bib
            title = titles.get(key, "")
            hit = next((h for h in openalex_search(title)
                        if norm_title(h["title"]).startswith(norm_title(title)[:40])
                        and h.get("oa_pdf_url")), None) if title else None
            if hit:
                item["url"] = row["url"] = hit["oa_pdf_url"]
                row["id"] = hit["id"]
            else:
                row["outcome"] = "manual_required (web source, no OA location in OpenAlex)"
                rows.append(row)
                print(f"[skip] {key}: {row['outcome']}")
                continue
        if item["kind"] == "unresolved":
            row["outcome"] = "unresolved_identity"
            rows.append(row)
            print(f"[skip] {key}: unresolved identity")
            continue
        if not item.get("url"):
            row["outcome"] = "no_oa_location"
            rows.append(row)
            print(f"[skip] {key}: no OA location found")
            continue

        if pdf_path.exists() and pdf_path.stat().st_size > 10_000:
            row["outcome"] = "already_present"
            row["bytes"] = pdf_path.stat().st_size
            row["sha256"] = hashlib.sha256(pdf_path.read_bytes()).hexdigest()[:16]
            if not txt_path.exists():
                row["text_chars"] = extract_text(pdf_path, txt_path)
            else:
                row["text_chars"] = len(txt_path.read_text(errors="ignore"))
            rows.append(row)
            continue

        status, body = http_get(item["url"])
        row["http_status"] = status
        if status == 200 and body[:5] == b"%PDF-":
            pdf_path.write_bytes(body)
            row["bytes"] = len(body)
            row["sha256"] = hashlib.sha256(body).hexdigest()[:16]
            row["text_chars"] = extract_text(pdf_path, txt_path)
            row["outcome"] = "downloaded"
        elif status == 200:
            # landing page, not a PDF: store as html note, do not pretend it is the paper
            row["outcome"] = "not_pdf (landing page or html)"
        else:
            row["outcome"] = f"http_error_{status}"
        rows.append(row)
        print(f"[{row['outcome']}] {key} ({row['bytes']} B, {row['text_chars']} chars)")

    with open(RESULTS / "download_log.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    ok = sum(1 for r in rows if r["outcome"] in ("downloaded", "already_present"))
    print(f"\nwrote {RESULTS/'download_log.csv'}: {ok}/{len(rows)} documents retrieved")


# ---------------------------------------------------------------- status

def cmd_status() -> None:
    log = list(csv.DictReader(open(RESULTS / "download_log.csv")))
    by_group: dict[str, dict] = {}
    for r in log:
        g = by_group.setdefault(r["group"], {"total": 0, "retrieved": 0, "missing": []})
        g["total"] += 1
        if r["outcome"] in ("downloaded", "already_present"):
            g["retrieved"] += 1
        else:
            g["missing"].append({"key": r["key"], "outcome": r["outcome"]})
    out = {"generated_utc": now_utc(), "groups": by_group}
    (RESULTS / "corpus_status.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "resolve":
        cmd_resolve()
    elif cmd == "download":
        cmd_download(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "status":
        cmd_status()
    else:
        sys.exit(__doc__)

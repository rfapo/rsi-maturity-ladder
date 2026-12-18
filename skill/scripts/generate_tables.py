import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
_helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-lit-review/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
_helper = pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found")
LITREV_DIR = str(_helper.parent)
exec(_helper.read_text())
import json, re, csv, unicodedata, shutil
from collections import Counter
W = pathlib.Path(os.environ["CS_WORKDIR"]); C = W/".cache"/"v2_inputs"; OUT = pathlib.Path("paper_assets_v2")
M = json.load(open(C/"master.json")); rows1 = {r["bibkey"]: r for r in json.load(open(C/"v1_evidence_rows.json"))}; NEW = {n["bibkey"]: n for n in json.load(open(C/"new_studies.json"))}
FIX = json.load(open(C/"v1_row_fixes.json"))
FIX["sanderson2025rethinking"] = dict(design=r"Ablations with small (nanoGPT) models", result=r"Compute-independent advances give a combined compute-equivalent gain of up to $3.5\times$ at the tested scales; compute-dependent ones are detrimental at the smaller scales")
AXIS_TEX = {1: "Self-modifying systems", 2: r"AI R\&D capability and observed acceleration", 3: "Data and weight loops", 4: "Verification and reward hacking", 5: "Known limits of LLMs", 6: "Formal limits", 7: "Economics of feedback"}
def tally(R, field, order):
    c = Counter(r[field] for r in R); return [c.get(o, 0) for o in order]

# ---------- evidence table (Appendix A)
L = []
for a in range(1, 8):
    R = [r for r in M if r["axis"] == a]
    L.append(r"\multicolumn{6}{@{}l}{\textbf{Axis %d: %s} ($n=%d$)} \\*[3pt]" % (a, AXIS_TEX[a], len(R)))
    for r in R:
        k = r["bibkey"]
        if r["round"] == 1:
            e = dict(rows1[k]); e.update(FIX.get(k, {})); label = e["label"]; status = r["venue"] or e["status"]; status = {"kalai2025hallucinate": "Nature 2026, under another title", "thompson2020limits": "preprint; also at the LIMITS 2023 workshop"}.get(k, status)
        else:
            e = NEW[k]; label = e["label"] + r"$^{\dagger}$"; status = r["venue"] or ("workshop paper" if k == "gallego2025ssc" else "preprint")
        L.append(r"%s~\citep{%s}\newline{\itshape %s} & %s & %s & %s & %s & %s \\" % (label, k, status, e["design"], e["result"], e["caveat"], r["stratum"], r["direction"]))
    if a < 7: L.append(r"\addlinespace")
(OUT/"tables"/"appendix_evidence.tex").write_text("\n".join(L) + "\n")

# ---------- corpus tables
T = []
for a in range(1, 8):
    R = [r for r in M if r["axis"] == a]
    T.append("%d. %s & %d & %d & %s & %d \\\\" % (a, AXIS_TEX[a], len(R), sum(r["round"] == 2 for r in R), " & ".join(str(x) for x in tally(R, "stratum", "DICTM")), sum(r["peer_reviewed"] == "yes" for r in R)))
T.append(r"\midrule"); T.append("All axes & %d & %d & %s & %d \\\\" % (len(M), sum(r["round"] == 2 for r in M), " & ".join(str(x) for x in tally(M, "stratum", "DICTM")), sum(r["peer_reviewed"] == "yes" for r in M)))
(OUT/"tables"/"corpus_counts.tex").write_text("\n".join(T) + "\n")
sens = json.load(open(C/"sensitivity.json"))
# recompute sensitivity with the current peer-review field
SC = [("All included studies", M), ("Round 1 only", [r for r in M if r["round"] == 1]), ("Round 2 additions only", [r for r in M if r["round"] == 2]),
      ("Experiments and measurements only", [r for r in M if r["evidence_type"] == "E"]), ("Without laboratory reports and conceptual pieces", [r for r in M if r["evidence_type"] not in ("R", "C")]),
      ("Direct and indirect strata only", [r for r in M if r["stratum"] in ("D", "I")]), ("Direct stratum only", [r for r in M if r["stratum"] == "D"]),
      ("Peer review confirmed", [r for r in M if r["peer_reviewed"] == "yes"]), ("One study per experimental family", [r for r in M if r["family_representative"] == "yes"])]
S = []
for name, R in SC:
    s_, m_, a_, n_ = tally(R, "direction", "SMAN"); S.append("%s & %d & %d & %d & %d & %d \\\\" % (name, len(R), s_, m_, a_, n_))
(OUT/"tables"/"sensitivity.tex").write_text("\n".join(S) + "\n")
with open(OUT/"data"/"sensitivity_direction_counts.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["scenario", "n", "supports", "mixed", "against", "neutral"])
    for name, R in SC: w.writerow([name, len(R)] + tally(R, "direction", "SMAN"))

# ---------- numbers
num = list(csv.DictReader(open(C/"traceability_numeric.csv")))
mac = {"nIncl": len(M), "nRoundOne": sum(r["round"] == 1 for r in M), "nRoundTwo": sum(r["round"] == 2 for r in M)}
for nm, v in zip(["nSup", "nMix", "nAgn", "nNeu"], tally(M, "direction", "SMAN")): mac[nm] = v
for nm, v in zip(["nStrD", "nStrI", "nStrC", "nStrT", "nStrM"], tally(M, "stratum", "DICTM")): mac[nm] = v
mac.update(nPeer=sum(r["peer_reviewed"] == "yes" for r in M), nPeerOne=sum(r["peer_reviewed"] == "yes" and r["round"] == 1 for r in M), nPeerTwo=sum(r["peer_reviewed"] == "yes" and r["round"] == 2 for r in M),
           nPeerVone=23, nNumChecked=len(num), nNumVerbatim=sum(int(a["found_verbatim"]) for a in num), nNumStudies=len({a["bibkey"] for a in num} | set()), nRecent=sum(r["year"] == "2026" for r in M),
           nAxisOne=sum(r["axis"] == 1 for r in M))
_aud = json.load(open(C/"pub_audit.json")); _r = {r["bibkey"]: r["round"] for r in M}
mac.update(nAuditChecked=len(_aud), nAuditFound=sum(1 for x in _aud.values() if x), nAuditCheckedOne=sum(1 for k in _aud if _r[k] == 1), nAuditFoundOne=sum(1 for k, x in _aud.items() if x and _r[k] == 1), nAuditFoundTwo=sum(1 for k, x in _aud.items() if x and _r[k] == 2))
(OUT/"tables"/"numbers.tex").write_text("".join("\\newcommand{\\%s}{%s}\n" % (k, v) for k, v in mac.items()))
print("macros:", mac)

# ---------- search log of the complementary search (second audit), with the outcome in this revision
num2key = {int(k): v for k, v in json.load(open(C/"v1_num2key.json")).items()}
log = json.load(open(C/"r2_searchlog.json"))
OUTC = {"11": ("excluded", "secondary source (survey of embodied systems)"), "14": ("included", "xu2026specrsi"), "22": ("included", "lu2026rsiopt"), "23": ("included", "kim2026metan"), "24": ("included", "li2026errorbooks"),
        "25": ("excluded", "secondary source (survey)"), "34": ("included", "surina2026waiting"), "36": ("included", "du2026rsimaster"), "41": ("included", "dong2024synpo"), "42": ("included", "stroganov2026modify"),
        "43": ("not retrieved", "page could not be fetched"), "44": ("included", "nakamura2026selftraining"), "45": ("included", "andukuri2024stargate"), "46": ("included", "qu2024rise"), "52": ("included", "fu2025selfverification"),
        "54": ("included", "feng2024beyond"), "55": ("included", "yi2025escaping"), "62": ("included", "sun2026reproboundary"), "65": ("excluded", r"not specific to AI R\&D"), "81": ("included", "gallego2025ssc"),
        "82": ("included", "zhang2026revisions"), "83": ("included", "wu2024proco"), "84": ("included", "stav2026selfcorrection"), "86": ("overlap", "denison2024subterfuge"), "92": ("included", "gumbau2026unverifiability"),
        "93": ("included", "yampolskiy2015limits"), "94": ("excluded", "conceptual proposal without results")}
XR = {"12": "guide", "13": "secondary review", "75": "secondary review", "35": "news", "74": "news", "76": "commentary", "66": r"outside AI R\&D"}
def esc(s):
    s = s.replace("Meta$^n$", "META-N-PLACEHOLDER")
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")]:
        if a in ("{", "}"): s = re.sub(r"(?<!textbackslash)" + re.escape(a) if False else re.escape(a), lambda m: b, s) if "textbackslash" not in s else s.replace("\\textbackslash{}", "TBS-PLACEHOLDER").replace(a, b).replace("TBS-PLACEHOLDER", r"\textbackslash{}")
        else: s = s.replace(a, b)
    return s.replace("META-N-PLACEHOLDER", "Meta$^n$")
def short(t, n=74): return esc(t) if len(t) <= n else esc(t[:n - 1].rsplit(" ", 1)[0]) + r" \dots"
G = []; logcsv = []
for e in log:
    i, tri = e["id"], e["triage"]; aid = re.search(r"(\d{4}\.\d{5})", e["url"]); ident = ("arXiv:" + aid.group(1)) if aid else re.sub(r"^https?://(www\.)?", "", e["url"]).split("/")[0]
    if tri == "P": kind, det = OUTC[i]; ours = (r"included \citep{%s}" % det) if kind == "included" else ((r"same study as \citep{%s}" % det) if kind == "overlap" else f"{kind}: {det}")
    elif tri == "X": kind, det = "excluded by the second audit", XR[i]; ours = f"excluded ({det})"
    elif tri.startswith("O"): kind, det = "already in the corpus", num2key[int(tri[1:])]; ours = r"already included \citep{%s}" % det
    else: kind, det = "duplicate", tri[1:]; ours = f"duplicate of record {tri[1:]}"
    G.append("%s & %s & %s & %s \\\\" % (i, short(e["title"]), esc(ident) if ident.startswith("arXiv:") else esc(ident).replace(".", r".\allowbreak "), ours))
    logcsv.append(dict(id=i, title_as_returned=e["title"], url=e["url"], triage_second_audit=tri, outcome_this_revision=kind, detail=re.sub(r"\\", "", det)))
(OUT/"tables"/"searchlog.tex").write_text("\n".join(G) + "\n")
with open(OUT/"data"/"search_log_round2.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(logcsv[0].keys())); w.writeheader(); w.writerows(logcsv)
print("search log outcomes:", dict(Counter(x["outcome_this_revision"] for x in logcsv)))

# ---------- bibliography additions
def tex_name(s):
    out = []
    comb = {"\u0301": "'", "\u0300": "`", "\u0302": "^", "\u0308": '"', "\u0303": "~", "\u030c": "v ", "\u0327": "c ", "\u030a": "r "}
    special = {"ø": r"{\o}", "Ø": r"{\O}", "ß": r"{\ss}", "ł": r"{\l}", "Ł": r"{\L}", "æ": r"{\ae}", "ı": r"{\i}", "đ": r"{\dj}"}
    for ch in s:
        if ch in special: out.append(special[ch]); continue
        d = unicodedata.normalize("NFD", ch)
        if len(d) == 2 and d[1] in comb and ord(d[0]) < 128: out.append("{\\%s%s}" % (comb[d[1]], d[0]))
        elif ord(ch) < 128: out.append(ch)
        else: out.append(ch); print("  non-ASCII kept in bib:", repr(ch), "in", s)
    return "".join(out)
def tex_title(s): return s.replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_")
newrec = {re.sub(r"v\d+$", "", p["id"]): p for p in json.load(open(C/"arxiv_new_records.json"))["papers"]}
for p in json.load(open(C/"arxiv_title_lookup.json"))["papers"]: newrec[re.sub(r"v\d+$", "", p["id"])] = p
B = []; check = []
for r in M:
    if r["round"] != 2 or not r["source"].startswith("arXiv:"): continue
    aid = r["source"][6:]; p = newrec[aid]; au = [a if isinstance(a, str) else a.get("name") for a in p["authors"]]
    authors = " and ".join(tex_name(a) for a in au[:8]) + (" and others" if len(au) > 8 else "")
    if r["bibkey"] == "gumbau2026unverifiability": authors = "Gumbau Mezquita, Jose Pascual"
    note = ("Conference version: %s." % r["venue"]) if r["venue"] else ("Workshop paper." if r["bibkey"] == "gallego2025ssc" else "")
    B.append("@misc{%s,\n  author = {%s},\n  title = {{%s}},\n  howpublished = {\\href{https://arxiv.org/abs/%s}{arXiv:%s}},\n  year = {%s},\n%s}\n" % (r["bibkey"], authors, tex_title(" ".join(p["title"].split())), aid, aid, p["published"][:4], ("  note = {%s},\n" % note) if note else ""))
    check.append(dict(bibkey=r["bibkey"], identifier=r["source"], registry_or_source="arXiv API", registry_title=" ".join(p["title"].split()), first_author=au[0], year=p["published"][:4], verdict="matches"))
B.append("@inproceedings{fu2025selfverification,\n  author = {Shi Fu and Yingjie Wang and Yuzhu Chen and Li Shen and Dacheng Tao},\n  title = {{Self-Verification Provably Prevents Model Collapse in Recursive Synthetic Training}},\n  booktitle = {Advances in Neural Information Processing Systems 38 (NeurIPS 2025)},\n  year = {2025},\n  note = {\\url{https://proceedings.neurips.cc/paper_files/paper/2025/hash/3380e8116452e0efbf36f35d95e88c94-Abstract-Conference.html}},\n}\n")
B.append("@inproceedings{nakamura2026selftraining,\n  author = {Yusuke Nakamura and Hirokazu Kiyomaru and Shuhei Kurita and Chaoran Liu and Daisuke Kawahara},\n  title = {{Demystifying Mixed Outcomes of Self-Training: Pre-training Analyses on Non-Toy LLMs}},\n  booktitle = {Findings of the Association for Computational Linguistics: EACL 2026},\n  pages = {4107--4113},\n  year = {2026},\n  note = {\\url{https://aclanthology.org/2026.findings-eacl.213}},\n}\n")
B.append("@inproceedings{yampolskiy2015limits,\n  author = {Roman V. Yampolskiy},\n  title = {{On the Limits of Recursively Self-Improving AGI}},\n  booktitle = {Eighth Conference on Artificial General Intelligence (AGI-15)},\n  year = {2015},\n  note = {\\url{https://agi-conf.org/2015/wp-content/uploads/2015/07/agi15_yampolskiy_limits.pdf}},\n}\n")
for k, src, ti, fa, yr in [("fu2025selfverification", "NeurIPS 2025 proceedings page", "Self-Verification Provably Prevents Model Collapse in Recursive Synthetic Training", "Shi Fu", "2025"), ("nakamura2026selftraining", "ACL Anthology", "Demystifying Mixed Outcomes of Self-Training: Pre-training Analyses on Non-Toy LLMs", "Yusuke Nakamura", "2026"), ("yampolskiy2015limits", "conference PDF", "On the Limits of Recursively Self-Improving AGI", "Roman V. Yampolskiy", "2015")]:
    check.append(dict(bibkey=k, identifier=src, registry_or_source="page read", registry_title=ti, first_author=fa, year=yr, verdict="matches"))
v = verify_dois(["10.1186/s13643-020-01542-z", "10.1136/bmj.l6890"], full=True)
for key, doi in [("rethlefsen2021prismas", "10.1186/s13643-020-01542-z"), ("campbell2020swim", "10.1136/bmj.l6890")]:
    d = v[doi]; print(key, "| ok:", d.get("ok"), "| retracted:", d.get("retracted"), "| notices:", d.get("other_notices"), "|", d.get("title"), "|", (d.get("author_names") or d.get("authors"))[:3] if (d.get("author_names") or d.get("authors")) else None, "|", d.get("year"), d.get("journal"), d.get("volume"), d.get("page"))
    names = d.get("author_names") or []
    authors = " and ".join(tex_name(n) for n in names[:8]) + (" and others" if len(names) > 8 else "")
    B.append("@article{%s,\n  author = {%s},\n  title = {{%s}},\n  journal = {%s},\n  volume = {%s},\n  pages = {%s},\n  year = {%s},\n  doi = {%s},\n}\n" % (key, authors, tex_title(d["title"]), d.get("journal"), d.get("volume") or "", d.get("page") or "", d.get("year"), doi))
    check.append(dict(bibkey=key, identifier="doi:" + doi, registry_or_source="Crossref", registry_title=d["title"], first_author=names[0] if names else "", year=d.get("year"), verdict="matches"))
(OUT/"data"/"refs_additions.bib").write_text("\n".join(B))
old = list(csv.DictReader(open(C/"citation_check.csv")))
with open(OUT/"data"/"citation_check.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(old[0].keys())); w.writeheader(); w.writerows(old + check)
print("bib entries added:", len(B), "| citation_check rows:", len(old) + len(check))
# other ancillary files
with open(OUT/"data"/"second_coding.csv", "w", newline="") as f:
    r2m = json.load(open(C/"r2_matrix.json")); w = csv.DictWriter(f, fieldnames=list(r2m[0].keys())); w.writeheader(); w.writerows(r2m)
shutil.copy(C/"traceability_numeric.csv", OUT/"data"/"traceability_numeric.csv")
aud = json.load(open(C/"pub_audit.json")); notes = json.load(open(C/"pub_audit_notes.json"))
DOCROUTE = {"kim2026metan": "arXiv author comment", "chen2024spin": "arXiv author comment", "huang2023selfcorrect": "arXiv author comment", "wu2024proco": "arXiv author comment",
            "fu2025selfverification": "proceedings page", "nakamura2026selftraining": "ACL Anthology page", "yampolskiy2015limits": "conference PDF"}
with open(OUT/"data"/"publication_audit.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["bibkey", "round", "status_first_version", "route", "venue_found", "counted_as_peer_reviewed", "note"])
    for r in M:
        k = r["bibkey"]
        if k in aud: w.writerow([k, r["round"], r["status_v1"], "OpenAlex record of the arXiv DOI, read 18 Dec 2026", aud[k] or "arXiv only", r["peer_reviewed"], notes.get(k, "")])
        elif k in DOCROUTE: w.writerow([k, r["round"], r["status_v1"], DOCROUTE[k], r["venue"], r["peer_reviewed"], ""])
print("files:", sorted(p.name for p in (OUT/"tables").iterdir()), sorted(p.name for p in (OUT/"data").iterdir()))
print((OUT/"tables"/"corpus_counts.tex").read_text()); print((OUT/"tables"/"sensitivity.tex").read_text()); print("\n".join(G[:3]))

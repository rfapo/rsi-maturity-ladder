import json, re, os, csv, pathlib
from collections import Counter, OrderedDict
W = pathlib.Path(os.environ["CS_WORKDIR"]); C = W/".cache"/"v2_inputs"
OUT = pathlib.Path("paper_assets_v2"); (OUT/"data").mkdir(parents=True, exist_ok=True); (OUT/"tables").mkdir(exist_ok=True); (OUT/"figures").mkdir(exist_ok=True)
studies = list(csv.DictReader(open(C/"studies.csv"))); rows1 = {r["bibkey"]: r for r in json.load(open(C/"v1_evidence_rows.json"))}
r2 = {m["bibkey"]: m for m in json.load(open(C/"r2_matrix.json"))}; NEW = json.load(open(C/"new_studies.json")); FIX = json.load(open(C/"v1_row_fixes.json"))
newrec = {re.sub(r"v\d+$", "", p["id"]): p for p in json.load(open(C/"arxiv_new_records.json"))["papers"]}
for p in json.load(open(C/"arxiv_title_lookup.json"))["papers"]: newrec[re.sub(r"v\d+$", "", p["id"])] = p
AXIS = {1: "Self-modifying systems", 2: "AI R&D capability and observed acceleration", 3: "Data and weight loops", 4: "Verification and reward hacking", 5: "Known limits of LLMs", 6: "Formal limits", 7: "Economics of feedback"}

# publication audit (OpenAlex record of the arXiv DOI, read 18 Dec 2026): key -> venue; None = record lists arXiv only
AUDIT_FILE = C/"pub_audit.json"
audit = json.load(open(AUDIT_FILE)) if AUDIT_FILE.exists() else {}
audit.update({"fernando2023promptbreeder": "ICML 2024", "wang2025hgm": "ICLR 2026", "wijk2024rebench": "ICML 2025", "nathani2025mlgym": "COLM 2025", "toledo2025aira": "NeurIPS 2025",
              "gerstgrasser2024accumulate": "COLM 2024", "alemohammad2023mad": "ICLR 2024", "ho2024algorithmic": "NeurIPS 2024", "panickssery2024selfpref": "NeurIPS 2024",
              "zhao2025azr": "NeurIPS 2025", "starace2025paperbench": "ICML 2025", "robeyns2025sica": None, "lu2024aiscientist": None})
audit.update(json.load(open(C/"pub_audit_more.json")) if (C/"pub_audit_more.json").exists() else {})
json.dump(audit, open(AUDIT_FILE, "w"), indent=1)
# venues of round-2 studies from documents: arXiv author comment (c), proceedings page (p)
NEWVENUE = {"kim2026metan": "NeurIPS 2026 (accepted)", "chen2024spin": "ICML 2024", "huang2023selfcorrect": "ICLR 2024", "wu2024proco": "EMNLP 2024", "fu2025selfverification": "NeurIPS 2025",
            "nakamura2026selftraining": "Findings of EACL 2026", "yampolskiy2015limits": "AGI 2015"}
NEWVENUE.update({k: v for k, v in audit.items() if v and k in {n["bibkey"] for n in NEW}})

TYPE1 = {k: "T" for k in "schmidhuber2003godel yudkowsky2013tiling lu2026relative xu2024hallucination kalai2025hallucinate merrill2024cot peng2024limitations".split()}
TYPE1.update({k: "M" for k in "burtsev2026criticality besiroglu2024returns eth2025sie davidson2025quick whitfill2025compute cunningham2026economics jones2026rsi".split()})
TYPE1.update({k: "C" for k in "hutter2012explode genewein2026agiasi thorstad2024singularity zhu2025implementation".split()})
TYPE1.update({k: "R" for k in "metr2026anthropic anthropic2026index openai2026jagged".split()}); TYPE1["chen2026audit"] = "X"
FAMILY = {}
for fam, ks in {"dgm": "zhang2025dgm wang2025hgm liu2026mgm", "hyperagents": "zhang2026hyperagents li2026errorbooks", "posttrainbench": "rank2026posttrainbench du2026rsimaster",
                "aiscientist": "lu2024aiscientist yamada2025aiscientistv2 beel2025sakana", "metrhorizon": "kwa2025horizon metr2026q4", "collapse-linear": "gerstgrasser2024accumulate kazdan2024collapse",
                "returns": "besiroglu2024returns eth2025sie davidson2025quick", "mlebench": "chan2025mlebench toledo2025aira srikanth2026aide2"}.items():
    for i, k in enumerate(ks.split()): FAMILY[k] = (fam, i == 0)
PEER1_EXTRA = {"thorstad2024singularity": "Philos. Stud. 2024", "hutter2012explode": "J. Conscious. Stud. 2012"}
DM = {"Supports": "S", "Mixed": "M", "Against": "A", "Neutral": "N"}
def hyp_of(axis, stratum, key):
    if stratum in ("D", "M"): return "H1"
    if axis == 7 or key == "burtsev2026criticality": return "H3"
    if axis in (1, 3, 4): return "H2"
    return "context"
num = Counter(); numf = Counter()
for a in csv.DictReader(open(C/"traceability_numeric.csv")): num[a["bibkey"]] += 1; numf[a["bibkey"]] += int(a["found_verbatim"])

M = []
for s in studies:
    k = s["bibkey"]; v1status = s["publication_status"]
    venue = audit.get(k) or PEER1_EXTRA.get(k) or (v1status if s["strength"] == "A" else None)
    if venue and venue.startswith("preprint; "): venue = venue.split("; ", 1)[1]
    fam, rep = FAMILY.get(k, (k, True)); st = r2[k]["r2_proximity"]
    M.append(OrderedDict(id=len(M)+1, bibkey=k, label=s["label"], round=1, axis=int(s["axis"]), axis_name=AXIS[int(s["axis"])], year=s["year"], source=s["source"],
        peer_reviewed="yes" if venue else "no", venue=venue or "", status_v1=v1status, stratum_coder2=st, base_coder2=r2[k]["r2_base"], stratum=st, hypothesis=hyp_of(int(s["axis"]), st, k),
        direction=DM[s["direction"]], strength_v1=s["strength"], evidence_type=TYPE1.get(k, "E"), family=fam, family_representative="yes" if rep else "no",
        read_mode="account; 21 studies also in source text" , numeric_values_checked=num.get(k, ""), numeric_values_verbatim=numf.get(k, "") if k in num else ""))
for n in NEW:
    k = n["bibkey"]; aid = n["source"][6:] if n["source"].startswith("arXiv:") else None
    yr = newrec[aid]["published"][:4] if aid and aid in newrec else {"fu2025selfverification": "2025", "nakamura2026selftraining": "2026", "yampolskiy2015limits": "2015"}[k]
    venue = NEWVENUE.get(k); fam, rep = FAMILY.get(k, (n["family"], True))
    M.append(OrderedDict(id=len(M)+1, bibkey=k, label=n["label"].replace("$^n$", "^n"), round=2, axis=n["axis"], axis_name=AXIS[n["axis"]], year=yr, source=n["source"],
        peer_reviewed="yes" if venue else "no", venue=venue or "", status_v1="", stratum_coder2="", base_coder2="", stratum=n["stratum"], hypothesis=n["hypothesis"],
        direction=n["direction"], strength_v1="", evidence_type=n["evidence_type"], family=fam, family_representative="yes" if rep else "no", read_mode=n["read_mode"], numeric_values_checked="", numeric_values_verbatim=""))
with open(OUT/"data"/"studies.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(M[0].keys())); w.writeheader(); w.writerows(M)
json.dump(M, open(C/"master.json", "w"), indent=1)

def tally(rows, field, order): 
    c = Counter(r[field] for r in rows); return [c.get(o, 0) for o in order]
print("TOTAL", len(M), "| round1", sum(r["round"] == 1 for r in M), "| round2", sum(r["round"] == 2 for r in M))
print("stratum D,I,C,T,M:", tally(M, "stratum", "DICTM"), "| round1:", tally([r for r in M if r["round"] == 1], "stratum", "DICTM"))
print("direction S,M,A,N all:", tally(M, "direction", "SMAN"), "| round1:", tally([r for r in M if r["round"] == 1], "direction", "SMAN"), "| round2:", tally([r for r in M if r["round"] == 2], "direction", "SMAN"))
print("peer-reviewed yes: all", sum(r["peer_reviewed"] == "yes" for r in M), "| round1", sum(r["peer_reviewed"] == "yes" and r["round"] == 1 for r in M), "| round2", sum(r["peer_reviewed"] == "yes" and r["round"] == 2 for r in M))
print("hypothesis:", dict(Counter(r["hypothesis"] for r in M)), "| type:", dict(Counter(r["evidence_type"] for r in M)))
print("by axis: n(r1+r2) | D I C T M | peer yes")
for a in range(1, 8):
    R = [r for r in M if r["axis"] == a]
    print(f"  {a}: {len(R)} ({sum(r['round']==1 for r in R)}+{sum(r['round']==2 for r in R)}) | {tally(R, 'stratum', 'DICTM')} | {sum(r['peer_reviewed']=='yes' for r in R)} | dir {tally(R, 'direction', 'SMAN')}")
SC = OrderedDict([
 ("All included studies", M),
 ("Round 1 only", [r for r in M if r["round"] == 1]),
 ("Round 2 additions only", [r for r in M if r["round"] == 2]),
 ("Experiments and measurements only", [r for r in M if r["evidence_type"] == "E"]),
 ("Without laboratory reports and conceptual pieces", [r for r in M if r["evidence_type"] not in ("R", "C")]),
 ("Direct and indirect strata only (D, I)", [r for r in M if r["stratum"] in ("D", "I")]),
 ("Direct stratum only (D)", [r for r in M if r["stratum"] == "D"]),
 ("Peer-reviewed venue confirmed", [r for r in M if r["peer_reviewed"] == "yes"]),
 ("One study per experimental family", [r for r in M if r["family_representative"] == "yes"]),
])
sens = []
for name, R in SC.items():
    s_, m_, a_, n_ = tally(R, "direction", "SMAN"); sens.append((name, len(R), s_, m_, a_, n_)); print(f"  {name}: n={len(R)} S={s_} M={m_} A={a_} N={n_}")
json.dump(sens, open(C/"sensitivity.json", "w"))
print("families with >1 member:", {f: [r["label"] for r in M if r["family"] == f] for f in set(r["family"] for r in M) if sum(1 for r in M if r["family"] == f) > 1})

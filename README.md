# RSI Maturity Ladder

**An operational maturity ladder for recursive self-improvement claims, and a structured review of 107 studies.**

Evidence-review package for *On the Viability of Recursive Self-Improvement in AI: A Maturity Ladder and a Structured Evidence Review* by [Rodrigo Paiva](mailto:rfapo@cesar.school) (CESAR School, Recife, Brazil), December 2026. The committed PDF is the delivered **version 2**; the LaTeX sources in `paper/` carry the **version 3 draft**, which implements the second external review's corrections (CI builds it from source).

📄 **[Read the paper](paper/rsi-maturity-ladder-v2.pdf)** · 🔬 [Rebuild the corpus](#reproducing) · 🗺️ [What remains open](GAPS.md) · 📰 [Lay-audience post (PT-BR)](paper/blog-rsi.html) — a no-FOMO walkthrough of what the evidence does and does not show

---

## The question

"Recursive self-improvement" (RSI) is used for claims as different as *a model
edits its own prompt and scores higher* and *an intelligence explosion*. The
paper asks a narrower question: **what does the published evidence actually
establish, at which level of the RSI claim?**

To make the levels comparable it fixes one quantity: the improver advantage

$$D(k) = \mathbb{E}_s\big[u(I_k(s,B)) - u(I_0(s,B))\big], \qquad g_k = D(k) - D(k-1)$$

— generation $k$'s improver against the initial one, same starting artefacts
$s$, same budget $B$, utility $u$ measured on held-out tasks by an evaluator
independent of the selection loop.

## The ladder

| Level | Claim | Operational criterion |
|---|---|---|
| **L0** | Assisted automation | AI-attributable productivity |
| **L1** | Product self-improvement | the *product* improves on held-out tasks |
| **L2** | Improver gain | $D(k) > \delta$ for some $k$, margin declared in advance |
| **L3** | Sustained gain | positive increments $g_k$ across generations |
| **L4** | Accelerating gain | increasing increments at a declared scale |
| **L5** | Supercritical regime | $r = \lambda/\beta > 1$ in a dynamic model — only here |

Selection inflation (the null loop) is a *diagnostic* of development scores,
never a threshold for audited gains; substrate behaviour is conditioned on the
update mechanism (frozen weights, retraining on own outputs, accumulation,
verifier-filtered retraining, self-play, sequential updates) rather than
generalized across them.

## The corpus in numbers

121 studies across seven axes (81 from round 1, 26 from round 2, 14 added in
round 3 under a published relevance gate), read at the source (every quoted
number carries its `read_mode`; 124 of 130 + 99 of 103 audited values found
verbatim in the source texts — `data/traceability_numeric.csv`,
`results/numeric_audit_extension.csv`).

| Stratum | n | What it informs |
|---|---:|---|
| **Direct** | 6 | contrasts between earlier and later improvers |
| **Indirect** | 54 | products or components of the loop |
| **Contextual** | 32 | capabilities and limits of current models |
| **Theoretical** | 28 | theorems, calibrated models, estimates |
| **Meta-research** | 1 | quality of RSI evaluations |

Directions (descriptive only, never used as evidence weight): 22 support,
56 mixed, 37 against, 6 neutral — with sensitivity scenarios in
`data/sensitivity_direction_counts.csv`. Peer review confirmed in a registry
(OpenAlex/Crossref/proceedings) for 63 of 121. The round-3 additions and
every exclusion, each with a predefined code and justification, are in
`data/round3/adjudication.csv`, `data/round5/` and
`data/round5/SELECTION_CRITERIA.md`.

**The synthesis the evidence supports today:** product-level self-improvement
is established; localized improver gains exist but are sensitive to controls;
persistence under matched budgets and independent evaluation remains
unresolved; accelerating improvement and supercritical feedback are not
established by the corpus examined.

## What this package adds (round 3, 18 Dec 2026)

1. **A corpus retrieval agent** (`code/download_corpus.py`). Rebuilds the
   full-text corpus from arXiv, OpenAlex-listed OA locations, ACL Anthology
   and OpenReview with per-request logging: **120/137 documents retrieved**,
   including all 88 arXiv-sourced corpus studies (`results/download_log.csv`).
2. **Identity resolution** for the 14 round-1 records that were screened in
   round 1 but never opened and had no established identity: 10 resolved with
   literal, logged registry queries (`results/resolution_log.csv`); every
   inference is marked as inferred, never as verified against the round-1
   screen.
3. **Round-3 screening** of the 29 never-opened round-1 records and the
   unretrieved OpenReview record: per-record identity check, overlap check
   against the 107 included studies, eligibility decision and extraction form
   with section/page cites (`data/round3/screening.csv`,
   `notes/r3_extractions.md`). Outcome of the 30 records: **24 inclusion
   candidates** (two with candidate-level identity only), **1 overlap** with
   an included study (Huang et al. 2023), **2 not retrievable** by automation
   (NBER and OpenReview bot walls), **3 identities still unestablished**
   (Chan 2026, Davidson 2023, Halperin 2024). Decisions are **proposals by an
   AI reader-extractor, pending human adjudication** — consistent with the v2
   reviewer's instruction that the human audit of the six direct studies has
   priority over corpus growth.
4. **A v3 draft of the manuscript** (`paper/`, version 3 in preparation)
   implementing the second review's P0 corrections: cumulative L2–L4 tests
   (G10), SpecRSI restated as indicative — its design does not identify
   $g_k$ (G11), the Hyperagents × Surina attribution fixed with the
   reviewer's wording (G12), per-level statistical tests specified (G13),
   four renumbered hypotheses with dependencies stated (G14), $A(t)$/$D(k)$
   separated (G15), and the formal-precision fixes of G18.
5. **A Monte Carlo validation of the ladder's rules**
   (`code/mc_validation.py`, seeded, stdlib-only): the v2 rules misclassify
   the review's two counterexamples, the corrected rules classify all eight
   known-regime scenarios as intended, nominal error is controlled, and the
   power analysis shows an experiment must be sized for the smallest
   per-generation increment. Appendix tables are generated from
   `results/mc_validation.json`, never typed.
6. **A third automated coding, blind to the first**, of 97 studies from the
   source texts alone (`data/coding/blind_coding.csv`): agreement with the
   published coding is high for evidence type (94.8%, κ 0.85) and only
   moderate for stratum (69.1%, κ 0.56) and direction (61.9%, κ 0.45) —
   quantifying the coding's sensitivity and the need for the human
   adjudication that gap G2 still requires. Every disagreement is listed in
   `results/blind_coding_agreement.json`.
7. **A semantic audit of the six direct studies** (preparation for the human
   review of G16): 71 manuscript claims checked against the sources — 58
   literal, 7 derived, 4 inconclusive, 2 divergences, both fixed in the v3
   draft (`results/direct_audit.md`).
8. **A round-4 logged search** (gap G1): 13 literal query strings against
   arXiv API, OpenAlex, Crossref, DBLP and Semantic Scholar — 955 logged
   rows, 914 unique records, of which 37 are already in the corpus and 875
   are raw, unscreened registry hits awaiting triage
   (`results/search_round4_log.csv`, `results/search_round4_coverage.json`).
9. **A test suite** asserting every count quoted in the manuscript against the
   committed data, the hypothesis rule, the blind-coding consistency and the
   Monte Carlo case-A/case-B properties (`tests/`), run in CI together with a
   from-source build of the manuscript.
10. **An adjudicated corpus expansion (round 3)**: the screening backlog and
    the new search yield were decided under an explicit relevance gate
    (R1–R4) with nine predefined exclusion codes
    (`data/round5/SELECTION_CRITERIA.md`), adding 14 studies (corpus
    107 → 121) while excluding everything that would not change a sentence
    of the paper; the 124 blind-coding disagreements were adjudicated with
    one change accepted. Adjudication was automated, at the author's
    explicit instruction, and every decision is a single auditable CSV row.
11. **A gap report** ([GAPS.md](GAPS.md)): what each review gap received in
    this package and what remains — chiefly the human review that no
    automation can replace (G16, the human half of G2, G17).

## Reproducing

```bash
make corpus     # resolve identities + download ~120 PDFs + extract text (logged)
make test       # every count quoted in the manuscript vs. the committed data
make mc         # Monte Carlo validation of the ladder rules (seeded)
make agreement  # consolidate the blind third coding, compute agreement
make paper      # build the manuscript PDF (pdflatex/latexmk)
```

Requirements: Python 3.10+ (standard library only), `pdftotext` (poppler),
`pytest` for the tests, and a pdflatex toolchain for the manuscript. The
corpus itself (third-party PDFs, ~230 MB) is never committed; the retrieval
log is.

## Repository structure

```
paper/      manuscript sources (main.tex, sec/, tables/, figures/) + built PDF
data/       the coded corpus (studies.csv) and audit CSVs; data/round3/ adds
            resolution queries, screening decisions and extraction provenance
code/       download_corpus.py (retrieval agent); provenance/ = generator
            scripts of the v2 session, kept as provenance
corpus/     rebuilt by `make corpus`; not committed (third-party texts)
notes/      extraction notes (v2 and round 3) and the session state
results/    retrieval, resolution and status logs
skill/      the project's protocol as a reusable skill (rules, coding schema,
            agent roles, lessons learned)
tests/      manuscript counts vs. data
```

## Method rules that bind this project

1. Read before considering — no study enters on its abstract; `read_mode` is
   recorded for every study.
2. Never invent — every number must exist in the source; derived values are
   marked as our evaluation.
3. Verify third-party assertions at the source.
4. Never claim what was not done — this is a *structured evidence review*;
   there has been **no human review and no blind double coding yet**, and no
   kappa is computed between coders who saw each other's work.
5. Vote counts describe the corpus; they never weigh evidence.
6. Every citation is verified against a registry; retractions checked.

## Licenses

Code (`code/`, `tests/`) under the [MIT License](LICENSE). Manuscript, data
and results (`paper/`, `data/`, `results/`, `notes/`) under
[CC BY 4.0](LICENSE-CC-BY-4.0). Third-party papers are not redistributed.

## Citing

See [CITATION.cff](CITATION.cff) — it carries both the package citation and
the preferred citation for the manuscript.

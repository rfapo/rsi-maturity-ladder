# RSI Maturity Ladder

**An operational maturity ladder for recursive self-improvement claims, and a structured review of 107 studies.**

Evidence-review package for *On the Viability of Recursive Self-Improvement in AI: A Maturity Ladder and a Structured Evidence Review* (version 2) by [Rodrigo Paiva](mailto:rfapo@cesar.school) (CESAR School, Recife, Brazil), December 2026.

📄 **[Read the paper](paper/rsi-maturity-ladder-v2.pdf)** · 🔬 [Rebuild the corpus](#reproducing) · 🗺️ [What remains open](GAPS.md)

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

107 studies across seven axes, read at the source (every quoted number carries
its `read_mode`; 124 of 130 audited values found verbatim in the source PDFs —
see `data/traceability_numeric.csv`).

| Stratum | n | What it informs |
|---|---:|---|
| **Direct** | 6 | contrasts between earlier and later improvers |
| **Indirect** | 44 | products or components of the loop |
| **Contextual** | 32 | capabilities and limits of current models |
| **Theoretical** | 24 | theorems, calibrated models, estimates |
| **Meta-research** | 1 | quality of RSI evaluations |

Directions (descriptive only, never used as evidence weight): 18 support,
52 mixed, 31 against, 6 neutral — with sensitivity scenarios in
`data/sensitivity_direction_counts.csv`. Peer review confirmed in a registry
(OpenAlex/Crossref/proceedings) for 58 of 107.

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
4. **A test suite** asserting every count quoted in the manuscript against the
   committed data (`tests/`), run in CI together with a from-source build of
   the manuscript.
5. **A gap report** ([GAPS.md](GAPS.md)) consolidating everything that still
   separates v2 from a submittable v3 — including the formal fixes to L2–L4
   (G10), the SpecRSI and Hyperagents reinterpretations (G11, G12), and the
   human review that no automation can replace (G2, G16).

## Reproducing

```bash
make corpus   # resolve identities + download ~120 PDFs + extract text (logged)
make test     # every count quoted in the manuscript vs. the committed data
make paper    # build paper/rsi-maturity-ladder-v2.pdf (pdflatex/latexmk)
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

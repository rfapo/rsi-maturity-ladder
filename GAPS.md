# What remains for v3 — gap report

Consolidated from the v2 scientific review (18 Dec 2026: 65.5/100, Major
Revision, gaps G1–G18), the project's own open-work notes, and the round-3
retrieval and screening performed in this repository on 18 Dec 2026.

## Closed or advanced by this package (round 3)

| Item | Status |
|---|---|
| Corpus retrieval was not reproducible | **Closed.** `make corpus` rebuilds the full-text corpus; 120/137 documents retrieved, every request logged (`results/download_log.csv`). All 88 arXiv-sourced corpus studies retrieved with extracted text. |
| G8 — 29 round-1 records never opened | **Advanced.** Identities resolved for 10 of the 14 unestablished records with logged registry queries (`results/resolution_log.csv`); 25 of 29 texts retrieved and screened with extraction forms (`data/round3/screening.csv`, `notes/r3_extractions.md`). Outcome: 24 inclusion candidates (2 with candidate-level identity: Yudkowsky 2013, Yampolskiy 2015), 1 overlap (Huang et al. 2023 = corpus `huang2023selfcorrect`), 2 not retrievable by automation (Trammell & Korinek 2023 behind NBER's bot wall; OpenReview EEc4Pn2GSa behind a challenge wall), 3 identities unestablished (Chan 2026, Davidson 2023, Halperin 2024). Inclusion of candidates still requires human adjudication; integrating them would also re-raise G1 (their round-1 search provenance is unlogged). |
| G8 — OpenReview record 43 (EEc4Pn2GSa) | **Documented as irretrievable by automation.** PDF, attachment and API endpoints all return a challenge wall (HTTP 403); logged in `results/download_log.csv`. Needs a human with a browser. |
| Data and scripts not public (part of P1) | **Closed by this repository.** |

## Still open — v2 review, priority P0 (before circulating)

- **G10 (critical).** The L2–L4 criteria admit counterintuitive classifications
  (L3 without L2; "acceleration" under shrinking losses). Fix: cumulative
  ladder — L3 requires L2 **and** all increments positive; L4 requires L3
  **and** strictly increasing increments over a predeclared horizon
  (Sections 2.2–2.3).
- **G11 (critical).** SpecRSI: mean positive per-round gains over 20 rounds do
  not identify the g_k sequence of Eq. 1 (each improver generation must be
  compared against the same reference, common targets, matched budget).
  Downgrade L3 to "indícios"; the operational-criterion confirmation remains
  open (Sections 4.2–4.3, 5.2; Tables 9, 10, 13).
- **G12 (critical).** Hyperagents × Surina: Surina et al. reran the
  editor-freezing *ablation*, not the cross-domain *transfer* protocol. Use
  the reviewer's suggested wording; fix Table 9 conclusion and notes.
- **G15 (critical).** A(t) (aggregate technology) and D(k) (experimental
  advantage) are not yet linked; treat the dA/dt regimes as conditional
  analogies for L3/L4 until generations↔time and advantage↔productivity are
  specified (Eq. 9, Section 5.2).
- **G16 (major).** Semantic audit of the six direct studies (model,
  comparator, unit, version, context, direction, source support) by a human,
  with the original decisions preserved — the reviewer gives this priority
  over any further corpus growth. Report literal matches, roundings, derived
  values, confirmed divergences and inconclusive cases separately.
- **G18 (major).** Make Eq. 4's assumptions explicit (equal true utility,
  i.i.d. errors); restrict D(k) to L2–L4; state that gain generality is not
  established; attribute Li et al.'s p = 0.0159 to a one-sided exact
  permutation test (+5.6 pp, 95% CI 2.4–8.8).

## Still open — P1 (before submission)

- **G14.** Drop the blanket independence claim between hypotheses; give
  acceleration its own hypothesis (renumber H1 gain, H2 persistence,
  H3 acceleration, H4 supercritical regime).
- **G17 (critical for the methodological contribution).** Show the ladder
  changes evaluation decisions reproducibly vs. Chen et al.'s instrument:
  apply both to the same studies with independent reviewers; measure
  agreement, interpretive errors, and post-adjudication decision changes.
- **G2 (open since v1).** Independent human extraction and a second coder
  blind to the first, on all 107 studies (strata and hypotheses); human
  review of a stratified sample (the 6 direct studies in full + ~20 drawn);
  only then compute agreement (kappa).
- **G13 (critical).** Specify the statistical test per level: fix the primary
  generation or control multiplicity (Holm) for L2; intersection–union test
  for strict L3; second-difference contrasts at a declared scale for L4;
  parametric uncertainty and model-specification comparison for L5. Add
  between-task variability for generalization; search descendants are not
  independent replicates.
- **Monte Carlo validation** of the instrument: simulate known-behaviour
  trajectories (noise-only selection, product-improves-with-fixed-editor,
  single/persistent/accelerated gain, shrinking losses, exponential and
  finite-time divergence); report false positives, power, minimal detectable
  effect and regime-classification accuracy.
- **Sensitivity by level** (not only by direction counts).
- **G1 (open since v1).** The round-1 search strings were never logged and
  cannot be reconstructed. A fresh, fully logged search (literal strings,
  base, date, counts) across arXiv API, OpenAlex, Semantic Scholar, DBLP,
  ACL Anthology — plus Scopus/Web of Science if access exists — with
  DOI/arXiv-id deduplication.
- **Numeric audit coverage.** 16 round-1 studies without arXiv PDFs were
  outside the verbatim audit; 19 round-2 studies were read via automatic
  full-text summaries. The texts are now in `corpus/` — re-read and extend
  `data/traceability_numeric.csv`.
- **Surina et al.** report no numeric table for Figures 4–6: extract values
  from the figures or request them from the authors.

## Still open — P2 (editing) and declarations

- Rewrite abstract and conclusion along the reviewer's suggested closing
  statement; move the revision history and long tables to supplementary
  material; keep the AI-use declarations.
- State who wrote the v1/v2 pareceres (Declarations); author funding and
  conflicts of interest.
- Formal certainty grading (adapted GRADE) — the v2 confidence column is
  qualitative judgment only.
- arXiv CS policy (31 Oct 2025): review articles and position papers need
  evidence of peer-review acceptance before posting.

## Not deliverable by automation (requires the author or other humans)

Human adjudication of the round-3 include candidates; the human extraction
sample and any kappa; paid-database searches; author declarations; and the
decision on whether a corpus expansion (round-3 candidates) enters v3 at all —
the reviewer recommends the human audit of the six direct studies first.

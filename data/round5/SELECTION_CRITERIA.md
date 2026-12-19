# Round-5 selection criteria (adjudication pass, 19 Dec 2026)

Adjudicator: automated reviewer (Claude), acting on the author's explicit
instruction of 19 Dec 2026 to decide the pending screening questions itself
rather than defer them. Decisions below this protocol are final for the v3
draft; the author can overturn any row by editing the adjudication files.

## Purpose

The round-3 screening produced 24 inclusion candidates and the round-4
search 363 title-level candidates plus 142 unclear. Including everything
eligible would bloat the corpus and the bibliography without changing any
conclusion. This protocol therefore separates ELIGIBILITY (unchanged from
the v2 protocol) from RELEVANCE: an eligible study enters the corpus only
if it passes the relevance gate below.

## Relevance gate (any one suffices)

- **R1 — Direct evidence.** The study compares an earlier improver with a
  later improver under comparable conditions (stratum D). Always included:
  direct evidence is the scarcest stratum (6 of 107) and decides H1.
- **R2 — Gap filler.** The study covers a mechanism, formal result or
  measurement that NO included study covers (a new row for the mechanism
  table or the formal-limits table, a hypothesis×axis cell that is empty,
  or the first measurement of a ladder quantity).
- **R3 — Contradictor.** The study's finding contradicts or materially
  qualifies a conclusion the manuscript currently draws (changes a status
  cell, a direction of synthesis, or a limitation).
- **R4 — Foundational anchor.** The historical origin of a concept the
  manuscript uses by name, when no included study carries it (at most one
  study per concept).

## Exclusion codes (well-defined, one per excluded record)

- **X1 duplicate_or_version** — the same work as an included study under
  other metadata (registry record, book chapter, published version).
- **X2 family_redundant** — same experimental family, system lineage,
  benchmark or theorem line as an included study, and adds no new
  mechanism, no improver contrast, no contradiction and no stronger
  design than the family representative already in the corpus.
- **X3 not_primary** — survey, position/comment without data or formal
  result, editorial, news, scenario.
- **X4 off_axis** — does not inform any hypothesis H1–H4 through the seven
  axes (e.g. general-economics R&D with no AI/software link; psychology
  self-improvement; the words match, the topic does not).
- **X5 inaccessible** — full text not retrievable or not readable enough to
  apply the extraction form (abstract-only; failed OCR); per the standing
  rule, nothing is included on an abstract.
- **X6 identity_unresolved** — the record cannot be matched to a verifiable
  document (no registry hit with matching first author).
- **X7 domain_instance** — applies an already-included loop design to a
  niche domain (medicine, audio, RNA, trading, ...) without new evidence
  about the loop itself.
- **X8 superseded** — an included study of the same lineage reports the
  same phenomenon more completely or on stronger data.
- **X9 metadata_suspect** — registry record with implausible or
  inconsistent metadata that cannot be verified.

## Caps and tie-breaks

- Target: at most ~15 additions to the corpus from rounds 3–5 combined.
  If more pass the gate, keep, in order: all R1; then R3; then R2 ranked by
  how central the gap is to the ladder (improver > verification > substrate
  > economics > capability context); then at most 2 under R4.
- Peer-reviewed version preferred when both a preprint and a published
  version exist (cite the published one).
- Every decision carries its code and a one-line justification in the
  adjudication CSVs; the exclusion lists remain in the repository so any
  decision can be audited or reversed.

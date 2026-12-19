# Human adjudication worksheet

> **Status update (19 Dec 2026):** at the author's explicit instruction, items
> 2, 3 and 5 were adjudicated by an automated reviewer under the published
> relevance gate (`data/round5/SELECTION_CRITERIA.md`); the decisions live in
> `data/round3/adjudication.csv`, `data/coding/adjudication_coder3.csv` and
> `data/round5/`. The corpus is now 121 studies. Any row can be overturned by
> editing those files and re-running `make tables test`. Items 1, 4, 6 and 7
> still need a human.

Everything in this package that waits on a human decision, in the order the
v2 reviewer prioritized. Each item points at the exact artifact. Nothing
here was decided by automation: proposals are marked as proposals.

## 1. Semantic audit of the six direct studies (reviewer priority G16)

`results/direct_audit.md` checks all 71 manuscript claims about the six
direct studies against their sources (58 literal, 7 derived, 4 inconclusive,
2 divergences — both already fixed in the v3 draft). **To do:** read the six
blocks, confirm the two fixes (Surina/transfer attribution; SpecRSI weights
cell), and rule on the 4 inconclusive rows (mostly "not replicated" claims
that sources cannot settle). This is the audit's preparation for, not a
substitute of, the human review the parecer requires.

## 2. Blind-coding disagreements (G2)

`results/blind_coding_agreement.json` lists every disagreement between the
published coding and the blind third coder, by field:
stratum 30, direction 37, axis 29, hypothesis 23, evidence type 5.
**To do:** adjudicate at least the stratum disagreements that involve D
(direct) — the blind coder saw a direct contrast where the published coding
has I/C in several studies (e.g. yuan2024selfrewarding, silver2017alphazero,
zhang2025dgm, robeyns2025sica, lu2026rsiopt, stroganov2026modify) and these
change the paper's central count of six direct studies if accepted. The
published codes were deliberately left unchanged pending this adjudication.

## 3. Round-3 inclusion candidates (G8)

`data/round3/screening.csv` + `notes/r3_extractions.md`: 24 inclusion
candidates with extraction forms. **To do:** decide inclusion for v3 or defer
(the reviewer says the human audit above has priority over corpus growth).
Special cases flagged by the screeners:
- `r1_yudkowsky_2013` — candidate identity only (IEM vs the Tiling Agents
  draft already in the corpus);
- `r1_yampolskiy_2015` — the retrieved arXiv paper is distinct from the
  corpus study `yampolskiy2015limits` but overlaps it in content
  (double-counting risk);
- `r1_lawsen_2025` — borderline with the "comment without results" exclusion;
  it is also one side of an opposed pair with `r1_shojaee_et_al_2025`;
- `r1_good_1965` — scanned source, OCR covers pp. 31–33 only;
- `r1_erdil_and_besiroglu_2023` — borderline with the secondary-source
  exclusion; the inclusion case rests on its original derivations.

## 4. Numeric audit follow-ups

`results/numeric_audit_extension_notes.md`: confirm the liu2024lost
versioning correction (check Figure 5 of the TACL version, or cite the arXiv
version explicitly). The v3 draft already carries the text-verifiable claim.

## 5. Round-4 search triage (G1)

`data/round4/triage.csv`: title-level proposals over the 875 raw registry
hits — 363 candidate_fulltext (within-batch duplicates flagged in the
reason field), 142 unclear, 366 irrelevant (each with a reason category),
4 already_in_corpus (registry/book versions of included studies, among them
the CRC chapter version of `yampolskiy2015limits`). **To do:** spot-check
the "irrelevant" calls, then decide whether the candidate + unclear set
(~505 titles, fewer after cross-batch deduplication) enters a full-text
screening round; the screeners' "most promising" shortlists are in their
reports and include several works squarely on the review's axes (e.g. the
Red Queen Gödel Machine, ReST, Strong Model Collapse, Toby Ord's dynamics
of intelligence explosions, EXP-Bench, RSIGym).

## 6. Declarations and policy (author only)

- State who wrote the v1/v2 pareceres (Declarations section).
- Author funding and conflicts of interest.
- arXiv CS policy (31 Oct 2025): review/position papers need peer-review
  acceptance evidence before posting.
- Journal choice determines the P2 supplement split (which long tables move
  to supplementary material).

## 7. Certainty grading

`results/grade_proposal.md` drafts an adapted-GRADE certainty rating per
level, clearly marked as an AI proposal. **To do:** ratify, amend or discard;
only a ratified grading may enter the manuscript.

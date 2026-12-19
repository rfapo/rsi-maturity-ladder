# Adapted GRADE certainty grading — AI-PROPOSED DRAFT, pending author ratification

Status: proposal by an automated reviewer (19 Dec 2026), drafted from the
coded corpus and the v2/v3 synthesis. It is NOT in the manuscript and must
not enter it unless a human ratifies or amends it. GRADE was designed for
clinical evidence; the adaptation below keeps its five rating-down domains
and its four certainty levels, and rates the certainty of the EXISTENCE
claim at each ladder level (not of any effect size).

Domains per level: risk of bias (RoB), inconsistency (Inc), indirectness
(Ind), imprecision (Imp), reporting/publication bias (Rep).
Start: experimental evidence starts High; modelling/estimates start Low
(observational analogue). Each serious concern rates down one step.

| Level | Start | RoB | Inc | Ind | Imp | Rep | **Proposed certainty** | Basis |
|---|---|---|---|---|---|---|---|---|
| L0 assisted automation | High | −1 serious (self-report; one RCT contradicts perceived speedup; key external assessment rests on redacted data) | −1 serious (2× lab estimate vs 19% slowdown RCT) | not serious | not serious | serious but already counted in RoB | **Low** | becker2025rct, metr2026anthropic, anthropic2026index, openai2026jagged |
| L1 product self-improvement | High | not serious (held-out gains in several independent systems) | not serious (direction consistent across ADAS, DGM, Hyperagents, AIDE²) | −1 serious (gains shrink outside evolution benchmarks; evaluator gaming documented) | not serious | not serious | **Moderate** | hu2025adas, zhang2025dgm, zhang2026hyperagents, srikanth2026aide2 |
| L2 improver gain | High | −1 serious (information to arms not controlled in the best-known contrast; few runs) | −1 serious (three positive systems vs one multi-model null; prompt sensitivity) | not serious | −1 serious (small effects, wide CIs, five runs/seeds typical) | not serious | **Very low–Low** | zelikman2024stop, li2026errorbooks, xu2026specrsi vs surina2026waiting |
| L3 sustained gain | High | −1 serious (single unreplicated report; authors' own task suite) | −1 serious (every other per-round series shrinks or turns irregular) | −1 serious (design does not identify g_k — product trajectory, not improver advantage) | −1 serious (no interval on the trajectory contrast) | — | **Very low** | xu2026specrsi vs tab:rounds series |
| L4 accelerated gain | — | — | — | — | — | — | **No evidence** (untested: no study reports g_{k+1}−g_k on a declared scale) | synthesis §H3 |
| L5 supercritical regime | Low (model-based) | −1 (parameters set by judgement in the main calibrations) | −1 (estimates of r on both sides of 1) | −1 (no link from measured D(k) to λ, β) | counted in Inc | — | **Very low** | besiroglu2024returns, cunningham2026economics, jones2026rsi, whitfill2025compute |

Notes for the adjudicator:
1. The table rates certainty that the level's phenomenon EXISTS as defined;
   for L4 "no evidence" is not "evidence of absence".
2. The v2 synthesis table's qualitative column (Alta/Alta/Moderada/Baixa/
   Muito baixa/Muito baixa) is close to this proposal except at L0, where
   GRADE's handling of self-reported and redacted evidence rates down
   harder. The author should decide which reading to defend.
3. If the blind-coding adjudication (ADJUDICATION.md §2) changes the set of
   direct studies, L2 and L3 must be re-rated.

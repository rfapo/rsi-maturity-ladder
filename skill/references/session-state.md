# STATE of the v2 refactor (keep this file current; it survives context loss)

Request (18 Dec 2026, 16:11 Recife): "Considere o que o revisor trouxe e a rsl complementar e refatore o paper".
Inputs (read-only originals):
- /mnt/user-data/uploads/13caa2c3-Parecer_Cientifico_RSI_Rodrigo_Paiva.pdf  (review, 9 p., 48/100, Reject & Resubmit, gaps G1-G9)
- /mnt/user-data/uploads/6532bc29-RSL_RSI_Segunda_Avaliacao.md  (round R2 by ChatGPT: audit + complementary search, matrix of 81, search log)

v1 deliverable (do not overwrite): /mnt/user-data/outputs/rsi-systematic-review.pdf + ...-arxiv-source.zip
v1 project: /home/claude/rsi-paper (main.tex, sec/, tables/, figures/, data/, dist/, tools/flatten.py, tools/build_dist.sh)
v2 project: /home/claude/rsi-paper/v2  (copy of v1 sources, edited there)

## Decisions taken (told to the user at the start)
1. Reposition: framework of RSI maturity (L0-L5, H1-H3, operational metrics) + structured evidence map; drop the label "systematic review of 81 studies".
2. Fix maths: G3 (r>1 only for the supercritical level; thresholds beta-lambda=1 and lambda=beta), G4 (selection inflation = diagnostic; audited gain tested against its own null), G5 (substrate condition by update mechanism).
3. Replace vote counting by synthesis per hypothesis and evidence stratum; keep both codings (R1 = Claude direction/strength, R2 = ChatGPT proximity D/I/C/T/M); no kappa between them.
4. Read every new work at the source before including it; verify at the source what the review and R2 assert.
5. Not deliverable by me: independent human review, kappa, paid databases. State as pending in the paper.

## Rules that bind
- User: "extremamente rigoroso, não invente, só referências reais"; "leia os papers antes de considerar".
- Never claim human or blind double review. Do not reconstruct v1 search strings from memory.
- Numbers from research data: compute in Claude Science cells (submit), not in the shell.
- Figures: sci-core-figure-style helpers, # Shows / # Methods blocks, check_figure, look at the render.
- Before compiling LaTeX that contains uploaded text: open skill claude-science:tex-to-pdf.
- Reply: Portuguese, short (mobile), Coverage paragraph, list of sent files last.

## Progress log
- [16:2x] Plan fixed, tasks #15-#21 created.
- [16:5x] Read: review, R2, all v1 sections. Round-2 reading DONE for 26 new studies (see notes/v2_extractions.md) + 4 screened out + 1 overlap + 1 not retrieved.
- New corpus = 81 + 26 = 107. New included keys to create: surina, li(errorbooks), specrsi(xu), rsiopt(lu), metan(kim), rsimaster(du), reproboundary(sun), star(zelikman2022), spin(chen2024), synpo(dong), stargate(andukuri), rise(qu), selfrefine(madaan), reflexion(shinn), huang2023, proco(wu), stav2026, zhang2026selfcorr, ssc(gallego), fu2025, feng2024, yi2025, nakamura2026, stroganov2026, gumbau2026, yampolskiy2015.
- Traceability audit done (95.4% verbatim; 3 values to correct: Sanderson x2, Thompson x1). SICA row to correct (0.17 -> peak 0.53 at iter 14, 0.51 at iter 15).
- Publication audit in progress via OpenAlex (one fetch per round): 9 upgrades so far.
- NEXT: finish OpenAlex checks; build master CSV studies_v2 (strata, hypothesis, family, status); figures; rewrite LaTeX (title: "On the Viability of Recursive Self-Improvement in AI: A Maturity Ladder and a Structured Evidence Review"); open skill tex-to-pdf before compiling; build; deliver PDF + zip (v2 names).
- DO NOT call GetTask (duplicates output); use await with runId.

## PROGRESS LOG (end of the refactor, 18 Dec 2026)
- v2 DELIVERED: /mnt/user-data/outputs/rsi-maturity-ladder-v2.pdf (60 pages) and rsi-maturity-ladder-v2-arxiv-source.zip (tex, bbl, refs.bib, README, figures/, anc/ with 9 CSVs). v1 files left untouched.
- Title: "On the Viability of Recursive Self-Improvement in AI: A Maturity Ladder and a Structured Evidence Review" (version 2).
- Final numbers: 107 studies (81 + 26); strata D 6, I 44, C 32, T 24, M 1; direction S 18, M 52, A 31, N 6; peer review confirmed 58 (43 round 1, 15 round 2); publication audit 39 OpenAlex records read, 26 with a venue (18 round 1, 8 round 2), Thompson = workshop (not counted), Kalai -> Nature 2026 (retitled) and Luo -> IEEE TASLP 2025 confirmed in Crossref; numeric audit 124/130.
- Late source re-reads (PDF text): Zhang 2609.35832 whole; Gumbau 2606.28639 intro + main theorems + discussion; Stroganov results; Meta^n results + limitations; Yi 2510.16657 abstract, Thm 3.1/4.1, experiments (VAE 40 rounds, FID 21.17 vs 17.56; SmolLM2-135M 15 rounds); Feng 2406.07515 abstract + Thm 4.2 (single round). Text corrected accordingly (verified retraining CAN improve up to the verifier's knowledge).
- Build: tex-to-pdf sandbox (cs-bridge latex build) in /tmp/tex.*; .bbl recovered from the sandbox log (readline dump) and validated by a build that inputs it (identical pdftotext).
- Generator code: .cache/v2_code/gen_v4.py (+ cell37_master.py); inputs in .cache/v2_inputs (new_studies.json updated, pub_audit_more.json, pub_audit_notes.json).
- NOT done / open: no human review, no kappa, no paid databases; round-1 search irreproducible; 29 round-1 records never opened; OpenReview record 43 not retrieved; the Request-2 doc (Claude Docs) still has the old errors.
- User must: say who wrote the parecer (Declarations); funding/conflicts; arXiv CS rule covers review articles AND position papers.

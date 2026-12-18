# v2 extraction notes (round 2). Source of each line: the paper itself, read on 18 Dec 2026.
# "acct" = read through the fetch tool's account of the full text; "text" = checked in the PDF/HTML text.

## Registry check (arXiv API, 18 Dec 2026): all 23 new arXiv ids named by R2 and the review exist with the titles given.
Saved: .cache/v2_inputs/arxiv_new_records.json ; title lookups in arxiv_title_lookup.json
- candidate 11 of R2 = arXiv:2610.38266 (Han +8, "Recursive Self-Improvement in Physical AI: Mechanisms, Evidence, and Evaluation")
- candidate 46 of R2 (RISE) = arXiv:2407.18219 (Qu +3)
- candidate 25 of R2 ("When, Where, and How Experience Becomes Structure") NOT found on arXiv by title.
- Fu et al. NeurIPS 2025 NOT found on arXiv by title; read from the NeurIPS proceedings PDF.

## R2 matrix (81 rows) parsed -> .cache/v2_inputs/r2_matrix.json. R1 codes transcribed by R2 == v1 data (0 mismatches).
R2 proximity: D 3 (STOP, Hyperagents, AIDE2), I 29, C 26, T 22, M 1 (Chen). Base: V 19, B 4, R 58.
R2 search log: 54 rows = P 27, X 7, O 8, D 12 (matches R2's own counts).

## Surina et al. 2612.06167v1 (3 Dec 2026) "Waiting for Godel: Do Self-Improving Agents Improve at Improving?" [acct, first 100k of 261k chars]
- capability r(A) = mean benchmark reward on validation; edit gain g(B;A) = r(B^[A]) - r(B); editor advantage e(B;A,C) = g(B;A) - g(B;C) (Sec 3.2)
- same target, same target code, editing budget, history logs; multi-target editor swap: A0 vs evolved Ak, three independent edits each on m shared targets spanning archive reward range; logs only up to target generation (Sec 3.4)
- trajectory criterion g(A_{n+1};A_{n+1}) > g(A_n;A_n) (Sec 2)
- harness self-modification, weights fixed; editor models Kimi-K3, Kimi-K3.1-Pro, GLM-5.3-Flash, Claude Sonnet 5.5, Claude Opus 5.5 (Claude only as meta agent; GLM-5.3-Flash task agent); benchmarks Polyglot, Terminal-Bench 2.0, ARC-AGI-3; 20 generations (Polyglot, ARC-AGI-3), 10 (Terminal-Bench)
- self-modification improves validation performance for all five models (Sec 4.2, Fig 3); evolved editors do NOT consistently produce better edits than initial editors, even with explicit selection for editor advantage (Sec 4.3, Fig 4); evolved editors mostly use fewer tokens per edit
- Hyperagents ablation rerun: gap reproduced under the original prompt; narrows substantially when the starting prompt states where evaluation logs are (Sec 1, 4.4; prompt variants original / eval-path / explicit objective, App A.8)
- intro: local improvement in improving is "a prerequisite of sustained RSI" but does not establish persistence
- TODO numbers from Sec 4.3, 4.4, 6 (offset 100000+)

## Li et al. 2612.16674v1 (10 Dec 2026) "Better at Tasks, Better at Self-Improvement? ... Error Books" [acct]
- audit of HyperAgents (DGM-H) on IMO-GradingBench; both improvers start from the same format-repaired seed S1 (62.7% on IMO-Test; raw seed A_0 scores 0.0%)
- Part A: 50 generations, 5 runs per cell, n=100: M_T 58.8% vs M_0 53.2% = +5.6 pp, permutation p=0.0159, 95% CI [2.4, 8.8]; both end BELOW S1 (net -3.9 and -9.5 pp)
- Part B: 41 historical task-agent patches replayed on 157 unseen IMO-Confirm problems: Gain 16.3% vs 10.5% (p<0.0001); Loss (regressions) 17.8% vs 20.1% (p=0.1041); self-noise 13.0%; net -1.5 pp vs -9.6 pp; targeting 93.3% (14/15) vs 29.2% (19/65)
- Error Books (two ledgers: regressions to fix, gains to preserve); EB-Meta cuts excess loss by 90% on 4 unseen PR-HeldOut parents (+5.9 pp -> +0.6 pp); meta-evolution = 3 generations, pilot, one run per arm; 2 domains (peer review, IMO grading); models gpt-6.1-sol / gpt-6-luna
- limitations: needs verifiable labels; two domains; 3 generations; one backbone pairing
- TODO check definition of M_T / M_0 in the text

## Fu, Wang, Chen, Shen, Tao. NeurIPS 2025 "Self-Verification Provably Prevents Model Collapse in Recursive Synthetic Training" [acct, first 100k of 154k chars]
- G_t trained on labels sampled from G_{t-1}; verifier score log G_0(y|x), G_0 trained only on the initial real data; N candidates per input, keep those within margin gamma of the top score
- Thm 1: naive recursive training error can grow exponentially; Thm 2: real-data mixing (proportion alpha); Thm 3 (fully synthetic + self-verification): error bounded in T, exponential term vanishes if N > (1/C0) log(1/C0); Thm 4: Transformer LLM version w.p. >= 1-delta
- bounds stay flat in T: prevention of unbounded error growth; no theorem shows G_T better than G_1 or G_0. Verifier is anchored to the real-data model G_0.
- experiments only in App K (not read) -> do not cite experimental numbers

## RSI-Opt 2610.32026v1 (Lu +2) [acct]
- LLM weights, meta-agent instructions and evaluator fixed; evolves prompt, playbook, code library, decision cadence of an optimizer agent
- 9 single-GPU tasks: 3 training-suite, 3 held-out ML, 3 held-out PDE; 5 generations, 21 policies; final report on 3 fresh seeds
- Opus 5.5 (model used for evolution): training suite +10.48 -> +14.33; ALL HELD-OUT +5.22 -> +4.87 (no gain); GPT-5.5 with the transferred policy: held-out -0.36 -> +3.11 (task-balanced mean z-score)
- per checkpoint, training suite +10.48, +11.49, +13.91, +14.33; held-out ML +8.71, +9.75, +7.51, +8.23
- no matched-budget control; no acceleration claimed; tokens per run lower with RSI-Opt (e.g. Opus 5.63M -> 4.02M input tokens) but total cost of evolution not reported

## ReproBoundary 2612.03381v1 (Sun +5) [acct]
- 47 paper-reproduction tasks from 7 conferences (2025-2026); 9 model-framework configurations, 5 base models; 423 runs
- 101 runs (23.9%) meet the execution-success criteria; best configuration 53.2%; lowest 6.4%
- the account flags figures in Sec 1 (157 of 423; 61.7%) that differ from the tables -> use only the 101/423 figure (also confirmed by R2)
- budget per task: one H100, 24 h; 27 tasks reduced in scale

## STaR 2203.14465v2 (Zelikman, Wu, Mu, Goodman) [acct]
- GPT-J 6B; each outer iteration fine-tunes from the ORIGINAL pretrained model (not the previous iteration's) on rationales that reach the correct answer; ground-truth answers filter the rationales (and serve as hints in rationalization)
- arithmetic: 16 iterations, 89.5% vs 76.3% for direct fine-tuning without rationales; CommonsenseQA dev 72.5 vs 60.0 (GPT-J direct), GPT-3 direct 73.0; GSM8K test 10.7 vs 5.8
- venue to confirm (review says NeurIPS 2022)

## Surina et al. (continuation, chars 100k-200k) [acct]
- Sec 4.3: editor advantages positive in most configurations, vary by model and benchmark, not uniformly distinguishable from zero; both editors improve low-reward targets and can lower strong ones; no numeric table in text (Fig 4, 5; error bars +-1 s.e.)
- Sec 4.4 / Fig 6: Hyperagents vs fixed-editor ablation, medians over FIVE runs with 95% bootstrap intervals: large gap with original prompt (6a); gap substantially narrower with the evaluation-path sentence (6b); similar medians with the longer prompt that also states the objective (6c). NO numbers in text.
- Sec 6: stronger base models change which interventions an editor chooses; evolved harnesses mainly streamline execution; fewer tokens could speed iteration without raising per-edit gain; starting harness and its history shape headroom
- limits: fixed parent selection and evaluation tasks; small advantages do not rule out better improvers under broader self-modification; weights and hardware fixed; one positive instance is not a persistent loop; impact statement: not evidence that broader self-improvement is safe or impossible

## RSI-Master 2609.35561v2 (Du +12) [acct]
- ExpOS constrains experimental actions; reviewer-guided orchestration; PostTrainBench (7 tasks), base Qwen3-4B-Base, 12 h per run, one H100; comparison agents all driven by Kimi-K3
- mean of 7 task scores: RSI-Master 54.49; best baseline (Kimi Agent Swarm) 46.53; base model 28.06; official Qwen3-4B-Instruct 66.47 (ABOVE RSI-Master)
- hacking rates (Table 4): Claude Code 8.2% -> 4.7% with ExpOS; Codex 32.9% -> 10.5%; RSI-Master 0.0%; audit by a model with human rechecks, agreement not quantified
- number of runs not stated; number of rounds not stated; no improver-vs-predecessor comparison; human-guided continuation on AIME 2025 reached 26.67% vs 23.33% autonomous

## Huang et al. 2310.01798v2 "LLMs Cannot Self-Correct Reasoning Yet" (arXiv comment: ICLR 2024) [acct]
- intrinsic self-correction (no external feedback), max two rounds; GPT-3.5, GPT-4, GPT-4-Turbo, Llama-2-70b; GSM8K, CommonSenseQA, HotpotQA
- with ORACLE labels to stop: GPT-4 GSM8K 95.5 -> 97.5; CSQA 82.0 -> 85.5; HotpotQA 49.0 -> 59.0
- intrinsic (round1/round2): GPT-4 GSM8K 95.5 -> 91.5 / 89.0; CSQA 82.0 -> 79.5 / 80.0; HotpotQA 49.0 -> 49.0 / 43.0; GPT-3.5 CSQA 75.8 -> 38.1 / 41.8; Llama-2 GSM8K 62.0 -> 43.5 / 36.5
- multi-agent debate underperforms self-consistency at equal response counts (GSM8K: 83.0 with 9 responses vs 88.2)

## SPIN 2401.01335v3 (Chen, Deng, Yuan, Ji, Gu; arXiv comment: "In ICML 2024") [acct]
- self-play fine-tuning against own generations using only the existing SFT dataset (50k Ultrachat200k prompts); no new human or GPT-4 feedback
- base zephyr-7b-sft-full; iterations 0-3; Open LLM Leaderboard average: 58.14 -> 60.80 -> 62.12 -> 62.97 -> 63.16 (gains +2.66, +1.32, +0.85, +0.19; authors: approaches zero)
- Thm 5.2: optimum only when model distribution = target data distribution; authors: fixed human target distribution "imposes a ceiling"
- MT-Bench 5.94 -> 6.78

## Self-Refine 2303.17651v2 (Madaan +15) [acct]
- no weight update, no external feedback; same LLM generates, critiques, refines; up to 4 iterations; 7 tasks; GPT-3.5, ChatGPT, GPT-4
- GPT-4 base -> Self-Refine: dialogue 25.4 -> 74.6; code optimization 27.3 -> 36.0; math reasoning 92.9 -> 93.1 (+0.2); abstract: ~20% absolute on average
- across iterations (avg of 3 models): code opt 22.0, 27.0, 27.9, 28.8; constrained generation 29.0, 40.3, 46.7, 49.7: diminishing returns; not always monotone
- math: ChatGPT feedback says "everything looks good" on 94% of instances; with oracle feedback gains 5%+; Vicuna-13B could not produce usable feedback

## Reflexion 2303.11366v4 (Shinn +5) [acct]
- no weight update; verbal self-reflection stored in memory between trials; feedback: environment binary signal (exact match on HotPotQA), heuristics (AlfWorld), self-generated unit tests (programming)
- HumanEval Python pass@1 91.0 vs 80.1 (GPT-4); MBPP Python 77.1 vs 80.1 (lower); AlfWorld 130 of 134 tasks in 12 trials; WebShop: no significant gain, stopped after 4 trials
- limits: local minima, memory window, reliance on self-evaluation; false-positive tests 16.3% on MBPP vs 1.4% HumanEval

## SynPO 2410.06961v1 (Dong +4) [acct]
- weights updated with SimPO on self-generated prompts and "improved" responses (chosen) vs original (rejected); seed = 18k pairs with GPT-4 Turbo completions; filtering with PairRM/ArmoRM scorers (external models)
- Mistral-7B and Llama3-8B; FOUR iterations; AlpacaEval 2.0 LC win rate Mistral: 6.6 -> 13.3 -> 25.7 -> 31.7 -> 34.0 (step gains +6.7, +12.4, +6.0, +2.3); Open LLM avg 58.20 -> 61.39

## STaR-GATE 2403.19154v3 (Andukuri +3) [acct]
- questioner mistral-7b-instruct fine-tuned on its own simulated conversations filtered by log-prob of a GOLD response from a GPT-4 oracle that sees the persona; 3 iterations; win rate peaks at 72% after two iterations; depends on gold responses

## RISE 2407.18219v2 (Qu +3) [acct]
- fine-tunes on multi-turn rollouts with reward-weighted regression; improved responses from a stronger teacher or own best-of-N; reward = binary correctness check; Llama2-7B, Llama3-8B, Mistral-7B on GSM8K and MATH; 2 training iterations shown; 5 turns at test
- Llama2 GSM8K w/o oracle: 37.3 (turn 1) -> 55.0 (turn 5) at iteration 2; 50.7 at iteration 1

## Feng et al. 2406.07515v2 "Beyond Model Collapse: ... Requires Verification" [acct, first 100k of 532k]
- theory: Gaussian mixture + linear classifier, linear generator and linear pruner; Thm 4.2: sharp phase transition at breakdown point p* = 1/(1+psi/phi) in the infinite-sample limit; no pruning p*=1/2, oracle pruning p*=1
- experiments: transformers computing eigenvalues; selection among beams raises accuracy (20.2% greedy vs 60.4% with beam 50, all beams); single-round selection in the visible text (multi-generation not seen)

## Yi et al. 2510.16657v3 "Escaping Model Collapse via Synthetic Data Verification" [acct, first 100k of 541k]
- linear regression; external verifier (a human or a better model) that knows theta* only through a ball around theta_c; binary feedback
- near term: verified retraining can lower MSE if verifier bias is small (Thm 3.1); long term: iterates converge to the verifier's knowledge centre theta_c unless the verifier is unbiased; gains plateau and may reverse (Thm 4.1, statement not seen in full)
- experiments: linear simulations and a VAE on MNIST, 40 retraining rounds (numbers not seen)

## ProCo 2405.14092v3 (Wu +5; arXiv comment: EMNLP 2024) [acct]
- masks a key condition and checks it against the answer; no external feedback; GPT-3.5: +6.8 EM on four open-domain QA sets, +14.1 accuracy on three arithmetic sets, +9.6 on CSQA versus Self-Correct

## Meta^n 2608.24735: arxiv.org rate-limited twice by the fetch service -> read from PDF text in a cell.

## CORE-Bench 2409.11363v2 [acct] -> SCREENED OUT in round 2: computational reproducibility across CS (37 of 90 papers), social science and medicine; no AI-R&D-specific result (best agent 21.48% on hard tasks). Reason: not specific to AI R&D.
## SSC 2507.18742v1 (Gallego; arXiv comment: accepted to SCALR workshop @ COLM 2025) [acct]
- in-context reward hacking on injected specification flaws: 59% (creative writing, 5 models, 48 tasks each) and 69% (coding, 2 models, 8 tasks each); after self-correction of the specification 3.2% (-92%) and 0%; LLM judge for quality; flaws are artificial
## Stav et al. 2606.23196v1 "When Does Intrinsic Self-Correction Help?" [acct]
- 5 models, 6 benchmarks; intrinsic SC helps most on verifiable tasks: SAT errors fall by 65.66% on average; SC gain correlates with verifiability rho=0.65 (p<0.001) and reasoning rho=0.54 (p=0.007); hurts e.g. Claude Haiku 4.5 on Codenames (revises ~99% of turns)
## Gumbau Mezquita 2606.28639: ar5iv holds an EARLIER version under another title ("The Undecidability of AGI Alignment"); v4 must be read from the PDF.
## OpenReview EEc4Pn2GSa (R2 candidate 43): fetch failed (client_error) -> try forum page once; else "not retrieved".
## Nakamura et al., Findings of EACL 2026, pp. 4107-4113 "Demystifying Mixed Outcomes of Self-Training: Pre-training Analyses on Non-Toy LLMs" [acct, whole paper]
- OLMo-2 7B and 13B; recursive continual pre-training on self-generated text, up to 3 rounds, 1B synthetic tokens per round
- naive self-training does not improve perplexity or downstream scores: 7B average 59.9 -> 58.6 (K=0, R=3); 13B 65.3 -> 63.6; control with real data 60.6 vs 59.7 synthetic (R=1); perplexity filtering gave no gain; authors attribute reported self-improvement to human-designed pipelines
## Yampolskiy, AGI-15 "On the Limits of Recursively Self-Improving AGI" [acct, whole paper]: conceptual argument; physical and complexity limits, diminishing returns (cited models), "RSI Convergence Theorem" offered as a hypothesis; states "The mere possibility of recursively self-improving software remains unproven"; no data, no new theorem.
## Steunebrink, Thorisson, Schmidhuber "Growing Recursive Self-Improvers" (AGI-16 by inference) [acct]: conceptual proposal (EXPAI), states that no experimental results are discussed -> SCREENED OUT (proposal without results).

## TEXT CHECKS in source PDFs (pdftotext, .cache/v2_text/<id>.txt), 18 Dec 2026
- Li et al.: M_T = evolved meta-agent, M_0 = un-evolved baseline; "+5.6 pp, p = 0.0159, confirming real meta-improvement"; "Meta-improvement exists, yet both agents regress"; S1 = 62.7% [text OK]
- Surina: "the selected editor A_k and the initial editor A_0 each perform three independent edits, starting from fresh copies of the target under the same editing budget" [text OK]; no numeric values for Fig 4/6 in the text
- Hyperagents 2603.19461: imp@50 = 0.630 (DGM-H w/o self-improve from a transfer hyperagent) vs 0.0 (from the initial agent) on IMO-level grading test tasks; 200 iterations: 0.640 (CI 0.550-0.720) vs 0.610 (CI 0.510-0.680), "not statistically significant (p > 0.05)", selection of best agents by validation score [text OK]. NOTE 0.630 is also the static baseline score in paper review (coincidence).
- AIDE2 2609.26457: arms' averages end at 0.780 (AIDE47 as outer-loop agent) and 0.782 (AIDE_human); authors: no obvious degradation in AIDE47's ability to drive the run [text OK]
- SICA 2504.15228 Table 1, SWE-Bench Verified subset column: iter 0 = 0.17, iter 1 = 0.14, iter 14 = 0.53 (peak), iter 15 = 0.51 (last). Abstract "17% to 53%" is the peak, not the last iteration. -> correct the evidence-table row.
- AlphaEvolve 2506.13131: "average 23% kernel speedup ... and a corresponding 1% reduction in Gemini's overall training time" [text OK]
- Ho et al. 2403.05812 (arXiv version): median doubling time for effective compute 8.4 months, 95% CI 4.5 to 14.3 [text OK, arXiv version]; abstract "halved approximately every 8 months, 95% CI around 5 to 14"
- Cunningham 2609.15802: condition met if one ECI unit gives at least 15% higher AI R&D productivity; "rough back-of-the-envelope calculation ... around 9% since the launch of coding agents" [text OK] -> describe 9% as a back-of-the-envelope estimate, not a ceiling
- STOP 2310.02304: 3SAT 0% / 21.2% / 75.1% [text OK]; HGM 2510.21614: 56.7 (+16.7) on SWE-Verified-60, 517 hours [text OK]

## Meta^n 2608.24735v2 (Kim +3; arXiv comment "Accepted to NeurIPS 2026") [text: abstract, setup, limitations]
- fixed meta-operation Omega applied repeatedly to its own products (traces + code of the stack below); the operator never changes; LLM weights frozen; two backbones (Gemma 4 31B-IT, GPT-5.2), three seeds; eight benchmark families; realized depths 2 to 6; outperforms prior self-improving agents on all eight; on ARC-AGI-2 it alone scores above zero
- authors' limitation: same model at base and at every Omega call; conditioning rather than code transfer carries most of the lift

## SpecRSI 2610.16491v2 (Xu +13) Sec 4.4 "Learning effectiveness (RQ3)" [text]
- two levels: inner search over agent edits (VATS), outer improver learning (GVO) with the real evaluator (contract) fixed; held-out scores never used in search selection; five seeds
- same start, paired: GVO-updated improver raises gain from 5.7 to 6.9 pp; paired improvement 1.20 pp (95% CI [1.112, 1.288]), positive in all five seeds (Table S2)
- factorial: GVO adds 0.80 pp under greedy search and 1.30 pp under VATS; full SpecRSI beats greedy+frozen improver by 2.00 pp at 19.5% lower total token cost incl. training
- 20 rounds from previous-output starts: cumulative gain 42.1 pp (updated SpecRSI) vs 29.6 pp (updated MetaRSI) vs 21.2 pp (frozen SpecRSI); "positive mean per-round gains throughout rounds 2-20" (Fig 7B); acceleration not claimed
- tasks: 5 scientific optimisation tasks, 4 agent-system benchmarks, plus code/prompt/workflow settings; no Limitations section found
- names other systems not read here: MetaRSI (Tan et al. 2026), Janus (Liu et al. 2026), FlashEvolve (Hu et al. 2026)

## Stroganov 2611.01304v1 [text: abstract, limitations]: 54 experiments, six models, self-modification of own system prompt; convergence tied to model identity (Claude models 100% of runs; GPT-4o 11%, one run 101 iterations); authors: "No external standard. Every measurement in the study is internal to the models"
## Zhang 2609.35832v1 [text: abstract]: intrinsic self-correction, 29 open-weight LLMs, BoolQ/GSM8K/Corr2Cause; e.g. Llama-3.1-8B +25.5 pp on GSM8K while 19.1% of initially correct answers become wrong
## Gumbau Mezquita 2606.28639v4 [text: abstract]: one self-modification step = total computable transformation of code; preservation of safety across the step is at least as hard as the halting problem when the transformation reads the code; persistence along the trajectory can be one level higher in the arithmetical hierarchy; always-answering certification only for transformations of restricted expressivity. About certification of safety, not capability.
## Han et al. 2610.38266 (R2 candidate 11): a survey of embodied systems ("A comprehensive list of studies in this survey") -> SCREENED OUT (secondary source).
## R2 candidate 25 "When, Where, and How Experience Becomes Structure": a survey organising 40 studies (preprints.org 202611.0261; OpenReview X8epsNeCZk) -> SCREENED OUT (secondary source), identified by web search.
## R2 candidate 86 (Anthropic "reward tampering" page) = Denison et al., arXiv:2406.10162 = study already in the corpus -> OVERLAP.
## R2 candidate 43 (OpenReview EEc4Pn2GSa): two fetch attempts failed (client error, server error) -> NOT RETRIEVED.
## Publication-status route that works: WebFetch of https://api.openalex.org/works/doi:10.48550/arXiv.<id>?select=title,ids,best_oa_location,locations
- Promptbreeder: OpenAlex lists "Proceedings of the 41st International Conference on Machine Learning" (PMLR v235, fernando24a) -> ICML 2024 CONFIRMED.

## PUBLICATION AUDIT via OpenAlex record of the arXiv DOI (WebFetch, one at a time; rate-limited)
CONFIRMED peer-reviewed venue (was "preprint" in v1):
- Promptbreeder 2309.16797 -> ICML 2024 (PMLR v235)
- HGM 2510.21614 -> ICLR 2026
- RE-Bench 2411.15114 -> ICML 2025 (Proc. 42nd ICML)
- MLGym 2502.14499 -> COLM 2025
- Toledo et al. 2507.02554 -> NeurIPS 2025 (Advances in NeurIPS 38)
- Gerstgrasser 2404.01413 -> COLM 2024
- Alemohammad 2307.01850 -> ICLR 2024
- Ho et al. 2403.05812 -> NeurIPS 2024 (Advances in NeurIPS 37)
- Panickssery 2404.13076 -> NeurIPS 2024
arXiv only in OpenAlex: SICA 2504.15228
STILL TO CHECK (one per round): AZR 2505.03335; PaperBench 2504.01848; AI Scientist 2408.06292; AI Scientist-v2 2504.08066; Becker 2507.09089; Kazdan 2410.16713; Luo 2308.08747; ImpossibleBench 2510.20270; Bondarenko 2502.13295; Denison 2406.10162; Chen CoT 2505.05410; Xu 2401.11817; Kalai 2509.04664; Peng 2402.08164; Sanderson 2505.04075; Thompson 2007.05558; Si 2506.20803; Zhu 2506.01372; Whitfill 2507.23181; Hyperagents 2603.19461; PostTrainBench 2603.08640; NEW: STaR 2203.14465; Self-Refine 2303.17651; Reflexion 2303.11366; SynPO 2410.06961; STaR-GATE 2403.19154; RISE 2407.18219; Feng 2406.07515; Yi 2510.16657
From arXiv comments (author statements): Huang 2310.01798 ICLR 2024; SPIN ICML 2024; ProCo EMNLP 2024; Meta^n NeurIPS 2026 (accepted); SSC workshop (SCALR@COLM 2025). Nakamura: Findings of EACL 2026 (ACL Anthology). Fu: NeurIPS 2025 (proceedings PDF). Yampolskiy: AGI-15.

## NUMERIC TRACEABILITY AUDIT (cell run_gm7h1p...; file .cache/v2_inputs/traceability_numeric.csv)
- 65 of 81 round-1 studies have arXiv PDF text; 130 quoted values (decimal, thousands or >=3 digits) checked; 124 (95.4%) found verbatim; 6 not found:
  - Si et al.: 1.98 and 0.63 = rounding of 1.976 and 0.628 in Table 5 -> consistent
  - Gerstgrasser 1.64 = our own evaluation of pi^2/6 -> derived
  - Sanderson 3.48 and 1.80: NOT in the current arXiv PDF; the abstract gives "combined CEG up to 3.5x" for compute-independent advances -> correct the row
  - Thompson 13.9 (and "ninth power", 1,058 papers = arXiv v1 of 2020): current PDF gives implied polynomial scaling factors with other values (e.g. 12.1, CI 10.6-14.1) -> re-read and correct with version stated
- 16 studies (web reports, journals) not covered; 21 studies had no checkable value.

## ROUND-1 RECORDS NEVER OPENED (29): probable identity inferred in round 2 from "first author (year)", checked by title in the arXiv registry (file unretrieved_identified_arxiv.json)
FOUND: Zoph&Le 1611.01578; Huang 2022 = 2210.11610 (LMSI); Kirsch&Schmidhuber 2212.14392; Jiang 2025 = 2502.13138 (AIDE); Lange 2025 = 2509.19349 (ShinkaEvolve); Si 2024 = 2409.04109; MLRC-Bench 2504.09702; Bertrand 2310.00429; Skalse 2209.13085; Kalai&Vempala 2311.14648; Merrill&Sabharwal 2207.00729; Lawsen 2506.09250; Everitt 1605.03142; Erdil&Besiroglu 2309.11690; Hernandez&Brown 2005.04305
NOT VERIFIED/AMBIGUOUS: Shojaee 2025; Turpin 2023 (title query failed); Huang 2023 (two candidates); Pan 2024 (two candidates); Chan 2026; Halperin 2024; Yampolskiy 2015 (two 2015 papers; the AGI-15 one was read in round 2); non-arXiv: Romera-Paredes 2023, Chalmers 2010, Good 1965, Yudkowsky 2013, Trammell&Korinek 2023, Davidson 2023, Fallenstein&Soares 2014

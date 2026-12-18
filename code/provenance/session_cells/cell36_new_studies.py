import json, re, os, pathlib
W = pathlib.Path(os.environ["CS_WORKDIR"]); C = W/".cache"/"v2_inputs"
t = src_text("2505.04075"); m = re.search(r"compute-dependent advance", t); print("Sanderson abstract:", t[m.start()-420:m.start()+330] if m else None)

# Each new study: key, label, axis, arXiv id or other source, stratum (our coding), hypothesis, direction, type, family, read mode, design, result, caveat
N = []
def add(key, label, axis, src, stratum, hyp, direction, etype, family, read, design, result, caveat):
    N.append(dict(bibkey=key, label=label, axis=axis, source=src, stratum=stratum, hypothesis=hyp, direction=direction, evidence_type=etype, family=family, read_mode=read, design=design, result=result, caveat=caveat))
# ---- axis 1
add("surina2026waiting", "Surina et al.", 1, "arXiv:2612.06167", "D", "H1", "M", "E", "surina", "account+text",
    r"Editor swap: initial and evolved editors edit the same targets under the same budget and logs; five models, three benchmarks, 10 or 20 generations",
    r"Self-modification raises validation reward for all five models; evolved editors do not consistently produce better edits than the initial ones, and mostly use fewer tokens per edit",
    r"Improver compared: yes. No numeric table of editor advantage in the text; the gap reported by Hyperagents narrows when the prompt states where the evaluation logs are (five runs); weights fixed")
add("li2026errorbooks", "Li et al.", 1, "arXiv:2612.16674", "D", "H1", "M", "E", "hyperagents", "account+text",
    r"Same-start audit of Hyperagents on IMO grading: evolved against un-evolved meta-agent, 50 generations, 5 runs per cell; replay on 157 unseen problems",
    r"Evolved meta-agent 58.8\% vs.\ 53.2\% ($+5.6$ points, $p=0.0159$, 95\% CI 2.4--8.8), yet both end below the repaired seed (62.7\%); on unseen problems new solves 16.3\% vs.\ 10.5\%, regressions 17.8\% vs.\ 20.1\%",
    r"Improver compared: yes. A ledger of regressions cuts excess loss by 90\% on 4 held-out parents; three meta-generations, two domains, one model pairing, verifiable labels required")
add("xu2026specrsi", "SpecRSI", 1, "arXiv:2610.16491", "D", "H1", "S", "E", "specrsi", "text",
    r"Inner search over agent edits and outer learning of the improver, with the evaluator fixed; five seeds; held-out scores unused in selection",
    r"From the same starting agent the updated improver raises gain from 5.7 to 6.9 points (paired difference 1.20, 95\% CI 1.112--1.288); over 20 rounds cumulative gain 42.1 points against 21.2 with a frozen improver",
    r"Improver compared: yes. Per-round gains positive in rounds 2--20, acceleration not claimed; own task suite, not replicated; no limitations section found")
add("lu2026rsiopt", "RSI-Opt", 1, "arXiv:2610.32026", "I", "H2", "M", "E", "rsiopt", "account",
    r"Prompt, playbook and code library of an optimizer agent, evolved for 5 generations; weights, meta-agent and evaluator fixed",
    r"Training-suite score $+10.48 \to +14.33$; held-out tasks $+5.22 \to +4.87$ with the model used for evolution and $-0.36 \to +3.11$ with another model",
    r"Improver compared: no (authors: a matched-budget control is missing). Held-out score peaks early; three final seeds")
add("kim2026metan", "Meta$^n$", 1, "arXiv:2608.24735", "I", "H2", "S", "E", "metan", "text (parts)",
    r"A fixed meta-operation applied repeatedly to its own products; realized depths 2 to 6; two backbones, three seeds",
    r"Outperforms earlier self-improving agents on all eight benchmark families; the only system above zero on ARC-AGI-2",
    r"Improver compared: no, the operator never changes by design. Same model at every level; most of the lift comes from conditioning, not code transfer")
add("zelikman2022star", "STaR", 1, "arXiv:2203.14465", "I", "H2", "M", "E", "star", "account",
    r"Weights (6B model), fine-tuned on its own rationales that reach the correct answer; 16 iterations on arithmetic",
    r"Arithmetic 89.5\% after 16 iterations vs.\ 76.3\% for direct fine-tuning; CommonsenseQA 72.5\% vs.\ 60.0\%",
    r"Improver compared: no. Each iteration restarts from the original model and filters with ground-truth answers")
add("chen2024spin", "SPIN", 1, "arXiv:2401.01335", "I", "H2", "M", "E", "spin", "account",
    r"Weights (7B model), by self-play against its own generations with a fixed supervised dataset; 4 iterations",
    r"Leaderboard average $58.14 \to 60.80 \to 62.12 \to 62.97 \to 63.16$: gains of 2.66, 1.32, 0.85 and 0.19",
    r"Improver compared: no. Authors: the fixed target distribution imposes a ceiling")
add("dong2024synpo", "SynPO", 1, "arXiv:2410.06961", "I", "H2", "M", "E", "synpo", "account",
    r"Weights (7B and 8B models), by preference optimization on self-generated prompts and self-improved responses; 4 iterations",
    r"AlpacaEval~2.0 win rate $6.6 \to 13.3 \to 25.7 \to 31.7 \to 34.0$: gains of 6.7, 12.4, 6.0 and 2.3",
    r"Improver compared: no. Seed data and filtering use external models; one benchmark declines")
add("andukuri2024stargate", "STaR-GATE", 1, "arXiv:2403.19154", "I", "H2", "M", "E", "stargate", "account",
    r"Weights (7B questioner), fine-tuned on its own simulated dialogues filtered by an oracle's gold response; 3 iterations",
    r"Preference win rate peaks at 72\% after two iterations",
    r"Improver compared: no. Depends on gold responses from a stronger model")
add("qu2024rise", "RISE", 1, "arXiv:2407.18219", "I", "H2", "M", "E", "rise", "account",
    r"Weights (7B--8B models), fine-tuned on multi-turn rollouts to improve an answer over turns; 2 training iterations",
    r"GSM8K, 7B model: 37.3\% at turn 1 to 55.0\% at turn 5 after the second iteration (50.7\% after the first)",
    r"Improver compared: no. Reward is a correctness check; improved responses come from a teacher or from best-of-$N$")
add("madaan2023selfrefine", "Self-Refine", 1, "arXiv:2303.17651", "I", "H2", "M", "E", "selfrefine", "account",
    r"Outputs only: the same model generates, criticizes and refines, up to 4 iterations; no weight update, no external feedback",
    r"About 20 points average gain over one-step generation on seven tasks; math reasoning $92.9 \to 93.1$",
    r"Improver compared: no. Diminishing returns over iterations; feedback says ``everything looks good'' on 94\% of math items; unusable with a 13B model")
add("shinn2023reflexion", "Reflexion", 1, "arXiv:2303.11366", "I", "H2", "M", "E", "reflexion", "account",
    r"Memory of verbal self-reflections across trials; no weight update; feedback from the environment or self-written tests",
    r"HumanEval pass@1 91.0 vs.\ 80.1; 130 of 134 household tasks in 12 trials",
    r"Improver compared: no. Lower than the baseline on MBPP (77.1 vs.\ 80.1); no gain on WebShop; false-positive tests 16.3\% on MBPP")
add("stroganov2026modify", "Stroganov", 1, "arXiv:2611.01304", "I", "H2", "M", "E", "stroganov", "text (parts)",
    r"Six models rewrite their own system prompt in a loop; 54 experiments, three instruction modes",
    r"Whether the loop stops depends on the model: two models declare convergence in 100\% of runs, one in 11\% (one run reaches 101 iterations)",
    r"Improver compared: no. Author: every measurement is internal to the models, with no external standard")
# ---- axis 2
add("du2026rsimaster", "RSI-Master", 2, "arXiv:2609.35561", "C", "context", "M", "E", "posttrainbench", "account",
    r"Agent system that post-trains a 4B base model under constrained experimental actions; 12 hours, one GPU",
    r"Mean of seven task scores 54.49 vs.\ 46.53 for the best agent baseline; base model 28.06; official instruction-tuned model 66.47",
    r"Number of runs not stated; hacking rate 0\% under its constraints against 8.2\% and 32.9\% for two unconstrained agents, audited by a model with human rechecks")
add("sun2026reproboundary", "ReproBoundary", 2, "arXiv:2612.03381", "C", "context", "A", "E", "reproboundary", "account",
    r"47 paper-reproduction tasks from seven conferences; nine model--framework configurations, 423 runs, 24 hours on one GPU each",
    r"101 of 423 runs (23.9\%) meet the execution criteria; best configuration 53.2\%, worst 6.4\%",
    r"27 tasks reduced in scale; figures in the paper's introduction differ from its tables")
# ---- axis 3
add("fu2025selfverification", "Fu et al.", 3, "NeurIPS 2025 proceedings", "I", "H2", "M", "T", "fu", "account (main text)",
    r"Theory of recursive training on fully synthetic labels filtered by the first, real-data model",
    r"Without filtering the error can grow exponentially; with enough filtered candidates per input the error stays bounded for any number of generations",
    r"No theorem shows a later generation beating the first; the verifier is anchored to the model trained on real data; experiments in an appendix not read")
add("feng2024beyond", "Feng et al.", 3, "arXiv:2406.07515", "I", "H2", "M", "T", "feng", "account (first part)",
    r"Theory (Gaussian mixture, linear classifier and pruner) and experiments on selecting synthesized data with a verifier",
    r"A sharp transition: below a breakdown point set by verifier quality, verified synthetic data preserve accuracy; above it they do not",
    r"Infinite-sample idealization; single round of selection in the part read")
add("yi2025escaping", "Yi et al.", 3, "arXiv:2510.16657", "I", "H2", "M", "T", "yi", "account (first part)",
    r"Linear-regression theory of retraining on synthetic data accepted by an external, imperfect verifier; simulations and an image model over 40 rounds",
    r"Verified retraining can lower error in the near term; in the long run the estimate converges to the verifier's own knowledge, so gains plateau and may reverse",
    r"Linear models; statement of the long-run theorem not read in full")
add("nakamura2026selftraining", "Nakamura et al.", 3, "ACL Anthology 2026.findings-eacl.213", "I", "H2", "A", "E", "nakamura", "account (whole paper)",
    r"Continual pre-training of 7B and 13B models on their own generated text, up to 3 rounds",
    r"No gain: average score $59.9 \to 58.6$ (7B) and $65.3 \to 63.6$ (13B) after three rounds; real data give 60.6 against 59.7 for synthetic",
    r"Models far smaller than frontier systems; authors attribute reported self-improvement to human-designed pipelines")
# ---- axis 4
add("gallego2025ssc", "Gallego", 4, "arXiv:2507.18742", "I", "H2", "M", "E", "ssc", "account",
    r"Test-time self-correction of a flawed specification before answering; five models (48 tasks each) and two coding agents (8 tasks each)",
    r"Exploitation of injected flaws falls from 59\% to 3.2\% in writing tasks and from 69\% to 0\% in coding",
    r"Flaws are injected artificially; quality scored by an LLM judge; workshop paper")
# ---- axis 5
add("huang2023selfcorrect", "Huang et al.", 5, "arXiv:2310.01798", "C", "context", "A", "E", "huang", "account",
    r"Intrinsic self-correction (no external feedback), two rounds, four models, three reasoning benchmarks",
    r"Accuracy falls: GPT-4 on GSM8K $95.5 \to 91.5 \to 89.0$; with oracle labels to stop it rises to 97.5",
    r"Reasoning tasks only; 200-question samples for three of the models")
add("wu2024proco", "Wu et al.", 5, "arXiv:2405.14092", "C", "context", "S", "E", "proco", "account",
    r"Self-verification by masking a key condition of the question and solving for it; no external feedback",
    r"Against the self-correction baseline with GPT-3.5: $+6.8$ exact match on four QA sets, $+14.1$ accuracy on three arithmetic sets",
    r"Short problems with numeric or entity answers; English only")
add("stav2026selfcorrection", "Stav et al.", 5, "arXiv:2606.23196", "C", "context", "M", "E", "stav", "account",
    r"Intrinsic self-correction on six benchmarks with five models",
    r"Helps where answers are verifiable (errors on satisfiability problems fall by 65.66\% on average; correlation with verifiability 0.65) and hurts in some games",
    r"Greedy decoding only; no open-ended tasks; task properties scored by LLM judges")
add("zhang2026revisions", "Zhang", 5, "arXiv:2609.35832", "C", "context", "M", "E", "zhangsc", "text (abstract)",
    r"Intrinsic self-correction across 29 open-weight models on three benchmarks, tracking correct-to-wrong and wrong-to-correct transitions",
    r"Gains and harm coexist: one 8B model gains 25.5 points on GSM8K while 19.1\% of its initially correct answers become wrong",
    r"Only the abstract was checked in the text")
# ---- axis 6
add("gumbau2026unverifiability", "Gumbau Mezquita", 6, "arXiv:2606.28639", "T", "context", "N", "T", "gumbau", "text (abstract)",
    r"Computability analysis of certifying, in advance, that a safety property survives a step of self-modification",
    r"Preservation across one step is at least as hard as the halting problem when the step reads the code; an always-answering certifier exists only for transformations of restricted expressivity",
    r"Concerns certification of safety, not capability; only the abstract of version 4 was checked")
add("yampolskiy2015limits", "Yampolskiy", 6, "AGI-15 proceedings", "T", "H3", "A", "C", "yampolskiy", "account (whole paper)",
    r"Conceptual analysis of limits to recursively self-improving software",
    r"Argues for physical and complexity limits and diminishing returns; presents convergence as a hypothesis",
    r"No data and no new theorem; states that the possibility of RSI software remains unproven")
print("new studies:", len(N), "| by axis:", {a: sum(1 for x in N if x["axis"] == a) for a in range(1, 8)})
from collections import Counter
print("direction:", dict(Counter(x["direction"] for x in N)), "| stratum:", dict(Counter(x["stratum"] for x in N)))
json.dump(N, open(C/"new_studies.json", "w"), indent=1)

# corrections to round-1 rows (text only; the v1 codes are kept as a record)
FIX = {
 "robeyns2025sica": dict(result=r"On 50 SWE-bench Verified problems: 0.17 at iteration 0, a peak of 0.53 at iteration 14 and 0.51 at the last iteration (15)", caveat=r"Improver compared: no. Same set used for selection and reporting; not monotone (0.14 at iteration 1); the abstract's ``17\% to 53\%'' is the peak"),
 "thompson2020limits": dict(design=r"Regression of performance on computing power across 1,527 papers (arXiv version 2, 2022)", result=r"On ImageNet the error scales with computation with an implied polynomial factor of 12.1 (95\% CI 10.6--14.1); 10.8 (9.5--12.3) in hardware burden"),
 "cunningham2026economics": dict(result=r"A back-of-the-envelope estimate of about 9\% more R\&D productivity per capability-index point since coding agents, against at least 15\% for self-sustaining acceleration", caveat=r"A conditional estimate under the model's assumptions, not a measured ceiling; authors see the return rising"),
 "zhang2026hyperagents": dict(caveat=r"Improver compared: yes. Transferred hyperagents reach imp@50 $=0.630$ vs.\ 0.0 for the initial meta-agent; a 200-iteration run from them ends at 0.640 (CI 0.550--0.720) vs.\ 0.610 (CI 0.510--0.680), not significant, which compares final outcomes and is no test of a trend. Evaluator, data, model and parent selection fixed"),
 "srikanth2026aide2": dict(caveat=r"Improver compared: yes. Arms end at 0.780 (evolved agent driving the outer loop) and 0.782 (human-designed agent): inconclusive, no equivalence margin. Gains are non-monotonic"),
 "liu2026mgm": dict(caveat=r"Improver compared: no. The evolution and held-out benchmarks differ in difficulty, so the comparison does not isolate the effect of selection; the HGM-evolved agent loses 3.4 points on SWE-bench Pro"),
 "ho2024algorithmic": dict(result=r"Effective compute from algorithms doubles every 8.4 months (95\% CI 4.5--14.3, arXiv version); compute scaling accounts for 60--95\% of gains"),
}
json.dump(FIX, open(C/"v1_row_fixes.json", "w"), indent=1)
print("fixes for:", list(FIX))

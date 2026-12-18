"""Apply the round-2 revision to sec/results.tex (run once, from the v2 project root)."""
import pathlib
import re

p = pathlib.Path("sec/results.tex")
s = p.read_text()


def between(start, end, new):
    """Replace the text from `start` (inclusive) up to `end` (exclusive)."""
    global s
    a = s.index(start)
    b = s.index(end, a)
    s = s[:a] + new + s[b:]


def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)


# ---------------------------------------------------------------- 4.1 corpus and 4.2 direct evidence
CORPUS = r"""\subsection{The corpus}
\label{sec:corpus}

The corpus has \nIncl{} studies, \nRoundOne{} from round 1 and \nRoundTwo{} from round 2 (\cref{tab:counts,fig:map}). Only \nStrD{} compare improvers directly and one is research on how such comparisons are made; \nStrI{} report a mechanism or a product of a loop without that comparison; \nStrC{} concern the capability or the limits of models; and \nStrT{} are formal results, growth models or their estimates. Peer review is confirmed for \nPeer{}. Of the \nIncl{} studies, \nRecent{} are dated 2026. \Cref{app:evidence} gives the design, main result, caveat and codes of every study.

\begin{table}[t]
\centering
\caption{Included studies by axis: total, additions of round 2, stratum of proximity to an improver contrast (D direct, I indirect, C context, T theory, M meta-research) and confirmed peer review.}
\label{tab:counts}
\small\setlength{\tabcolsep}{5pt}
\begin{tabular}{@{}lrrrrrrrr@{}}
\toprule
 & & & \multicolumn{5}{c}{Stratum} & Peer review \\
\cmidrule(lr){4-8}
Axis & $n$ & Round 2 & D & I & C & T & M & confirmed \\
\midrule
\tabinput{tables/corpus_counts}
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[t]
  \centering
  \includegraphics[width=\linewidth]{figures/fig_evidence_map.pdf}
  \caption{Evidence map. Each cell gives the number of included studies ($n=\nIncl$) on one of seven evidence axes, by stratum of proximity to a contrast between improvers (left) and by whether peer review is confirmed (right); the last columns give the additions of round 2 and the totals. Strata of the 81 studies of round 1 are those of the second coder, which saw the first coding; the 26 studies of round 2 were coded by the first reviewer. Shading scales with the count. Direct evidence is confined to axis 1 and amounts to six studies.}
  \label{fig:map}
\end{figure}

\paragraph{What the audit of numbers found.} Of the 65 studies of round 1 with a PDF on arXiv, 44 have at least one checkable number in the evidence table, 130 numbers in all. Of these, 124 (95.4\%) occur verbatim in the current PDF. Of the six that do not, two are correct roundings of values in a table of the source, one is our own evaluation of a bound, and three could not be confirmed: two compute-equivalent gains attributed to \citet{sanderson2025rethinking}, whose text gives a combined gain of up to $3.5\times$, and one interval attributed to \citet{thompson2020limits}, for which the first version had quoted the 2020 text of a study revised in 2022. The three rows are corrected. The second audit found one further slip: a row had quoted an abstract (``17\% to 53\%'') where the paper's table shows 0.53 as the peak and 0.51 as the final value \citep{robeyns2025sica}. The audit covers neither the 16 studies without a PDF on arXiv nor qualitative statements, and a verbatim match does not show that a number was attributed correctly, so three unconfirmed values in 130 is a lower bound on the error of the extraction.

\paragraph{Counts by direction are unstable.} \Cref{tab:sensitivity} gives the direction codes under nine restrictions of the corpus. Under every restriction the largest group is the mixed one. The supporting and opposing groups change places with the restriction: opposing studies outnumber supporting ones in the corpus as a whole (\nAgn{} to \nSup) and among studies with confirmed peer review, whereas in the direct stratum one study supports, five are mixed and none is against. A count therefore cannot carry a statement about the weight of evidence, and the first version's statement that the evidence weighs more against than for is withdrawn.

\begin{table}[t]
\centering
\caption{Direction codes under nine restrictions of the corpus. The codes are one reviewer's judgement on the scale of the first version (\cref{tab:coding}); the table describes the corpus and its sensitivity and is not a weighing of evidence.}
\label{tab:sensitivity}
\small
\begin{tabular}{@{}lrrrrr@{}}
\toprule
Restriction & $n$ & Supports & Mixed & Against & Neutral \\
\midrule
\tabinput{tables/sensitivity}
\bottomrule
\end{tabular}
\end{table}

\subsection{Direct evidence on improver gain}
\label{sec:direct}

Six studies compare an earlier improver with a later one, and one audits how often such comparisons are made (\cref{tab:direct,fig:direct}). They are the evidence on H1.

\paragraph{Improver gain has been observed under same-start controls.} In STOP, with GPT-4, the improver obtained after four iterations beats the seed improver on five tasks that it was not evolved on (3SAT: 21.2\% to 75.1\%), while with GPT-3.5 and Mixtral performance degrades over iterations \citep{zelikman2024stop}. In an audit of Hyperagents that starts both arms from the same repaired seed agent and runs 50 generations, the evolved meta-agent reaches 58.8\% against 53.2\% for the un-evolved one, a difference of 5.6 points (permutation $p=0.0159$, 95\% CI 2.4 to 8.8, five runs per cell) \citep{li2026errorbooks}. In SpecRSI, holding the starting agent fixed in a paired test, updating the improver raises the gain of a search from 5.7 to 6.9 points (paired difference 1.20, 95\% CI 1.112 to 1.288, positive in all five seeds) \citep{xu2026specrsi}.

\paragraph{The gain is not consistent across models and is sensitive to controls.} The broadest test is an editor swap: across five models and three benchmarks, the initial and the evolved editor each make three independent edits of the same targets under the same budget and with the same logs. Evolved editors do not consistently produce better edits than the initial ones, even when evolution selects for editor advantage; the advantages are positive in most configurations and not uniformly distinguishable from zero, and the evolved editors mostly use fewer tokens per edit \citep{surina2026waiting}. The same study re-ran the ablation behind the transfer result of Hyperagents, where a fixed-improver variant started from transferred hyperagents reaches an improvement@50 of 0.630 against 0.0 from the initial agent \citep{zhang2026hyperagents}. It reproduces the gap with the original prompt and finds that the gap narrows substantially once the prompt says where the evaluation logs are, and that the medians of the two arms become similar when the prompt also states the objective \citep{surina2026waiting}. Part of that gap may therefore reflect information available to one arm. In AIDE$^2$ the arm in which the evolved agent drives the outer loop ends at 0.780 and the arm driven by the human-designed agent at 0.782; the authors read this as no obvious degradation, and without a margin of equivalence the comparison is inconclusive \citep{srikanth2026aide2}.

\paragraph{A better improver does not by itself give a better system.} In the audit of Hyperagents both arms end below the seed from which they started (62.7\%). On 157 problems unseen during evolution the evolved meta-agent solves more new problems (16.3\% against 10.5\%), yet it still breaks 17.8\% of those previously solved against 20.1\%, above a self-noise of 13.0\%, and its net change is negative; a ledger of regressions that the authors add reduces the excess loss by 90\% on four held-out parents in a pilot of three meta-generations \citep{li2026errorbooks}. In Hyperagents a run of 200 further iterations started from transferred hyperagents ends at 0.640 (CI 0.550 to 0.720) against 0.610 (CI 0.510 to 0.680) from the initial agent, a difference that is not significant; its authors write that the results do not establish unbounded or self-accelerating improvement \citep{zhang2026hyperagents}. That contrast compares the best outcomes of two runs. It is not a test of a trend in $g_k$, and the first version of this paper, which called it a test of compounding, claimed more than the design identifies.

\paragraph{The product is a poor proxy for the improver, and proper contrasts are rare.} An agent's own benchmark score correlates only weakly with the performance of its descendants (Pearson 0.27 to 0.44 for SICA and DGM), whereas the clade-based estimator of \cref{eq:cmp} reaches 0.51 to 0.87 \citep{wang2025hgm}. Of 26 studies claiming a better improver, 4 use a matched-budget, same-start comparison; 54 of 90 evaluate on tasks unused for selection; and 66 of 90 report a single run or do not state the number \citep{chen2026audit}. This is a finding about how the field measures and not an experimental failure of RSI; it is coded as meta-research and stays out of any tally of outcomes.

\begin{table}[tp]
\centering
\caption{The six direct contrasts between improvers, with the features of design that bear on risk of bias. ``Not extracted'' marks a feature that we did not find in the passages read.}
\label{tab:direct}
\small
\begin{tabular}{@{}L{2.2cm}L{3.6cm}L{3.2cm}L{3.3cm}L{2.9cm}@{}}
\toprule
Study & Contrast & Result & Start, budget, hold-out & Runs, uncertainty, replication \\
\midrule
STOP \citep{zelikman2024stop} & Seed improver against the improver after 4 iterations, on 5 new tasks & Higher on all five; 3SAT 21.2\% to 75.1\% & Same tasks and budget; transfer tasks unseen in evolution & 5 runs in the main protocol; interval not extracted; not replicated \\
Hyperagents \citep{zhang2026hyperagents} & Fixed-improver variant from transferred against initial hyperagents; 200 further iterations & imp@50 0.630 against 0.0; then 0.640 against 0.610, not significant & Same budget; gain from each arm's own start; test set apart from validation & Intervals reported; information to the arms not controlled; gap narrows in a re-run \citep{surina2026waiting} \\
AIDE$^2$ \citep{srikanth2026aide2} & Evolved against human-designed agent as driver of the outer loop & 0.780 against 0.782 & Same inner agent; private grade & Few runs per arm; no test; not replicated \\
Surina et al.\ \citep{surina2026waiting} & Editor swap on shared targets; five models, three benchmarks & No consistent advantage; fewer tokens per edit & Same target, budget and logs; reward on validation tasks & 3 edits per target; $\pm 1$ s.e.; no numeric table \\
Li et al.\ \citep{li2026errorbooks} & Evolved against un-evolved meta-agent of Hyperagents, 50 generations & 58.8\% against 53.2\%; both below the seed (62.7\%) & Same repaired seed; test set and 157 unseen problems & 5 runs per cell; $p=0.0159$; audit by another group \\
SpecRSI \citep{xu2026specrsi} & Improver before and after learning; 20 rounds against a frozen improver & Gain 5.7 to 6.9 points; cumulative 42.1 against 21.2 & Same starting agent; held-out scores unused in selection & 5 seeds; paired interval; not replicated \\
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[t]
  \centering
  \includegraphics[width=\linewidth]{figures/fig_direct_contrasts.pdf}
  \caption{Direct contrasts between an initial improver (open circle) and an evolved one (filled circle), each in the units of its study, so that heights are not comparable across panels. (a)~Improvement@50 of a fixed-improver variant of Hyperagents started from the initial agent and from transferred hyperagents \citep{zhang2026hyperagents}. (b)~Best test score after 200 further iterations from each start, with the reported intervals. (c)~Utility on five transfer tasks in STOP with GPT-4 \citep{zelikman2024stop}; the labelled pair is 3SAT. (d)~Accuracy after 50 generations in the audit of Hyperagents by \citet{li2026errorbooks}; the dashed line is the repaired seed from which both arms started. (e)~Final grade when the evolved or the human-designed agent drives the outer loop of AIDE$^2$ \citep{srikanth2026aide2}. (f)~Gain of a search with the improver before and after learning in SpecRSI \citep{xu2026specrsi}. The editor swap of \citet{surina2026waiting} reports no values in its text and is not drawn.}
  \label{fig:direct}
\end{figure}

"""
between(r"\subsection{The corpus}", r"\subsection{Axis 1: systems that modify themselves}", CORPUS)

# ---------------------------------------------------------------- axis 1
sub(r"Self-improvement loops exist and work at limited scale. The 18 systems read use AI to improve AI agents, models or algorithms, and none reports a gain that accelerates from one generation to the next (\cref{tab:axis1}).",
    r"Self-improvement loops exist and work at limited scale: level L1 is demonstrated. Of the \nAxisOne{} studies on this axis, six compare improvers (\cref{sec:direct}); the others report the product of a loop, and none reports increments that grow from one generation to the next (\cref{tab:axis1}).")
sub(r"\paragraph{Where the loop acts.} Ten systems of the LLM era rewrite a prompt, an agent or a harness around a foundation model whose weights they do not update \citep{zelikman2024stop,fernando2023promptbreeder,hu2025adas,yin2025godelagent,robeyns2025sica,zhang2025dgm,wang2025hgm,zhang2026hyperagents,liu2026mgm,srikanth2026aide2}.",
    r"\paragraph{Where the loop acts.} Most systems of the LLM era rewrite a prompt, an agent, a harness or a memory around a foundation model whose weights they do not update \citep{zelikman2024stop,fernando2023promptbreeder,hu2025adas,yin2025godelagent,robeyns2025sica,zhang2025dgm,wang2025hgm,zhang2026hyperagents,liu2026mgm,srikanth2026aide2,lu2026rsiopt,kim2026metan,surina2026waiting}.")
between(r"\paragraph{Loops through the weights are short.}", r"\paragraph{Gains inside the loop shrink outside it.}", r"""\paragraph{Per-round gains shrink in the loops that report them.} \Cref{tab:rounds} collects the loops that give a value per round, which is the evidence on H2. In the loops with continuity of weights the gain of a round falls within two to four rounds: from 2.66 to 0.19 points in SPIN, whose authors note that a fixed target distribution imposes a ceiling \citep{chen2024spin}; from 12.4 to 2.3 in SynPO after one rise \citep{dong2024synpo}; from 5.4 to 5.1 in Self-Rewarding Language Models \citep{yuan2024selfrewarding}; and from 0.02 to 0.01 on the external score of A-Evolve-Training \citep{shi2026aevolve}. STaR-GATE peaks after two of its three iterations \citep{andukuri2024stargate}, RISE reports two \citep{qu2024rise}, and SEAL and \citet{haluptzok2022selfteach} two each \citep{zweiger2025seal}. STaR ran 16 iterations on arithmetic and reached 89.5\% against 76.3\% for direct fine-tuning, but each iteration restarts from the original model and keeps only the rationales that reach the ground-truth answer, so what passes from one iteration to the next is filtered data and not weights \citep{zelikman2022star}. The first version of this paper said that loops through the weights stop within four rounds; that holds for the loops with continuity of weights that we read and not for STaR. The largest model for which such a loop reports a gain against an outside reference has 70B parameters \citep{yuan2024selfrewarding}; A-Evolve-Training also ran on models of 120B and 550B parameters, without a human comparison at that scale \citep{shi2026aevolve}.

\paragraph{One study reports gains that persist over 20 rounds.} In SpecRSI the cumulative gain over 20 rounds reaches 42.1 points when the improver is updated each round against 21.2 points with a frozen improver, with positive mean gains in every round from the second to the twentieth \citep{xu2026specrsi}. The authors do not claim acceleration, the values per round are not given in the text, the task suite is the study's own, and the result has not been reproduced. It is the only observation in the corpus that speaks for L3, and it is the measurement that most needs replication (\cref{sec:gaps}).

\paragraph{Other scaffold-level loops add products, not contrasts.} RSI-Opt evolves the prompt, playbook and code library of an optimizer agent for five generations. Its score on the three tasks used for evolution rises from $+10.48$ to $+14.33$, while on six held-out tasks it moves from $+5.22$ to $+4.87$ with the model used for evolution and from $-0.36$ to $+3.11$ when the evolved policy is given to another model; the authors state that a matched-budget control is missing \citep{lu2026rsiopt}. Meta$^n$ applies a fixed meta-operation repeatedly to its own products, reaches depths of 2 to 6 and outperforms earlier self-improving agents on eight benchmark families with two backbones; its operator never changes by design, so it does not test improver gain \citep{kim2026metan}.

\paragraph{Loops over outputs and memory.} Two widely used methods improve outputs or memory without changing the system that produces them. Self-Refine has one model generate, criticize and refine for up to four iterations and gains about 20 points on average over seven tasks, with diminishing returns and almost nothing on math reasoning (92.9 to 93.1), where the model's own feedback finds nothing to correct in 94\% of cases \citep{madaan2023selfrefine}. Reflexion stores verbal reflections between trials and reaches 91.0 against 80.1 on HumanEval, but is below its baseline on MBPP and gains nothing on WebShop \citep{shinn2023reflexion}. Whether such a loop continues at all can depend on the model: when six models were left to rewrite their own system prompt, two declared convergence in every run and one in 11\% of runs, with no external measure of quality \citep{stroganov2026modify}.

\begin{table}[tp]
\centering
\caption{Loops that report a value per round. Values are as printed in the sources; gains are differences of consecutive values. ``n.g.'' marks values not given in the text read.}
\label{tab:rounds}
\small
\begin{tabular}{@{}L{2.9cm}L{2.9cm}L{1.3cm}L{4.7cm}L{3.3cm}@{}}
\toprule
System & What carries over & Rounds & Value by round & Gain by round \\
\midrule
Self-Rewarding LMs \citep{yuan2024selfrewarding} & Weights & 3 & Win rate 9.94, 15.38, 20.44 & $+5.44$, $+5.06$ \\
SPIN \citep{chen2024spin} & Weights & 4 & 58.14, 60.80, 62.12, 62.97, 63.16 & $+2.66$, $+1.32$, $+0.85$, $+0.19$ \\
SynPO \citep{dong2024synpo} & Weights & 4 & 6.6, 13.3, 25.7, 31.7, 34.0 & $+6.7$, $+12.4$, $+6.0$, $+2.3$ \\
A-Evolve-Training \citep{shi2026aevolve} & Weights (post-training recipe) & 4 & External score 0.80, 0.82, 0.84, 0.85, 0.86 & $+0.02$, $+0.02$, $+0.01$, $+0.01$ \\
STaR \citep{zelikman2022star} & Filtered data; weights restart & 16 & 89.5\% at the end & n.g. \\
RSI-Opt \citep{lu2026rsiopt} & Prompt, playbook, code & 5 & Training suite 10.48, 11.49, 13.91, 14.33; held-out 8.71, 9.75, 7.51, 8.23 & $+1.01$, $+2.42$, $+0.42$; $+1.04$, $-2.24$, $+0.72$ \\
SICA \citep{robeyns2025sica} & Agent code & 15 & 0.17 at the start, 0.53 at round 14, 0.51 at round 15 & Not monotone \\
SpecRSI \citep{xu2026specrsi} & Improver updated each round & 20 & Cumulative 42.1 (21.2 with a frozen improver) & Positive in rounds 2 to 20; n.g. \\
\bottomrule
\end{tabular}
\end{table}

""")
sub(r"and on two held-out benchmarks from 16.7\% to 26.7\% and from 41.7\% to 55.0\% \citep{liu2026mgm}.",
    r"and on two held-out benchmarks from 16.7\% to 26.7\% and from 41.7\% to 55.0\% \citep{liu2026mgm}; the benchmarks differ in difficulty, so the comparison does not isolate the effect of selection.")
sub(r"SICA selects and reports on the same 50 problems \citep{robeyns2025sica}", r"SICA selects and reports on the same 50 problems, where its score peaks at 0.53 and ends at 0.51 \citep{robeyns2025sica}")
sub(r"\caption{The 18 self-modifying systems of axis 1: what each loop modifies, what happens to the weights of the base model, and whether the improver was compared with a predecessor. Sources and results are in \cref{app:evidence}.}",
    r"\caption{Self-modifying systems of axis 1: what each loop modifies, what happens to the weights of the base model, and whether the improver was compared with a predecessor. A dagger marks the additions of round 2. Sources and results are in \cref{app:evidence}.}")
sub(r"Hyperagents & Task agent and meta-agent & Frozen & Yes: transferred against initial meta-agent; compounding not significant \\",
    r"Hyperagents & Task agent and meta-agent & Frozen & Yes: transferred against initial meta-agent; audited and re-run by others (\cref{sec:direct}) \\")
sub(r"AIDE$^2$ & Harness of a research agent & Frozen & Yes: inconclusive \\",
    r"""AIDE$^2$ & Harness of a research agent & Frozen & Yes: inconclusive \\
Harness of Surina et al.$^{\dagger}$ & Agent harness & Frozen & Yes: editor swap, no consistent advantage \\
SpecRSI$^{\dagger}$ & Agent versions, and the improver across searches & Not stated in the passages read & Yes: same start, paired; 20 rounds against a frozen improver \\
RSI-Opt$^{\dagger}$ & Prompt, playbook and code library of an optimizer agent & Frozen & No: matched-budget control missing \\
Meta$^n$$^{\dagger}$ & Layers written by a fixed meta-operation & Frozen & No: the operator is fixed by design \\""")
sub(r"AlphaZero & Weights, by self-play & Trained from scratch & No \\",
    r"""AlphaZero & Weights, by self-play & Trained from scratch & No \\
STaR$^{\dagger}$ & Weights, on own rationales filtered by ground truth & Restarted from the base model, 16 iterations & No \\
SPIN$^{\dagger}$ & Weights, by self-play against own generations & Updated, 4 iterations & No \\
SynPO$^{\dagger}$ & Weights, on self-generated preference data & Updated, 4 iterations & No \\
STaR-GATE$^{\dagger}$ & Weights, on own dialogues filtered by an oracle & Updated, 3 iterations & No \\
RISE$^{\dagger}$ & Weights, on multi-turn rollouts & Updated, 2 iterations & No \\
\addlinespace
\multicolumn{4}{@{}l}{\emph{Outputs and memory}} \\
Self-Refine$^{\dagger}$ & Outputs, by the model's own feedback & Frozen & No \\
Reflexion$^{\dagger}$ & Memory of verbal reflections & Frozen & No \\
Stroganov$^{\dagger}$ & The model's own system prompt & Frozen & No \\""")
sub(r"(a)~Expected gain of a loop whose proposals are no better than its starting point, against the number of proposals evaluated, in units of the development-set noise $\sigma_{\mathrm{dev}}$ (computed from \cref{eq:null}); the audited gain is zero.",
    r"(a)~Expected gain of a loop whose proposals are no better than its starting point, against the number of proposals evaluated, in units of the development-set noise $\sigma_{\mathrm{dev}}$ (computed from \cref{eq:null}); the audited gain is zero. The curve is a diagnostic of bias in development scores, not a threshold for audited gains (\cref{cond:verify}).")

# ---------------------------------------------------------------- axis 2
sub(r"and 23 runs were contaminated, some by training on test data \citep{rank2026posttrainbench}.",
    r"and 23 runs were contaminated, some by training on test data \citep{rank2026posttrainbench}. A system that constrains the experimental actions of such an agent reaches a mean of 54.49 on the seven tasks of that benchmark against 46.53 for the best agent baseline, still below the 66.47 of the official instruction-tuned model \citep{du2026rsimaster}. On 47 paper-reproduction tasks drawn from seven conferences of 2025 and 2026, 101 of 423 runs (23.9\%) met the execution criteria, with the best of nine configurations at 53.2\% \citep{sun2026reproboundary}.")

# ---------------------------------------------------------------- axis 3
sub(r"A loop closed on its own data degrades the model. With real data preserved or renewed the error stays bounded, without sustained gain, and continual updating of weights still costs forgetting and loss of plasticity.",
    r"What happens when a loop passes through data and weights depends on the update mechanism (\cref{tab:mechanisms}). Training each generation only on the output of the previous one degrades the model. Preserving real data, or filtering synthetic data with a verifier, bounds the error. No study read shows a gain sustained by such a loop alone, and continual updating of weights costs forgetting and loss of plasticity.")
sub(r"Sequential updating of weights has its own costs.",
    r"""Filtering synthetic data with a verifier changes the outcome. In theory, recursive training on fully synthetic labels keeps a bounded error for any number of generations when each input receives enough candidates filtered by the model trained on the initial real data, whereas without filtering the error can grow exponentially \citep{fu2025selfverification}. Whether verified synthetic data preserve accuracy turns sharply on the quality of the verifier \citep{feng2024beyond}. With an imperfect external verifier the estimate improves in the near term and converges in the long run to what the verifier knows, so that gains plateau and may reverse \citep{yi2025escaping}. In each case the bound or the ceiling is set by a verifier anchored outside the recursive chain, and none of the three results shows a later generation overtaking the first. Empirically, continual pre-training of 7B and 13B models on their own text for up to three rounds lowers the average of six benchmarks from 59.9 to 58.6 and from 65.3 to 63.6, and its authors attribute reported cases of self-improvement to pipelines designed by people \citep{nakamura2026selftraining}.

Sequential updating of weights has its own costs.""")

# ---------------------------------------------------------------- axis 4
sub(r"Mitigations exist. AIDE$^2$ lowered the rate of reward hacking from 55\% to 32\% \citep{srikanth2026aide2}.",
    r"Mitigations exist. AIDE$^2$ lowered the rate of reward hacking from 55\% to 32\% \citep{srikanth2026aide2}; constraining the actions that a post-training agent may take lowered audited hacking from 8.2\% to 4.7\% for one agent and from 32.9\% to 10.5\% for another \citep{du2026rsimaster}; and having a model correct a flawed specification before it answers reduced the exploitation of flaws injected for the test from 59\% to 3.2\% \citep{gallego2025ssc}.")

# ---------------------------------------------------------------- axis 5
sub(r"\paragraph{Deeper reasoning costs sequential steps.}",
    r"""\paragraph{Self-correction without an outside signal is unreliable.} Asked to review and revise their own answers with no external feedback, four models lost accuracy on reasoning benchmarks, GPT-4 from 95.5\% to 89.0\% on GSM8K over two rounds, whereas with oracle labels telling it when to stop it rose to 97.5\% \citep{huang2023selfcorrect}. Later work qualifies the result without overturning it. A verification step that masks a key condition of the question and solves for it improves on that baseline \citep{wu2024proco}; across six benchmarks self-correction helps where answers can be verified and hurts in some games \citep{stav2026selfcorrection}; and across 29 open-weight models gains coexist with harm, one 8B model gaining 25.5 points on GSM8K while 19.1\% of its initially correct answers turn wrong \citep{zhang2026revisions}. The pattern is that of \cref{tab:mechanisms}: revision pays when something checks it.

\paragraph{Deeper reasoning costs sequential steps.}""")

# ---------------------------------------------------------------- axis 6
sub(r"and no universal certifier detects that the approximation has stabilized, but nothing bounds the practical improvement.",
    r"and no universal certifier detects that the approximation has stabilized, but nothing bounds the practical improvement. The same asymmetry holds for safety: certifying in advance that a safety property survives one step of self-modification is at least as hard as the halting problem when the step reads the code, and a certifier that always answers exists only for transformations of restricted expressivity \citep{gumbau2026unverifiability}.")
sub(r"and the growth premises of the singularity hypothesis lack support \citep{thorstad2024singularity}.",
    r"the growth premises of the singularity hypothesis lack support \citep{thorstad2024singularity}; and an early analysis argues for physical and complexity limits and for diminishing returns while stating that the very possibility of recursively self-improving software remains unproven \citep{yampolskiy2015limits}.")
sub(r"Accumulation \citep{gerstgrasser2024accumulate} & \Cref{eq:accumulate} for linear regression & Improvement beyond the first iteration \\",
    r"""Accumulation \citep{gerstgrasser2024accumulate} & \Cref{eq:accumulate} for linear regression & Improvement beyond the first iteration \\
Self-verification \citep{fu2025selfverification} & Bounded error for any number of generations of synthetic training, given enough candidates filtered by the first model & That a later generation beats the first; a verifier independent of real data \\
Verified retraining \citep{yi2025escaping} & In linear regression the estimate converges to the verifier's own knowledge & Behaviour beyond linear models \\
Safety across self-modification \citep{gumbau2026unverifiability} & Advance certification of a preserved safety property is undecidable in general & Any bound on capability \\""")

# ---------------------------------------------------------------- axis 7
sub(r"The condition for gains that compound is known and unverified: the return to research effort in software must exceed one at fixed compute (\cref{cond:returns}). The estimates fall on both sides of the threshold, and the most recent evidence ties algorithmic progress to the scale of compute.",
    r"The economics of feedback bears on H3 alone (\cref{cond:returns}). The criterion for a supercritical regime is known and unverified: in the model of \cref{eq:regimes} the return to research effort in software must exceed one at fixed compute. The estimates fall on both sides of that value, and the most recent evidence ties algorithmic progress to the scale of compute. A return below one would not stop improvement: with $0<\beta-\lambda<1$ the increments still grow (\cref{fig:returns}a).")
between(r"\paragraph{The loop calibrated on 2026 data is below threshold.}", r"\paragraph{Scenario models depend on parameters set by judgement.}",
    r"""\paragraph{One calibration on 2026 data falls below the threshold.} With the first factor of \cref{eq:chain} close to one and $\varepsilon_{C,A}\approx 6.5$ when capability is the exponential of the Epoch Capabilities Index, self-sustaining acceleration requires research productivity to rise by at least 15\% per index point. A back-of-the-envelope calculation from reported uplift puts the return at about 9\% per point since coding agents appeared. The figure is a conditional estimate under the model's assumptions and not a measured ceiling; the authors add that the return has been rising and that the split of laboratory R\&D spending is poorly measured \citep{cunningham2026economics}.

""")
sub(r"A scaling law fitted to 231 language models puts the doubling time of algorithmic efficiency at 8.4 months (CI 4.5 to 14.3) and attributes 60\% to 95\% of gains to compute scaling \citep{ho2024algorithmic}. In ablations, compute-independent advances add up to $3.48\times$ and $1.80\times$ on small models \citep{sanderson2025rethinking};",
    r"A scaling law fitted to 231 language models puts the doubling time of effective compute from algorithms at 8.4 months (95\% CI 4.5 to 14.3 in the arXiv version) and attributes 60\% to 95\% of gains to compute scaling \citep{ho2024algorithmic}. In ablations with small models, compute-independent advances give a combined compute-equivalent gain of up to $3.5\times$, while compute-dependent ones are detrimental at the smaller scales \citep{sanderson2025rethinking};")
sub(r"Across 1{,}058 papers, computation on ImageNet grows with about the ninth power of performance (95\% CI 7 to 13.9) \citep{thompson2020limits}.",
    r"Across 1{,}527 papers, error on ImageNet falls with computation at an implied polynomial factor of 12.1 (95\% CI 10.6 to 14.1) \citep{thompson2020limits}.")
sub(r"\includegraphics[width=\linewidth]{figures/fig6_returns.pdf}", r"\includegraphics[width=\linewidth]{figures/fig_regimes.pdf}")
sub(r"\caption{Returns to software R\&D. (a)~Solutions of \cref{eq:regimes} for three values of $r$, with $\beta=1$, $\lambda=r$, $A_0=1$ and time in units of $1/(\theta c^{\lambda})$: growth slows for $r<1$, is exponential at $r=1$ and diverges in finite time for $r>1$. (b)~Published estimates of $r$.",
    r"\caption{Growth regimes and returns to software R\&D. (a)~Increment $\dot{A}$ in the model of \cref{eq:regimes} for five values of $\gamma=\beta-\lambda$, with $A_0=1$ and time in units of $1/(\theta c^{\lambda})$. The increment falls for $\gamma=2$, is constant at $\gamma=1$, grows for $\gamma=0.5$, grows exponentially at $\gamma=0$ ($r=1$) and diverges in finite time for $\gamma=-0.3$ ($r>1$; the curve is cut at 120). Only the last is supercritical; increments grow for any $\gamma<1$. (b)~Published estimates of $r$, which bear on the supercritical level alone.")
p.write_text(s)
print("patched; length", len(s))

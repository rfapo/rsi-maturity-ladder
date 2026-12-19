# Round-5 screening — agent C (19 Dec 2026)

Gate applied: data/round5/SELECTION_CRITERIA.md (R1–R4 / X1–X9); eligibility and
extraction form per data/round3/SCREENING_PROTOCOL.md. Coder: AI round-5 agent C;
inclusion is proposed, subject to the adjudication files.

## r4_ord_dynamics — The Dynamics of Intelligence Explosions (arXiv:2608.14426, text as retrieved; no arXiv banner in the extraction)
- identity: confirmed — title page reads "The Dynamics of Intelligence Explosions",
  Toby Ord, Oxford Martin AI Governance Initiative (p. 1). Year 2026 (references
  include Anthropic 2026, Hassabis et al. 2026, Davidson et al. 2026).
- overlap: none — not in data/round3/corpus_titles.csv; cites corpus studies
  (eth2025sie, davidson2025quick, kwa2025horizon, bloom2020ideas) but is a
  distinct document.
- eligibility: primary — formal results with proof (Singularity Theorem, p. 15;
  blow-up condition, eq. 11 p. 9; appendix Table 1 p. 30) plus conceptual analysis
  of limits; full text available. Not X3.
- decision: **include_candidate — gate R3** (with R2 as secondary ground).
  - R3: it materially qualifies the manuscript's reading of the growth regimes.
    The manuscript states that for $r>1$ in eq:regimes "the solution diverges at
    the finite time $t^*$" (paper/sec/framing.tex:258) and treats $r>1$ as the
    criterion for the supercritical level L5 (results.tex:297, fig:returns).
    Ord shows that this inference holds only under the power-law continuous-time
    form: in general $\dot A=f(A)$ there is a zone of super-exponential growth
    with no singularity (the $A\log(A)\log(\log(A))\dots$ family, pp. 9–10), in
    raw difference equations no $f$ produces a singularity (p. 13), and in
    time-embedded difference equations a singularity exists iff the generation
    time $T_n$ meets the Zeno condition AND $A_n$ is unbounded (Singularity
    Theorem, p. 15) — so super-exponential-but-sub-singular growth "is the
    default" once the discrete loop is taken seriously (p. 18–19). He also shows
    the singularity condition is global, not local: "you cannot tell whether a
    process will explode or not based on its returns over a finite period"
    (Conclusions, p. 28) — which directly qualifies how the manuscript uses the
    published estimates of $r$ around the threshold.
  - R2: no axis-7 corpus study carries these formal results: the blow-up
    condition, the Zeno/boundlessness iff, the measure-invariance of the
    singularity threshold for 'similar' measures (pp. 20–21), the coordinate vs
    essential singularity distinction applied to MTBF-like measures including
    METR time horizons (pp. 21–22), or the phase decomposition with a
    generation-time floor (Fig. 3, pp. 26–27). Burtsev's criticality is a local
    threshold in a minimal model; Thorstad argues on growth premises; Hutter
    treats speed vs intelligence explosions; none formalizes how generations map
    onto time — a gap the manuscript itself states ("no study in the corpus
    specifies how generations map onto time", framing.tex:258). Adding Ord
    changes identifiable sentences (framing.tex:258, results.tex:297), so the
    strict R2 test is also met.
- axis: 7; stratum: T; hypothesis: H4 (axis-7 rule); direction: A (singular/
  supercritical growth "harder to achieve than would be expected from recent
  economics-inspired modelling", abstract p. 1 and Conclusions p. 28 — while
  noting super-exponential sub-singular growth remains a mainline scenario);
  evidence_type: T.   (proposed, coder: AI round-5 agent C)
- extraction form:
  - what the study measures/models: the dynamics of RSI as (i) differential
    equations $\dot A=f(A)$ (eqs. 3, 7; pp. 3–9), (ii) difference equations
    $\Delta A_n=f(A_n)$ (eqs. 14–16, pp. 12–13), and (iii) time-embedded
    difference equations with generation time $T_n$ (eqs. 17–20, pp. 13–15);
    classifies growth into sub-exponential / exponential / super-exponential
    sub-singular / singular regimes (summary list, pp. 18–19; appendix Table 1,
    p. 30).
  - base-model weights: not applicable — no implemented system; pure theory
    (entire paper).
  - evaluation design: not applicable — formal derivations with worked examples
    (e.g. $T_n=1/2^n \Rightarrow t_\infty=1$, p. 14) and the appendix table of
    growth rates (p. 30); no experiments.
  - quantitative result (with cite): Singularity Theorem — "$A(t)$ has a
    singularity iff $\sum T_n$ converges & $\sum \Delta A_n$ diverges to
    $+\infty$", with proof (p. 15). Blow-up condition $t^*=\int_{A_0}^{\infty}
    dA/f(A)<\infty$ (eq. 11, p. 9). $\dot A=A\log A$ gives doubly exponential
    growth, no singularity (eqs. 12–13, p. 9); raising the last log factor to
    power $>1$ restores the singularity (p. 10). In raw difference equations
    singularities are impossible for any $f:\mathbb{R}\to\mathbb{R}$ (p. 13).
    Measure-invariance of the blow-up threshold across 'similar' measures
    (pp. 20–21). Units: none — theorems, no runs.
  - improver vs predecessor comparison: none — no empirical system; theory only.
  - limitations declared by the author: the asymptotic classification relies on
    an infinite domain and "this model may very well break at some finite value
    of $t$ or $A$" ("Going Finite", p. 23); feedback behaviours are "exquisitely
    sensitive to fine differences near the borderlines" while empirical
    intelligence measurements are "rough and noisy" (Conclusions, p. 28);
    whether growth is super-exponential is measure-dependent (pp. 19–20);
    generation times are "highly unlikely" to approach zero, bounding the
    conclusions (pp. 17, 25).
  - read_mode: ai_full_text; version: extracted text (no arXiv stamp visible;
    round-4 record id arXiv:2608.14426).

## r4_rsigym — RSIGym: A Flexible Environment for Recursive Self-Improvement (OpenAlex W7221061354; document is arXiv:2610.10310v1, 7 Oct 2026)
- identity: confirmed — title page reads "RSIGym: A Flexible Environment for
  Recursive Self-Improvement", Meng, Du, Lu, Chen, Zhao, Wu, Zhuo, Hu, Shieh
  (Evolvent AI / NUS), arXiv:2610.10310v1 (p. 1).
- overlap: none in corpus_titles.csv; same experimental family as
  rank2026posttrainbench / chan2025mlebench / wijk2024rebench / nathani2025mlgym.
- eligibility: primary (implemented environment, measurements, full text) — but
  fails the relevance gate.
- decision: **exclude — X2 family_redundant.** RSI-Index is the mean fraction of
  the remaining gap closed by one budgeted research run of a frontier agent on a
  separate target system (eq. 4, Sec. 4.2) — a product-gain score, not a
  measurement of improver gain or per-generation increments: the authors state
  "Whether the resulting systems improve subsequent research cycles remains to
  be evaluated" (Sec. 1/3.1), scores are not held out (Sec. 4.1 Protocol), and
  every configuration is a single run. The one self-improvement case
  (Qwen3.8-27B as researcher and target) is n=1 and ends 0.0040 below the
  initial official score (Sec. 5.2, Fig. 6c). The budget-hack observation
  (Sec. 5.3) is already covered by the reward-hacking family (bondarenko2025,
  denison2024, zhong2025). Removing it would change no sentence of the paper.

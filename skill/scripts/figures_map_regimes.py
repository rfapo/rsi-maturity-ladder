import os
try:  # load Claude Science's figure helpers
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}

import csv, collections, pathlib, re
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_rgb
from matplotlib.patches import Rectangle
SCR = pathlib.Path(os.environ["CS_WORKDIR"])/".cache"

apply_figure_style(sizes=(9, 8, 7))
plt.rcParams["savefig.bbox"] = "standard"
rows = list(csv.DictReader(open("paper_assets_v2/data/studies.csv", encoding="utf-8")))
SHORT = {"AI R&D capability and observed acceleration": "AI R&D capability", "Verification and reward hacking": "Verification, reward hacking"}
axes_names = {int(r["axis"]): SHORT.get(r["axis_name"], r["axis_name"]) for r in rows}
STR, STRL = ["D", "I", "C", "T", "M"], ["Direct", "Indirect", "Context", "Theory", "Meta"]
PR, PRL = ["yes", "no"], ["Confirmed", "Unconfirmed"]
cst = collections.Counter((int(r["axis"]), r["stratum"]) for r in rows)
cpr = collections.Counter((int(r["axis"]), r["peer_reviewed"]) for r in rows)
n_ax = collections.Counter(int(r["axis"]) for r in rows); n_r2 = collections.Counter(int(r["axis"]) for r in rows if r["round"] == "2")
print("strata totals:", {s: sum(cst[(a, s)] for a in axes_names) for s in STR}, "| peer review:", {p: sum(cpr[(a, p)] for a in axes_names) for p in PR}, "| n:", len(rows), "| round 2:", sum(n_r2.values()))
vmax = max(max(cst.values()), max(cpr.values()))
cmap = LinearSegmentedColormap.from_list("blue_seq", ["#eef4fc", "#84b9f3", "#257de0", "#0e3d7e"])
def lum(c):
    r, g, b = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in to_rgb(c)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
worst = 99.0
fig, ax = plt.subplots(figsize=(6.5, 2.5))
xs_d = [0, 1, 2, 3, 4]; xs_s = [5.95, 7.3]; x_r2 = 8.85; x_n = 10.0; x_lab = -4.25
Wc, Hc = 0.94, 0.86
def cell(x, y, v, w=Wc):
    global worst
    col = "#f4f4f4" if v == 0 else cmap(0.12 + 0.88 * v / vmax)
    L = lum(col); tc = "#595959" if v == 0 else ("white" if L < 0.18 else "black")
    ct = (max(L, lum(tc)) + 0.05) / (min(L, lum(tc)) + 0.05); worst = min(worst, ct)
    ax.add_patch(Rectangle((x - w / 2, y - Hc / 2), w, Hc, facecolor=col, edgecolor="none"))
    ax.text(x, y, str(v), ha="center", va="center", fontsize=8, color=tc)
for i, a in enumerate(sorted(axes_names)):
    ax.text(x_lab, i, f"{a}", ha="left", va="center", fontsize=7, color="black")
    ax.text(x_lab + 0.32, i, axes_names[a], ha="left", va="center", fontsize=7, color="black")
    for x, s in zip(xs_d, STR): cell(x, i, cst[(a, s)])
    for x, p in zip(xs_s, PR): cell(x, i, cpr[(a, p)], w=1.27)
    ax.text(x_r2, i, str(n_r2[a]), ha="center", va="center", fontsize=8, color="black")
    ax.text(x_n, i, str(n_ax[a]), ha="center", va="center", fontsize=8, color="black")
yt = len(axes_names) + 0.2
ax.plot([x_lab, x_n + 0.42], [yt - 0.63, yt - 0.63], color="#c2c2c2", lw=0.8, solid_capstyle="butt")
ax.text(x_lab, yt, "All axes", ha="left", va="center", fontsize=7, fontweight="bold")
for x, s in zip(xs_d, STR): ax.text(x, yt, str(sum(cst[(a, s)] for a in axes_names)), ha="center", va="center", fontsize=8, fontweight="bold")
for x, p in zip(xs_s, PR): ax.text(x, yt, str(sum(cpr[(a, p)] for a in axes_names)), ha="center", va="center", fontsize=8, fontweight="bold")
ax.text(x_r2, yt, str(sum(n_r2.values())), ha="center", va="center", fontsize=8, fontweight="bold"); ax.text(x_n, yt, str(len(rows)), ha="center", va="center", fontsize=8, fontweight="bold")
for x, d in zip(xs_d + xs_s, STRL + PRL): ax.text(x, -0.8, d, ha="center", va="center", fontsize=7)
ax.text(x_r2, -0.8, "Round 2", ha="center", va="center", fontsize=7); ax.text(x_n, -0.8, "n", ha="center", va="center", fontsize=7, fontstyle="italic")
ax.text(x_lab, -0.8, "Evidence axis", ha="left", va="center", fontsize=7)
ax.text(-0.47, -1.6, "Proximity to an improver contrast", ha="left", va="center", fontsize=9)
ax.text(5.95 - 0.635, -1.6, "Peer review", ha="left", va="center", fontsize=9)
ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(x_lab - 0.12, x_n + 0.55); ax.set_ylim(yt + 0.6, -2.1)
set_frame(ax, "none"); fig.subplots_adjust(left=0.005, right=0.995, top=0.995, bottom=0.005)
# Shows: fig_evidence_map.pdf: heat table, seven evidence axes down; across, how close each study is to a contrast between improvers (direct, indirect, context, theory, meta-research), whether peer review is confirmed, studies added in round 2, and totals; counts printed in the cells.
# Changed: axis names shortened and the label column widened so that names no longer run into the first column of cells.
# Methods: fig_evidence_map.pdf
# 1. Each included study was assigned to one of seven axes during the review (paper_assets_v2/data/studies.csv).
# 2. Proximity strata for the round-1 studies are those of the second coder (a second language model, not blind to the first coding); round-2 studies were coded by the first reviewer.
# 3. Peer review counts as confirmed on a venue named by the arXiv record, a Crossref or OpenAlex record, a proceedings page or the paper's first page.
# 4. Cells show the number of studies per axis and category; shading is a single-hue ramp scaled to the largest cell; totals are not shaded.
path = "paper_assets_v2/figures/fig_evidence_map.pdf"
fig.savefig(path); check_figure(fig, path, final_width_in=6.5, min_pt=7); fig.savefig(SCR/"v2fig_map.png", dpi=150); plt.close(fig)
print("worst text contrast inside a cell: %.2f" % worst)

# ---------------- growth regimes (revision of fig6_returns): increments, not levels
BLUE, GREY, REF, DARK = "#257de0", "#6B6B6B", "#6B6B6B", "#0e3d7e"
t = np.linspace(0, 3.0, 600)
def A(g, t):      # solution of dA/dt = A^(1-g), A(0)=1, where g = beta - lambda
    return np.exp(t) if abs(g) < 1e-12 else np.where(1 + g * t > 0, np.abs(1 + g * t) ** (1.0 / g), np.nan)
def inc(g, t): return A(g, t) ** (1 - g)
gs = [(-0.3, "−0.3"), (0.0, "0"), (0.5, "0.5"), (1.0, "1"), (2.0, "2")]
print("increment dA/dt at t=3:", {lab: float(np.round(inc(g, 3.0), 3)) for g, lab in gs}, "| blow-up time for g=-0.3:", round(1 / 0.3, 2))
data = [("SAT solvers", 3.5, None), ("Reinforcement learning", 1.6, None), ("Image recognition", 1.4, (0.8, 2.4)), ("Linear programming", 1.1, None), ("Computer chess", 0.83, (0.83 - 0.15, 0.83 + 0.15)), ("US economy", 0.32, None)]
judg = [("Eth and Davidson", None, (0.5, 2.0)), ("Davidson and Houlden", 1.2, (0.4, 3.6))]
fig = plt.figure(figsize=(6.5, 2.85))
axa = fig.add_axes([0.075, 0.185, 0.235, 0.64]); axb = fig.add_axes([0.640, 0.185, 0.345, 0.64])
ycut = 120.0
for g, lab in gs:
    y = inc(g, t); y = np.where(y <= ycut, y, np.nan)
    axa.plot(t, y, color=BLUE, lw=2)
    k = np.nanargmax(np.where(np.isfinite(y), t, -1))
    axa.text(3.12, y[k], lab, ha="left", va="center", fontsize=8, color=DARK, clip_on=False)
    if t[k] < 2.95: axa.plot([t[k], 3.08], [y[k], y[k]], color=DARK, lw=0.6, clip_on=False)
axa.text(3.12, 330, "β − λ", ha="left", va="center", fontsize=8, color=DARK, clip_on=False)
axa.set_yscale("log"); axa.set_ylim(0.2, 600); axa.set_yticks([1, 10, 100]); axa.set_yticklabels(["1", "10", "100"]); axa.minorticks_off()
axa.set_xlim(0, 3.05); axa.set_xticks([0, 1, 2, 3])
axa.set_xlabel("Time (normalized)"); axa.set_ylabel("Increment per unit time")
axa.set_title("Increments grow if β − λ < 1")
panel_letter(axa, "a", dx=-0.30)
ys, labels, weights = [], [], []; y = 0.0
labels.append("Estimated from data"); ys.append(y); weights.append("bold"); y -= 1
for name, pt, iv in data:
    if iv: axb.plot(iv, [y, y], color=BLUE, lw=1.6, solid_capstyle="butt", zorder=2)
    axb.scatter([pt], [y], s=42, color=BLUE, edgecolor="white", linewidth=1.1, zorder=3)
    labels.append(name); ys.append(y); weights.append("normal"); y -= 1
y -= 0.35
labels.append("Authors' judgement"); ys.append(y); weights.append("bold"); y -= 1
for name, pt, iv in judg:
    axb.plot(iv, [y, y], color=GREY, lw=1.6, solid_capstyle="butt", zorder=2)
    for x in iv: axb.plot([x, x], [y - 0.16, y + 0.16], color=GREY, lw=1.6, zorder=2)
    if pt: axb.scatter([pt], [y], s=46, marker="D", facecolor="white", edgecolor=GREY, linewidth=1.4, zorder=3)
    labels.append(name); ys.append(y); weights.append("normal"); y -= 1
axb.axvline(1.0, color=REF, lw=1.5, ls=(0, (6, 4)), zorder=1)
axb.text(1.06, 0.15, "r = 1", ha="left", va="center", fontsize=8, color=REF)
axb.set_xscale("log"); axb.set_xlim(0.22, 5.2); axb.set_xticks([0.25, 0.5, 1, 2, 4]); axb.set_xticklabels(["0.25", "0.5", "1", "2", "4"]); axb.minorticks_off()
axb.set_ylim(y + 0.45, 0.65); axb.set_yticks(ys); axb.set_yticklabels(labels)
for lab, w in zip(axb.get_yticklabels(), weights): lab.set_fontweight(w)
axb.tick_params(axis="y", length=0)
axb.set_xlabel("Returns to software R&D, r (log scale)")
axb.set_title("Estimates of r fall on both sides of 1", x=-0.62, ha="left")
panel_letter(axb, "b", dx=-0.70)
# Shows: fig_regimes.pdf: (a) line plot, time across, increment of the software level per unit time up on a log scale, for five values of beta minus lambda: the increment falls when the difference is 2, is constant at 1, grows at 0.5, grows exponentially at 0 and diverges in finite time at -0.3 (at 3.33 time units). (b) dot plot of published estimates of r on a log axis with r = 1 marked: SAT solvers 3.5, reinforcement learning 1.6, image recognition 1.4 (0.8 to 2.4), linear programming 1.1, computer chess 0.83 (0.68 to 0.98), US economy 0.32; judgement ranges 0.5 to 2 and 0.4 to 3.6 (median 1.2).
# Changed: panel a now plots the increment dA/dt instead of the level A, for five regimes labelled by beta minus lambda instead of three labelled by r; shorter title and labels than the first draw; panel b unchanged except that its threshold label reads "r = 1".
# Methods: fig_regimes.pdf
# 1. Panel a is computed, not measured: dA/dt = A^(1 - (beta - lambda)) with A(0) = 1, the law of motion of Besiroglu, Erdil and Ho when research effort is proportional to A; time is in units of 1/(theta c^lambda); curves are cut at an increment of 120.
# 2. Panel b, filled circles: point estimates of r by domain as reported by Besiroglu, Erdil and Ho (computer chess, with one standard error either side; the US economy) and by Eth and Davidson quoting the same group (the other four; image recognition with its 5th to 95th percentile).
# 3. Panel b, open diamond and grey bars: ranges set by the authors' judgement, not estimated: Eth and Davidson's best guess with hardware held constant, and the bounds and median of Davidson and Houlden's prior.
# 4. The dashed line marks r = 1, that is beta - lambda = 0, above which the increment in panel a diverges in finite time.
path = "paper_assets_v2/figures/fig_regimes.pdf"
fig.savefig(path); check_figure(fig, path, final_width_in=6.5, min_pt=7); fig.savefig(SCR/"v2fig_regimes.png", dpi=150); plt.close(fig)

import os
try:  # load Claude Science's figure helpers
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import pathlib
import numpy as np
import matplotlib.pyplot as plt
SCR = pathlib.Path(os.environ["CS_WORKDIR"])/".cache"
apply_figure_style(sizes=(9, 8, 7))
plt.rcParams["savefig.bbox"] = "standard"
BLUE, GREY, DARK, LINE = "#257de0", "#6B6B6B", "#0e3d7e", "#b5b5b5"

# values as printed in the sources (see notes: text of the PDFs read on 18 Dec 2026)
stop = {"3SAT": (21.2, 75.1), "Maxcut": (58.7, 74.2), "Parity without noise": (59.3, 81.7), "String grid distance": (44.3, 56.7), "Modified quadratic assignment": (20.6, 22.1)}
hyper_transfer = (0.0, 0.630)
hyper_cont = ((0.610, (0.510, 0.680)), (0.640, (0.550, 0.720)))
aide2 = (0.782, 0.780)
li = (53.2, 58.8, 62.7)
spec = (5.7, 6.9)
print("STOP", stop); print("Hyperagents imp@50", hyper_transfer, "| 200 iterations", hyper_cont); print("AIDE2", aide2, "| Li et al.", li, "| SpecRSI", spec)

fig, axs = plt.subplots(2, 3, figsize=(6.5, 3.9))
fig.subplots_adjust(left=0.085, right=0.985, top=0.915, bottom=0.085, wspace=0.60, hspace=0.42)
def pair(ax, y0, y1, fmt="{:.1f}", ci0=None, ci1=None, label=True, small=False):
    ax.plot([0, 1], [y0, y1], color=LINE, lw=1.0 if small else 1.3, zorder=1)
    if ci0: ax.plot([0, 0], ci0, color=GREY, lw=1.4, zorder=2)
    if ci1: ax.plot([1, 1], ci1, color=BLUE, lw=1.4, zorder=2)
    s = 20 if small else 40
    ax.scatter([0], [y0], s=s, facecolor="white", edgecolor=GREY, linewidth=1.3 if small else 1.6, zorder=3)
    ax.scatter([1], [y1], s=s, color=BLUE, edgecolor="white", linewidth=0.8, zorder=3)
    if label:
        ax.text(-0.14, y0, fmt.format(y0), ha="right", va="center", fontsize=8, color="#595959")
        ax.text(1.14, y1, fmt.format(y1), ha="left", va="center", fontsize=8, color=DARK)
def frame(ax, title, ylabel, ylim, yticks, bottom):
    ax.set_xlim(-0.85, 1.85); ax.set_xticks([0, 1]); ax.set_xticklabels(["initial", "evolved"] if bottom else ["", ""])
    ax.set_ylim(*ylim); ax.set_yticks(yticks); ax.set_title(title); ax.set_ylabel(ylabel)
a = axs[0, 0]; pair(a, *hyper_transfer, fmt="{:.2f}"); frame(a, "Hyperagents, transfer", "imp@50", (-0.08, 0.8), [0, 0.4, 0.8], False)
a = axs[0, 1]; pair(a, hyper_cont[0][0], hyper_cont[1][0], fmt="{:.2f}", ci0=hyper_cont[0][1], ci1=hyper_cont[1][1])
a.text(0.5, 0.775, "p > 0.05", ha="center", va="center", fontsize=8, color="#595959"); frame(a, "Hyperagents, continued", "Test score", (0.45, 0.8), [0.5, 0.6, 0.7, 0.8], False)
a = axs[0, 2]
for name, (y0, y1) in stop.items(): pair(a, y0, y1, label=(name == "3SAT"), small=(name != "3SAT"))
frame(a, "STOP", "Utility (%)", (0, 100), [0, 50, 100], False)
a = axs[1, 0]; pair(a, li[0], li[1]); a.axhline(li[2], color=GREY, lw=1.2, ls=(0, (5, 3)), zorder=0)
a.text(-0.78, li[2] + 1.1, "repaired seed 62.7", ha="left", va="bottom", fontsize=8, color="#595959"); frame(a, "Hyperagents audit", "Accuracy (%)", (48, 68), [50, 55, 60, 65], True)
a = axs[1, 1]; pair(a, *aide2, fmt="{:.3f}"); frame(a, "AIDE²", "Private grade", (0.6, 0.9), [0.6, 0.7, 0.8, 0.9], True)
a = axs[1, 2]; pair(a, *spec); a.text(0.5, 7.72, "difference 1.20", ha="center", va="center", fontsize=8, color="#595959"); frame(a, "SpecRSI", "Gain (points)", (5, 8), [5, 6, 7, 8], True)
for ax, L in zip(axs.flat, "abcdef"): panel_letter(ax, L, dx=-0.36)
# Shows: fig_direct_contrasts.pdf: six small panels, each with the initial improver on the left (open grey circle) and the evolved improver on the right (filled blue circle), in the study's own units. (a) Hyperagents transfer: imp@50 from 0.0 to 0.63. (b) Hyperagents continued for 200 iterations: 0.61 against 0.64 with overlapping intervals. (c) STOP: five transfer tasks, 3SAT from 21.2 to 75.1 per cent. (d) Audit of Hyperagents by Li et al.: 53.2 against 58.8 per cent, both under the repaired seed at 62.7. (e) AIDE2: 0.782 against 0.780. (f) SpecRSI: gain of 5.7 against 6.9 points.
# Changed: the title of panel b now reads "Hyperagents, continued" so that it clears the letter of panel c; values and order unchanged.
# Methods: fig_direct_contrasts.pdf
# 1. The values are those printed in the six sources (tables, captions and text of the PDFs); nothing was re-run or re-estimated here.
# 2. Each panel compares the improver a system started with against the improver that the system evolved, applied from the same starting artefacts.
# 3. Vertical bars in panel b are the confidence intervals that the paper reports for the two arms; panel d marks the accuracy of the repaired seed agent from which both improvers started.
# 4. Panels use their study's own scale and units, so heights are not comparable across panels; panel c shows five tasks and labels only 3SAT.
path = "paper_assets_v2/figures/fig_direct_contrasts.pdf"
fig.savefig(path); check_figure(fig, path, final_width_in=6.5, min_pt=7); fig.savefig(SCR/"v2fig_direct.png", dpi=150); plt.close(fig)

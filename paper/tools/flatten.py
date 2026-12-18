"""Flatten main.tex (with sec/ and tables/ includes) into dist/rsi-maturity-ladder.tex.

Run from the project root:  python3 tools/flatten.py
"""
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
NAME = "rsi-maturity-ladder"


def expand(text):
    def rep(m):
        name = m.group(2)
        path = root / (name if name.endswith(".tex") else name + ".tex")
        return expand(path.read_text().rstrip("\n"))

    return re.sub(r"\\(input|tabinput)\{([^}]+)\}", rep, text)


flat = expand((root / "main.tex").read_text())
for old, new in [
    (
        "\\makeatletter\n\\newcommand{\\tabinput}[1]{\\@@input #1 }% expandable \\input, safe before \\bottomrule\n\\makeatother\n",
        "",
    ),
    (
        "% Compile with: pdflatex main && bibtex main && pdflatex main && pdflatex main",
        "% Compile with: pdflatex {0} && bibtex {0} && pdflatex {0} && pdflatex {0}".format(NAME),
    ),
    (
        "% ---- counts generated from data/studies.csv (do not edit by hand)\n",
        "% ---- counts generated from anc/studies.csv\n",
    ),
]:
    assert flat.count(old) == 1, old
    flat = flat.replace(old, new)

assert "\\input{" not in flat and "\\tabinput" not in flat, "includes left"
assert "data/" not in flat and "data_v2/" not in flat, "a data path is left"
out = root / "dist" / (NAME + ".tex")
out.write_text(flat)
print("wrote", out.relative_to(root), "-", len(flat.splitlines()), "lines")
used = sorted(set(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{figures/([^}]+)\}", flat)))
print("figures used:", used)
cites = set()
for m in re.finditer(r"\\cite[tp]?\*?(?:\[[^\]]*\])*\{([^}]+)\}", flat):
    cites.update(k.strip() for k in m.group(1).split(","))
keys = set(re.findall(r"^@\w+\{([^,]+),", (root / "refs.bib").read_text(), flags=re.M))
print("cited keys:", len(cites), "| in refs.bib:", len(keys), "| cited but missing:", sorted(cites - keys), "| never cited:", sorted(keys - cites))
labels = re.findall(r"\\label\{([^}]+)\}", flat)
dup = sorted({l for l in labels if labels.count(l) > 1})
refs = set()
for m in re.finditer(r"\\[Cc]ref\{([^}]+)\}", flat):
    refs.update(k.strip() for k in m.group(1).split(","))
print("labels:", len(labels), "| duplicated:", dup, "| referenced but undefined:", sorted(refs - set(labels)))

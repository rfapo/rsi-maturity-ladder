#!/bin/sh
# Flatten, build and package the paper. Run from the project root: sh tools/build_dist.sh
set -e
root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"
python3 tools/flatten.py
mkdir -p dist/figures dist/anc
cp figures/*.pdf dist/figures/
cp data/*.csv dist/anc/
cp refs.bib dist/refs.bib
cd dist
pdflatex -interaction=nonstopmode -halt-on-error rsi-review.tex > b1.log 2>&1
bibtex rsi-review > bib.log 2>&1
pdflatex -interaction=nonstopmode -halt-on-error rsi-review.tex > b2.log 2>&1
pdflatex -interaction=nonstopmode -halt-on-error rsi-review.tex > b3.log 2>&1
pdflatex -interaction=nonstopmode -halt-on-error rsi-review.tex > b4.log 2>&1
echo "layout warnings in the last pass:"
grep -n -E "Overfull|undefined|Rerun|LaTeX Warning" b4.log || echo "  none"
echo "bibtex warnings: $(grep -c -i warning bib.log || true)"
pdfinfo rsi-review.pdf | grep -E "Pages|Page size"
rm -f b1.log b2.log b3.log b4.log bib.log rsi-review.aux rsi-review.log rsi-review.out rsi-review.blg
cd "$root"
rm -f rsi-review-arxiv-source.zip
(cd dist && zip -q -r ../rsi-review-arxiv-source.zip rsi-review.tex rsi-review.bbl refs.bib README.md figures anc)
echo "zip: $(unzip -l rsi-review-arxiv-source.zip | tail -n 1)"

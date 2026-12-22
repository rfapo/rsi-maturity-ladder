# RSI maturity ladder -- evidence-review package
#
#   make corpus    resolve identities + download every retrievable document
#   make test      every count quoted in the manuscript against the data
#   make paper     build paper/rsi-maturity-ladder-v2.pdf from source
#
# The corpus itself (PDFs and extracted text of third-party papers) is NOT
# committed; `make corpus` rebuilds it from arXiv, OpenAlex-listed OA
# locations, ACL Anthology and OpenReview, logging every request.

PYTHON ?= python3

.PHONY: corpus resolve download status test paper arxiv clean help
.DEFAULT_GOAL := help

corpus: resolve download status ## full retrieval: resolve + download + status

resolve: ## resolve never-opened round-1 records against arXiv/OpenAlex/Crossref
	$(PYTHON) code/download_corpus.py resolve

download: ## download all retrievable documents (~120 PDFs) and extract text
	$(PYTHON) code/download_corpus.py download

status: ## summarise corpus coverage into results/corpus_status.json
	$(PYTHON) code/download_corpus.py status

test: ## pytest tests/ -- manuscript counts vs. committed data
	$(PYTHON) -m pytest tests/ -q

mc: ## Monte Carlo validation of the ladder rules (seeded, stdlib only)
	$(PYTHON) code/mc_validation.py
	$(PYTHON) code/gen_mc_table.py

agreement: ## consolidate the blind third coding and compute agreement
	$(PYTHON) code/coding_agreement.py

paper: ## build the manuscript PDF (pdflatex + bibtex)
	@cd paper && \
	if command -v latexmk >/dev/null 2>&1; then \
	    latexmk -pdf -quiet main.tex; \
	elif command -v pdflatex >/dev/null 2>&1; then \
	    pdflatex -interaction=nonstopmode main.tex >/dev/null && \
	    bibtex main >/dev/null && \
	    pdflatex -interaction=nonstopmode main.tex >/dev/null && \
	    pdflatex -interaction=nonstopmode main.tex >/dev/null; \
	else echo "pdflatex or latexmk required (the document targets pdflatex, as on arXiv)" >&2; exit 1; fi && \
	cp main.pdf rsi-maturity-ladder-v2.pdf
	@echo "wrote paper/rsi-maturity-ladder-v2.pdf"

arxiv: ## bundle the arXiv submission (manuscript + ancillary data)
	@rm -rf build/arxiv && mkdir -p build/arxiv/anc
	@cd paper && cp main.tex refs.bib ../build/arxiv/ && \
	    cp -R sec tables figures ../build/arxiv/
	@cp data/*.csv build/arxiv/anc/
	@cd build/arxiv && zip -qr ../rsi-maturity-ladder-arxiv.zip .
	@echo "wrote build/rsi-maturity-ladder-arxiv.zip"

clean: ## remove build artefacts (never the committed data or the corpus)
	rm -rf build .pytest_cache paper/main.aux paper/main.log paper/main.out \
	    paper/main.bbl paper/main.blg paper/main.fls paper/main.fdb_latexmk
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

help:
	@grep -hE '^[a-z][a-z-]*:.*?## ' $(MAKEFILE_LIST) \
	    | awk 'BEGIN{FS=":.*?## "}{printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

blog-publish: ## copy the blog post (PT + EN) to docs/ (served by GitHub Pages)
	cp paper/blog-rsi.html docs/index.html
	cp paper/blog-rsi.html docs/blog-rsi.html
	cp paper/blog-rsi-en.html docs/blog-rsi-en.html
	cp paper/blog_assets/og-image.jpg docs/og-image.jpg

tables: ## regenerate numbers.tex, corpus counts, sensitivity and the evidence map from data/
	$(PYTHON) code/gen_tables.py
	$(PYTHON) code/gen_evidence_map.py
	$(PYTHON) code/gen_mc_table.py

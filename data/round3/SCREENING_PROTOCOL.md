# Round-3 screening protocol (never-opened round-1 records + OpenReview record 43)

Role: leitor-extrator (reader-extractor) of the RSI evidence review.
Scope: screen and, when eligible, extract — inclusion itself is **proposed**,
final inclusion requires human adjudication (project rule; also the v2
reviewer's instruction that human review of the six direct studies has
priority over corpus growth).

## Binding rules (from skill/references/)
1. Read before considering. No decision from memory of the paper or from an
   abstract alone. The text is in `corpus/text/<key>.txt`. Record `read_mode`:
   `ai_full_text` (entire extracted text read) or `ai_partial_text:<sections>`.
2. Do not invent. Every number cited must exist in the source text; cite the
   section/page where each number or claim appears.
3. Identity first: confirm on the document itself (title page) that title,
   authors and year match the probable identity. If the document is not the
   probable identity, say so.
4. Overlap check: compare against `data/round3/corpus_titles.csv` (107 included
   studies). Same document already included => decision `overlap_already_in_corpus`
   (name the bibkey). A *different* document by the same authors is not overlap.
5. Never claim human review. Never call this a systematic-review inclusion.

## Eligibility (coding-schema.md)
Primary study — implemented system, measurement, experiment, theorem,
calibrated model, or a conceptual analysis of limits — that directly answers
one of the seven axes, with full text available:
  1 self-modifying systems; 2 AI R&D capability and observed acceleration;
  3 data and weight loops; 4 verification and reward hacking;
  5 known limits of LLMs; 6 formal limits; 7 economics of feedback.
Excluded: essays without data or formal argument, news, scenario fiction,
proposals without results, secondary sources, abstract-only.

## For each eligible record, fill the extraction form
- what the loop modifies, or what the study measures
- base-model weights: frozen, updated (how many rounds), reinitialised
- evaluation design: held out from selection? independent evaluator?
- quantitative result, with unit and number of runs (cite section/table)
- was the improver compared with its predecessor? how?
- limitations declared by the authors
- read_mode and version read (e.g. arXiv v2)

## Coding proposal (mark clearly as proposed, coder: AI round-3 agent)
- stratum: D direct (compares earlier vs later improver) / I indirect
  (mechanism or product without that comparison) / C context / T theory /
  M meta-research
- hypothesis rule (v3 numbering): D or M -> H1; axis 7 -> H4; axes 1,3,4 -> H2; else context.
  (H3, acceleration, has no mechanical bucket; the v2 files used H3 for the axis-7
  bucket that is now H4.)
- direction: S supports / M mixed / A against / N neutral (descriptive only)
- evidence_type: E experiment / T theorem / M calibrated model / C conceptual /
  R report not independently verifiable / X meta-research

## Output format
Append to your assigned notes file one block per record:

    ## <key> — <title as printed on the document> (<id>, version read)
    - identity: <confirmed/divergent + what the title page says>
    - overlap: <none | bibkey>
    - decision: <include_candidate | exclude | overlap_already_in_corpus |
      not_retrieved | unresolved_identity> — <reason>
    - axis: <1-7>; stratum: <D/I/C/T/M>; hypothesis: <H1/H2/H3/context>;
      direction: <S/M/A/N>; evidence_type: <E/T/M/C/R/X>   (only if include_candidate)
    - extraction form: (the seven fields above, each with its section/page cite)
    - read_mode: <ai_full_text | ai_partial_text:...>

And one CSV row (no header) to your assigned CSV file, columns:
key,record,identity_confirmed,title,id,year,decision,axis,stratum,hypothesis,direction,evidence_type,read_mode,reason
Use empty strings for fields that do not apply. Quote fields containing commas.

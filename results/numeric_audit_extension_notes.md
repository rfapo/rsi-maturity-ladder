# Numeric audit extension — inspection of the four values not found verbatim

Audit of 19 Dec 2026 over the 24 studies with retrievable text that the v2
audit did not cover (results/numeric_audit_extension.csv): 99 of 103 values
verbatim. The four not found, inspected by hand in the extracted text and
classified with the five categories the v2 reviewer requested:

| study | value | classification | evidence |
|---|---|---|---|
| dong2024synpo | 12.4 | **derived** | +12.4 is the difference of consecutive table values 13.3 → 25.7, both verbatim in the source; the manuscript's Table of rounds declares gains as differences of consecutive values. |
| yi2025escaping | 60,000 | **formatting variant** | the source prints "60K"/"60k" (lines 39, 47, 547, 565, 580 of the extracted text); same value. |
| liu2024lost | 75.8 | **confirmed divergence (versioning)** | not in the text of the published TACL version (`corpus/text/liu2024lost.txt`); the text carries 76.4/76.1 (oracle) and 56.1/56.0 (closed book); positional accuracies appear only in Figure 5. The earlier figure presumably came from a different (arXiv) version read through the account tool in round 2. Manuscript sentence corrected in the v3 draft to the text-verifiable claim (mid-context performance below the 56.1% closed-book baseline); the old figures are withdrawn. |
| liu2024lost | 53.8 | **confirmed divergence (versioning)** | same as above. |

No value was auto-corrected into the data; the manuscript edit replaces the
unverifiable figures with the claim that is verbatim in the published text.
A human check of Figure 5 of the TACL version (or an explicit citation of
the arXiv version with its figures) remains open.

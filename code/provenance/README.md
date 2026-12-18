# Provenance: generator code of the v2 analysis

These scripts produced the v2 master table, LaTeX tables, macros and figures.
They ran in the Claude Science session of 18 Dec 2026 and read their inputs
through the environment of that session (`CS_WORKDIR`, `.cache/v2_inputs`,
and a `sci-core-lit-review` helper kernel that is not part of this package).
They are committed **as provenance**, not as runnable tooling: the committed
CSVs in `data/` are their outputs, and `tests/` verifies those outputs
against the manuscript directly.

- `build_master.py`, `generate_tables.py`, `figures_map_regimes.py`,
  `figure_direct_contrasts.py`, `update_bib.py`, `flatten.py` — the skill's
  copies of the session scripts.
- `session_cells/` — the notebook cells exactly as executed (master build,
  table generator versions `gen_v2`–`gen_v4`, figures).
- `v2_inputs/` — the inputs those cells read (round-2 matrix, publication
  audit, title lookups, row fixes, new-study forms).

To regenerate tables for a v3, adapt the path constants at the top of
`build_master.py` and `generate_tables.py` to this repository layout
(`data/` for inputs, `paper/tables/` for outputs) and replace the helper
`exec` in `generate_tables.py` with plain file writes.

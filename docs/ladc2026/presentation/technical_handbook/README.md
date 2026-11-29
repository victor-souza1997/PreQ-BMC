# PreQ-BMC illustrated technical handbook

Study companion for the LADC 2026 talk. Principal output: `PreQ-BMC_Illustrated_Technical_Handbook.pdf`.

## Layout
- `main.tex` – preamble and chapter list.
- `chapters/` – `front`, `foundations` (Ch. 1–3), `synthesis` (4–6), `verification` (7–11),
  `transfer` (12–14), `worked` (15), `evidence` (16), `discussion` (17–18), `revision` (19–20, references).
- `figures/` – vector PDFs included by `\fig{name}{caption}{}`.
- `figure_sources/draw.py` – Matplotlib source for every figure. Data plots read the frozen CSVs in
  `LADC_2026/results_revision/generated` (path set by `RECORDS` at the top of the script).

## Build
```sh
python3 figure_sources/draw.py          # only if a figure changed; writes figures/*.pdf
latexmk -pdf main.tex                   # TeX Live with newtx, helvet, tabularx, listings, titlesec
cp main.pdf PreQ-BMC_Illustrated_Technical_Handbook.pdf
latexmk -c                              # remove auxiliary files
```

Numerical examples are illustrative unless a caption names a frozen CSV or the manuscript.
No experiment was run to produce this document.

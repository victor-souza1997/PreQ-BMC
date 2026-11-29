# PreQ-BMC SSV illustrated handbook, second edition

[Open the 76-page handbook](../PreQ-BMC_SSV_Illustrated_Technical_Handbook_v2.pdf) · [LaTeX entry point](main.tex) · [Editable figures](figure_sources/) · [Evidence and unresolved questions](EVIDENCE.md) · [Completion record](../COMPLETION_STATUS.md)

This edition retains the original 29-chapter sequence. It contains 46 numbered figures and 37 defense questions. The [first edition](../PreQ-BMC_SSV_Illustrated_Technical_Handbook.pdf) and its sources remain in the parent directory.

## Study the proof

| Pages | Reconstruct at the whiteboard |
|---|---|
| 16–23 | Propagate a signed row through overlapping convolutions, then repeat for two channels, stride and padding. Separate the fixed-point inference divisor 256 from the certificate scale 65,536. |
| 26, 29–31, 34–37 | Trace test 06267. Reconstruct a source-backed endpoint, a signed dense-column identity, two actual L2 windows sharing a coordinate, an integer ReLU breakpoint and the ceiling that produces raw margin 584. |
| 38–43 | Explain which prerequisites relate a successful local assertion to the frozen C. Identify the two rail exclusions, the other 41 rivals, the trusted collector and the sampled binding evidence. |
| 44–49 | Derive the complete three-byte CNN proof. Calculate the box result −1, show the two opposite rounded filters cancel under the relational bound, and find an input attaining the final margin +1. Page 49 is the one-page figure. |
| 50–58, 59–66 | Review the primary 1/80 result, disclosed 2/80 result, per-layer cost, native measurements and supplementary audit. Practice the technical defense questions. |

The [portable test trace](evidence/test_06267_trace.json) is an extract of original records. It contains all 60 harness entries for the illustrated root, the seven shared L4 lemmas, a P2 zero-column example, the 27 terms in one overlapping convolution column and the two test-image cost distributions. The full certificate, generated C and logs are linked from the evidence register.

## Rebuild the PDF

The included vector figures are sufficient to compile the handbook without the research volume. From this directory, use a TeX Live installation with pdfLaTeX, latexmk, newtx, microtype, listings, hyperref and the packages named in `main.tex`.

```sh
mkdir -p build
latexmk -pdf -halt-on-error -interaction=nonstopmode \
  -outdir=build -jobname=PreQ-BMC_SSV_Illustrated_Technical_Handbook_v2 main.tex
cp build/PreQ-BMC_SSV_Illustrated_Technical_Handbook_v2.pdf ..
```

## Edit the figures

`figure_sources/draw.py` redraws the retained vector illustrations, calls `graphs.py` and `obligations.py`, and reads the original credited images and CSVs from the SSV presentation project. `trace_figures.py` draws the five second-edition illustrations. They use Matplotlib and NumPy; the image loader uses Pillow.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 figure_sources/draw.py
PYTHONDONTWRITEBYTECODE=1 python3 figure_sources/trace_figures.py
```


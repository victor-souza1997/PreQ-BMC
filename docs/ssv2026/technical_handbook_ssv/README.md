# PreQ-BMC SSV illustrated technical handbook

[Read the 60-page PDF](PreQ-BMC_SSV_Illustrated_Technical_Handbook.pdf). The English handbook contains 29 chapters, 41 numbered figures, 35 defense questions and a slide-specific review of the SSV v9 presentation.

[Editable LaTeX entry point](main.tex) · [Source and evidence register](EVIDENCE.md) · [Figure sources](figure_sources/) · [Rendered figures](figures/)

## Where to start

- Chapters 6–11 develop interval bounds, real CROWN, signed back-substitution through overlapping convolutions and the historical integer adaptation.
- Chapters 14–19 reconstruct a validation-pilot affine chunk and ReLU breakpoint, then trace their role in composition, output saturation and source binding.
- Chapter 20 gives the hand-worked three-byte CNN. Chapters 25–26 discuss the omission in the original exported checks, the later supplement and diagnostic experiments.
- Chapter 27 contains the defense questions. Chapter 28 records proposed v9 slide corrections. Chapter 29 provides the rapid review and slide map.

## Build the PDF

Use a TeX Live installation with pdfLaTeX, latexmk, NewTX fonts, Helvetica, titlesec, listings, tabularx, caption, fancyhdr, microtype and hyperref. From this handbook directory, run

```sh
mkdir -p build
latexmk -pdf -halt-on-error -interaction=nonstopmode \
  -outdir=build -jobname=PreQ-BMC_SSV_Illustrated_Technical_Handbook main.tex
cp build/PreQ-BMC_SSV_Illustrated_Technical_Handbook.pdf .
```

The PDF figures are included. Compiling the LaTeX works without network access, the external run volume or a solver. The editable material is organized by topic under `chapters/`. The slide register and the rapid review are separate editable chapter files.

## Edit and rebuild the figures

`figure_sources/draw.py` generates the mathematical plots and quantitative charts and calls the two local diagram modules. It uses Python 3, NumPy, Matplotlib and Pillow. The script resolves the preserved study CSVs and three credited source images relative to the existing sibling `presentation_sbesc2026` project. From inside this directory run

```sh
PYTHONDONTWRITEBYTECODE=1 python3 figure_sources/draw.py
```

Figure 2 is reused in the rapid review with its original number. Displayed C and Python excerpts identify abbreviations and pedagogical examples in the surrounding text. The PDF and evidence register distinguish the validation pilot, primary campaign, resource rerun and later audit.

## Edition checks

All 60 final pages were rasterized and inspected. The build resolved all internal references and PDF navigation destinations. The paper, historical source pins, representative generated C, source arithmetic and saved campaign records were checked as described in [the evidence register](EVIDENCE.md). This edition required document compilation, figure generation and arithmetic checks of the teaching examples.


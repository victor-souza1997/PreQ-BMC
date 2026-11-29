# LADC 2026 presentation, LaTeX (Beamer) version

This is a Beamer port of `../LADC2026_PreQ-BMC_UFAM_v15.pptx`. It keeps the same slides, wording, colors, section labels, footer sources and speaker notes. The v15 PPTX/PDF and the handbook were not modified.

## Files
- `main.tex`: the whole deck. Colors are the same hex values as `build/ladc_lib.py`. Each slide has its speaker notes in `\note{}`.
- `figures/`: copies of `../assets/` (SBC and UFAM logos, MNIST sample 3, and the paper's Fig. 2a/2b).
- `LADC2026_PreQ-BMC_UFAM_beamer.pdf`: the slides (43 pages, 16:9).
- `LADC2026_PreQ-BMC_UFAM_beamer_notes.pdf`: each slide with its speaker notes on the right.

## Build
```sh
latexmk -pdf main.tex                                                     # slides  -> main.pdf
pdflatex -jobname=notes "\def\shownotes{}\input{main}"                    # notes   -> notes.pdf (run twice)
```
Requires TeX Live with beamer, TikZ, helvet, listings and colortbl. Every diagram is drawn in TikZ, so there are no external image tools.

## Slide map
Slides 1–16 are the same as in v15. Slide 17 is new. Slides 18–38 are v15 slides 17–37. Slides 39–40 are new backups, and the references are at 41–44.

| Slides | Content |
|---|---|
| 1–16 | Main talk, same as v15 |
| 17 | **New:** Formal Verification Obligations. Covers the robustness property φ_rob, the deterministic endpoint assertion ESBMC checks for each hidden block, the Python composition, the symbolic rival query at the output, and the induction to φ_rob with its premises |
| 18–26 | Main talk, same as v15 slides 17–25 and the thank-you slide |
| 27–38 | v15 backups (notation, Algorithm 1, budget, harness, blocks, outputs, Tables 2/4, cuts, tools, 1/10) |
| 39 | **New:** Why two extremal executions cover the box (handbook Ch. 8) |
| 40 | **New:** Encoder coverage, a boundary example (handbook Ch. 14) |
| 41–44 | References |

**Timing:** slide 17 adds about 55 s to the 20:00 main talk. Shorten the speech on slides 15–16, which slide 17 now formalizes. The timestamps in the notes of slides 18–26 are still the v15 ones.

## Diagrams
Diagrams are drawn in TikZ rather than draw.io. draw.io is not installed here, and TikZ places every block and arrow from coordinates or node anchors, so arrows always start and end on box edges.

The following v15 slides are redrawn in TikZ: 4 (networks), 5 (grid), 6 (C pipeline), 7 (decision boundary), 9 (flow), 12 (methodology), 13 (preimage network), 14 (contracts and intervals), 15 (blocks) and 24 (scope; slide 23 in v15). The new slide 17 is also TikZ. Slide 21 reuses the paper's Fig. 2 images.

## Additions from the handbook and audit notes
These are small additions. Nothing in the main talk changes its claims.
- **Slide 16:** adds the two sign-aware extremum formulas, m = Σ min(wL, wU) and M = Σ max(wL, wU), and the output quantifier. The note says which endpoint gives the minimum.
- **Slide 30:** adds the worked example P = [0.1, 1.2], S = 8 → P̂ = [0, 10], δ = 3 → T̂ = [3, 7].
- **Slide 31:** adds a caption line: with bound tightening, the harness also asserts the endpoints against E^[l]. This comes from the correction register.
- **Slide 33:** adds the example y_t = h + 1, y_j = h, which shows why Eq. 16 can fail when there is no violation.
- **Slide 36:** adds "308 validation attempts: 100 succeeded, 208 timed out".
- **Slides 39–40:** two new backups for the two most likely hard questions, Q2 and Q3 in the handbook.
- **Slide 17:** new main-talk slide that formalizes the robustness property and each ESBMC obligation (see the slide map).

# Changelog

Earlier versions are kept unchanged under `versions/`. Each snapshot contains the `.pptx`, the `.pdf`, the generator, the data, the diagrams and the speaker notes of that version, plus a `SHA256SUMS` file.

## v8_AE — 2026-11-23 (current: `SBESC2026_SSV_PreQ-BMC_v8_AE.pptx`)

This version applies assertion–evidence titles and adds three background slides (intervals, ESBMC/SMT, CROWN → ESBMC) to the user-edited v7. See **`CHANGELOG_SSV_V8.md`** for the full list of changes.

## v7 — 2026-11-22 (`SBESC2026_SSV_PreQ-BMC_v7.pptx`)

The user edited v6 by hand: slides 2–5 changed, a Sidia header symbol was added, and the references and acknowledgment slides were added.

## v6 — 2026-11-22

This version is a GCCE-style academic redesign with two background slides. See **`CHANGELOG_V6.md`** for the full list of changes and the self-critique. Speaker notes are in **`SPEAKER_NOTES_V6.md`**. The generator is `build/build_deck_v6.py`.

## v5 — 2026-11-22 (`versions/v5_20261122/`)

Adds a short formal-methods introduction so the audience does not get lost. The examples are adapted from the reference decks in `Desktop/Estudar`: H. Zhang's ECE598HZ lectures 2 and 7, and the ESBMC talk at ASE 2023.

- **New slide 4, "Formal verification in one slide".** It covers program + property → ESBMC → VERIFIED, FAILED with a counterexample, or unknown. A three-line C example shows both outcomes, and both runs were really executed with ESBMC 7.11: `y ≤ 77` returns VERIFIED, and `y ≤ 76` returns FAILED with counterexample x = 255. Sources: `data/esbmc_demo/`.
- **New slide 5, "Intervals forget correlations; linear bounds keep them".** It uses Zhang's toy network: intervals give y ∈ [−8, 7], while linear bounds and the true range give [−2, 1]. It ties this to our study: the boxes could not prove the 42 margins, and the CROWN chains did.
- **Reference [16]** added: H. Zhang, ECE598HZ lecture notes.
- **Renumbering.** From slide 4 on, every slide moved by **+2**: main slides now run 1–20, backups 21–30, references 31.
- **Timing.** The plan stays at 15:00. Time came from slides 2, 3, 6, 7, 9, 10, 11, 13, 15 and 18, and the speaker notes were tightened. Spoken text is about 1,690 words, roughly 13 minutes.

## v4 — 2026-11-22 (`versions/v4_20261122/`)

This version answers `CODEX_CRITICAL_REVIEW.md`. The response to each point (accepted, partly accepted, or not accepted) is in `CODEX_REVIEW_RESPONSES.md`. Every factual claim was re-checked against the raw records before it was accepted. Main changes:

- **Slide 12.** The title changed from "…no obligation failed" to "One pair certified in the primary run, two after the rerun". The old title was false: each certified image's box stage has 84 FAILED abstract margin checks. The 1/80 and 2/80 results now have equal weight.
- **Slide 13.** The direct-ESBMC rows are labelled as compact int16 C, validation image 3652, interval property. A new row shows the box stage, with "margins FAILED" and a footnote. The slide says "24 verified; 48 attempted".
- **Slide 14.** The run is described as "one pass, encode + forward", with affinity to CPUs 2–5. Latency labels have two decimals. Correct-answer counts are shown next to the truncated accuracy axis. Title: "Logits match the host".
- **Slide 15.** The instruction order is the real disassembly; the int64 build uses `ldr`. The longer loop is presented as a "plausible contributor", not a measured cause.
- **Slide 17.** The findings no longer use "no obligation FAILED". 1.44× is given for the int64 build, and only int16 is said to save RSS.
- **Slides 6–11.**
  - Slide 6: caption saying the arrow to the board is not a proof of the binary.
  - Slide 8: box facts described as "endpoint replay + monotonicity lemmas".
  - Slide 9: layers L0–L4, with each arrow labelled by equation.
  - Slide 10: new takeaway.
  - Slide 11: split labels, a 90% gate, and the A73 cluster / Baklava build.
- **Backups.**
  - 20: 58,695 harnesses.
  - 21: starts with 241 + 264.
  - 22: the test ceiling is separated from the validation diagnostics.
  - 23: the 072 abort times.
  - 24: L2 share of 56% and 58%.
  - 25: headers and per-build maxima.
  - 26: build fingerprint.
  - 27: qualitative comparison.
  - 28: overflow envelope of 33,948,696,576 < 2^35.
- **Notes.** The main speaker notes were cut from about 1,940 to about 1,715 words. Times were moved between slides; the total is still 15:00.
- **Q&A.** Files 01–06 have a "v4 errata" banner and corrected key answers. File 07 was rewritten.
- **Data.** `rq2_cost.csv` has the new labels and the box-stage row. `validation_pilot_layers.csv` has the total 58,695.

## v3 — 2026-11-22 (`versions/v3_20261122/`)

| Slide | Change |
|---|---|
| 6 | The editable two-lane diagram is replaced by the paper's **Fig. 1** (pipeline), from `figures/paper_fig1_pipeline.pdf`, rendered at 300 dpi. Below it, a small editable strip "Inside the ESBMC block" keeps the point that the finders are untrusted and the composition is trusted. The strip is also exported as `diagrams/verification_steps.drawio`. |
| 14 | The paper's **Fig. 2** (vertical tower chart) is now three native PowerPoint charts side by side, with the paper's panels, colors and values: (a) accuracy, (b) median and p95 latency, (c) peak RSS. Below them sit the 100% parity callout and the slowdown figures. |
| Data | `data/rq3_board.csv` now holds the exact Fig. 2 values from `docs/ssv2026/plot_images.py`: median 21.99 / 31.68 / 27.94 ms and p95 22.13 / 31.85 / 28.08 ms. The slide labels (22.0 / 31.7 / 27.9 and 22.1 / 31.9 / 28.1) are unchanged. |
| Figures | New `figures/vim3_deployment_results_horizontal.{pdf,png}`: Fig. 2 redrawn in a horizontal layout with matplotlib (`build/plot_vim3_horizontal.py`), for use outside PowerPoint. The source PDFs of Figs. 1 and 2 are kept in `figures/`. |

No number changed. The slide count is still 29 (18 main) and the planned talk is still 15:00.

## v2 — 2026-11-21 (`versions/v2_20261121/`)

These changes apply the suggestions in `qa_preparation/06_slide_improvements.md` (S1–S16). They narrow the wording to what the evidence supports. **No number changed.**

| Slide | Change |
|---|---|
| 3 | Notes that this tie already appears in the quantized model, and that the C code adds the other sources (S5) |
| 4 | Last-row label changed to "Cost; finder precision limits coverage" (S16) |
| 7 | "ε = 1 raw byte **of the resized 32×32 crop**". Added "accumulator overflow excluded by a static bound (trusted)" (S6) |
| 8 | Speaker notes no longer claim that finder errors "cannot silently enter the proof". They now point to the checker hardening done after submission (S3) |
| 10 | "Box facts: endpoint arithmetic and monotonicity lemmas" replaces "Box blocks on the verbatim C". The trusted column now includes chain-step linkage and the interval argument. The takeaway mentions the re-audit (S4) |
| 11 | Protocol described as "fixed in a versioned protocol before any test run" (S9) |
| 12 | Title changed to "…certified, **no obligation failed**" (was "none refuted"). States that the intervals are Wilson intervals, and that no falsification search was run. Takeaway: "Inconclusive = unknown, in either direction" (S2) |
| 13 | Table groups now name the property: interval (monolithic) vs robustness (decomposed) (S7) |
| 14 | Takeaway gives the sample: 23,490 inferences per build on one pinned A73 core (S8) |
| 15 | Notes say "64-bit accumulator (`smaddl`)" instead of "narrower / 32-bit" (S10) |
| 17 | Finding 2 renamed to "Limited by bound precision and resources". Adds that the pipeline does not search for counterexamples (S1) |
| B21 | Adds the two structural gaps closed by P1 and the supplementary-harness count per image (S11) |
| B22 | Counterexample row now reads "the pipeline certifies, it does not refute" (S13) |
| B23 | Discloses the n = 100 → 80 reduction (before any test run) and the Wilson intervals (S12) |
| B25 | Adds the measurement caveats: no warm-up runs, throttling not observable, unexplained maxima. Corrects the accumulator wording (S10, S14) |
| B28 | **New** slide: ESBMC interval-analysis flags and accumulator overflow (S15) |

The deck now has 29 slides: 18 main slides, 10 backup slides and 1 reference slide. Talk time is unchanged at 15:00.

## v1 — 2026-11-20 (`versions/v1_20261120/`)

The first complete deck: 28 slides, built from the camera-ready (10).

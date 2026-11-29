# SSV v9 — revision report (parts 1 and 2)

**Outputs**
- **Deck:** `SBESC2026_SSV_PreQ-BMC_v9.pptx` and `.pdf`. 48 slides: 27 in the main sequence (24 content slides, plus references, acknowledgment and questions) and 21 backups.
- **Speaker notes:** `SPEAKER_NOTES_SSV_V9.md`. The plan is 17 min 05 s, within the requested 15–20-minute range.
- **Earlier versions:** v8 (`SBESC2026_SSV_PreQ-BMC_v8_AE.pptx`) and v9_draft are unchanged.
- **Generators:** `build/build_v9_draft.py` (part 1, from v8) and `build/build_v9.py` (part 2, from the draft).

## 1. Slides

**Added**

| Slide | Content | Part |
|---|---|---|
| 4 | Adversarial traffic-sign example (Eykholt et al. Fig. 1) | 1 |
| 6 | Objective and contributions | 1 |
| 7 | Local robustness (region → C program → margins, then the three formulas) | 1 |
| 8 | Fixed-point C arithmetic, promoted from backup | 1 |
| 10 | CROWN: linear bounds, with a native ReLU chart | 1 |
| 11 | CROWN: backward propagation | 1 |
| 14 | Verification of generated C obligations | 1 |
| 18 | Experimental configuration, rebuilt | 2 |
| 20 | Verification cost, rebuilt | 2 |
| 21 | On-target execution, rebuilt | 2 |
| 22 | Interpretation of Cortex-A73 latency, without the instruction listing | 2 |
| 23 | Limitations, rebuilt | 2 |
| 24 | Conclusions and future work, rebuilt; keeps the four future-work headings from the user's v7 | 2 |
| backup 28 | From an integer CROWN certificate to an ESBMC obligation (real harnesses) | 2 |

**Modified**

| Slide | Change |
|---|---|
| 2 | Agenda items |
| 9 | Title shortened |
| 12 | SMT, BMC and ESBMC: A ∧ C_k ∧ ¬G and the outcomes |
| 13 | Finder → harnesses → ESBMC → composition |
| 16 | "could not establish the 42 strict margins"; A_l and G_l defined; dependency condition |
| 17 | Trust lists; the camera pipeline and physical perturbations added to "outside" |
| 19 | Colours follow semantics (blue certified, orange inconclusive, red misclassified); finder- vs checker-inconclusive explained; "70 inconclusive ≠ 70 non-robust" |

**Moved to backup**
- The full Cortex-A73 disassembly (old main slide "No inspected loop uses NEON").
- The v8 testing-vs-verification slide.

**Removed** (superseded, but still present in v8)
- The v8 SMT, pipeline and contribution slides.
- The v8 setup, cost, board, limitations and conclusions slides.

**Preserved**
- Title, motivation (slide 3), the tie example (5), interval example (9), workflow figure (15), references and acknowledgment.
- All 19 v8 backups.

## 2. Corrected inconsistencies

- **Box-stage FAILED vs §V-A.** The main slides now say that independent interval bounds "could not establish" the margins. The distinction between preliminary box obligations, required chain obligations and concrete counterexamples is stated on slides 12, 16 and 19. The raw outcome ("margins FAILED¹") stays in the backup cost table.
- **Wording.** "certified int64" became "certificate-linked int64", in slides, tables and notes. "Integer CROWN finder" became "integer CROWN-style finder". The board axis labels are "Int64 / Int16", with a caption saying which file is certificate-linked and that int16 is not certified.
- **Latency.** Single-pass (chart) and three-pass (text) values are now separated and labelled on slide 21.
- **Memory.** Host RAM is "20 GiB". The paper says "20 GB" (Table II); WSL `memory=20GB` means 20 GiB, and MemTotal shows 19.5 GiB. This is listed as a clarification in the traceability file.
- **Time.** "Summed ESBMC time" is used throughout, and slide 20 says explicitly that it is not wall-clock or CPU time.
- **CROWN.** No α-CROWN, β-CROWN or α,β-CROWN claim anywhere. Conventional real-valued CROWN is kept separate from our exact-integer variant (slide 10 footer, slide 13).
- **Section labels.** Duplicated labels on retitled slides came from a bug in `set_title`, now fixed.

## 3. External figures

The only external figure is Eykholt et al. (CVPR 2018), Fig. 1 (right), extracted unmodified from arXiv:1707.08945v5. It is cited on the slide and as reference [17]. All other figures are the paper's own, generated from our data, or editable shapes. Details are in `FIGURE_SOURCES_AND_LICENSES.md`.

## 4. Real certificate example (backup 28)

- **Source.** The external disk with the test-campaign harnesses is still unreadable (`emergency_ro`, I/O errors). A real chain was found in the repository instead: the hardened validation-pilot harnesses (`scratchpad/arch/v2_hardened_l2/`, image 3652). The chain `chain/L2/n3052/upper` was copied to `data/real_chain_3652_L2_n3052_upper/`, and the copies match the manifest hashes.
- **Re-check.** Its four key harnesses (`s0_affine_0`, `s0_affine_close`, `s5_concretize`, `chain_close`) were run again on 2026-11-24 with ESBMC 7.11.0 and the `paper-z3` flags: all VERIFICATION SUCCESSFUL.
- **Labelling.** The slide says this is development data, not a test result.

## 5. Writing and design

- **Titles.** Technical titles where they help (Local robustness, Fixed-point C arithmetic, SMT, BMC and ESBMC, Experimental configuration, Limitations). Conclusion titles where they carry a finding (slides 19, 20, 21).
- **Colour.** Used by meaning: blue for checked or certified, orange for inconclusive, red for misclassified, grey for trusted or neutral.
- **Fonts.** A minimum of 10 pt was applied to body text on the main slides; code and the small section labels are exempt.
- **Branding.** Logos and the Sidia header symbol were kept from the user's v7.

## 6. Remaining issues

1. **Font sizes.** They are below the requested 30–36 pt titles / 20–24 pt body. On this 10-inch-wide slide the equivalents are about 22–27 pt and 15–18 pt; the current titles are 18–22 pt and the body 11–13.5 pt. Enlarging them further would require splitting dense slides (8, 13, 14, 16, 18). This has been left for the authors to decide, given the 17-minute plan.
2. **Time.** The plan is 17:05. If the official SSV slot is 15 minutes, move slide 22 (latency interpretation) and slide 8 (C arithmetic) to backup, saving 70 s, and shorten the notes of slides 13 and 14.
3. **Title-slide label.** The user's v7 text reads "Simpósio Brasileiro de Engenharia de Sistemas Computacionais 2026 · Safe and Secure Vehicles Workshop (SSV)". The request asks for "XVI Symposium on Computing Systems Engineering (SBESC 2026) · Special Session on Safe and Secure Vehicles (SSV 2026)". It was **left as the user wrote it**; please confirm which wording to use.
4. **Paper (2) vs (10).** The request names (2). (10) is used for the numbers, since it is the camera-ready.
5. **Test-campaign harness excerpt.** The test-campaign harnesses could not be shown, because the external disk is unreadable; the backup uses a validation-pilot chain from the same generator and checker.
6. **Eykholt figure.** Reuse with attribution is standard academic practice, but confirm with co-authors or the venue.
7. **Agenda styling.** The user's green, italic style was kept.
8. **Fonts in PowerPoint.** The rendering checks used LibreOffice, which substitutes fonts. Check the final look in PowerPoint.

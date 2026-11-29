# LADC 2026 presentation: critical review (final, v1)

> **Main-track version (v2).** This review was written for the 17-slide deck (v1, kept in `versions/v1/`). For `LADC2026_PreQ-BMC_UFAM_maintrack.pptx`, add 2 to every main-slide number from slide 6 onward (v1 slide 6 became slides 6–7; v1 slides 7–15 are now 8–16; v1 slide 16 is now 18), and backup slide 18 is now 20. The new slides and their checks are in `LADC2026_maintrack_changes.md`.

Reviewed: `LADC2026_PreQ-BMC_UFAM_final.pptx` / `.pdf` (17 main slides, 13 backup slides, 1 references slide). Changes since v1 are in `CHANGELOG_LADC2026.md`; v1 is kept in `versions/v1_20261122/`. Source of truth: the LADC paper, camera-ready text of 2026-11-14. The copy in `docs/papersANDdissertation/` and `Downloads/LADC_2026_João_Victor (9).pdf` have identical text. The manuscript was **not** modified.

## 1. Paper-level inconsistencies found while preparing the talk

These are in the paper, not in the slides. The slides follow the paper's numbers but use the narrower wording.

| # | Where | Issue | How the deck handles it |
|---|---|---|---|
| P1 | Conclusion: "PreQ-BMC certified all 26 evaluated local regions"; Introduction: "establishes end-to-end local robustness under the fixed-point arithmetic semantics" | Stronger than Sec. 5.3, where the 26 are **encoded-domain** contract results. The conclusion itself says real-input transfer needs input-encoding coverage validation. | Slide 12 states what the 26 proofs cover and what they do not. "Certified all 26" is never used. |
| P2 | Abstract: PreQ-BMC "verifies the generated implementation, including input quantization" | In tension with the conclusion. Also, the exported C (`qnn_model.c`, `qnn_forward_fixed(const int64_t* input, …)`) takes integer-encoded inputs; the input quantizer runs in the Python pipeline, not in the C. | Slide 12 says the C consumes integer-encoded inputs and that input-encoding coverage needs separate validation. The abstract's wording is not repeated. |
| P3 | Sec. 5.3: "only 1 of 10 MNIST regions was certified" | The paper does not say which ten regions or which run. In the repository records (the September draft and the results-revision notes), it is an **earlier** campaign on MNIST sample 3 (MNIST 10 and 10×10, five radii each), not the campaign behind Table 2. In the current campaign all 26 runs have raw `final_status = PARTIAL_VERIFIED`. | **Resolved for the talk:** moved to backup slide 18 with its provenance (earlier campaign, earlier pipeline revision, not a subset of the 26). Slide 12 mentions it in one line. Raw reports of that campaign were not found on the external disk; provenance rests on the earlier manuscript draft and the results-revision reviewer map. |
| P4 | Sec. 4 intro: formats chosen to "satisfy robustness properties using the SMT Theory of Fixed-Point Arithmetic" | The experiments run Z3 in bit-vector mode on integer C (Sec. 5.1); fixed-point semantics are explicit integer code, not Baranowski et al.'s fixed-point theory. | The slides say "Z3 in bit-vector mode" only. |
| P5 | Eq. (3): `sat_Q(v) = RHAZ(v, −2^{Q−1}, 2^{Q−1}−1)` | Saturation is written with RHAZ; it should be a clamp to the signed range. | Slide 8 writes saturation as a clamp to [−2^{Q−1}, 2^{Q−1}−1]. |
| P6 | Sec. 4.5: "disjoint maximum β blocks B_1, …, B_β" | Elsewhere β is the **block size** (Table 4, Fig. 2), and Eq. (13) indexes blocks by k. | The slides use "blocks of at most β neurons" and k blocks. |
| P7 | Sec. 4.4: harness "constrains nondeterministic inputs" | The hidden-layer harnesses evaluate deterministic interval endpoints (the paper's next paragraph). Only the output-competitor and cut harnesses use nondeterministic inputs. This is sound, but a reviewer may ask. | Backup harness slide and Q&A explain the endpoint argument. |
| P8 | Table 2, MNIST 100 row "1/1" | The run records show 9 relational-cut validation timeouts in each MNIST 100 run. They do not affect the encoded contracts, but the paper does not mention them. More broadly, 208 of 308 cut validations in the matrix timed out (records only). | Mentioned in the backup speaker notes and in the Q&A; not on main slides. |
| P9 | Sec. 5.3 RQ1: "26 regions in the expanded benchmark suite, including 13 MNIST regions in the primary benchmark suite" | Mixes "expanded" and "primary" for the same suite. | The slides say "26 regions, 16 centres". |
| P10 | Sec. 4.3: "⊕ denotes the Minkowski sum" | Attached to Eq. (11), which does not contain ⊕ (it appears in the next sentence). Also "inputs to layer (j)". | Minor; not repeated. |

## 2. Answers to the review questions

1. **Is the motivation clear?** Yes. Slide 3 has one claim and a hand-made fixed-point example where rounding flips the decision. The example is correct (checked by hand: ⟨1,2⟩, RHAZ(−2/4) = −1) and labelled illustrative. Risk: the example uses F = 2, far coarser than the paper's formats. Say so if asked.
2. **Does the background prepare non-specialists?** Mostly. Slide 4 (testing vs verification) and slide 5 (a table of roles plus the UNSAT/SAT picture) are enough for a dependability audience. DeepPoly and MILP preimages remain abstract. The forward/backward picture on slide 9 is where they become concrete, so slide 5 should be presented briskly.
3. **Is the original contribution identifiable?** Yes. Slide 6 splits "inherited from Quadapter" (grey) from "added in PreQ-BMC". The workflow legend on slide 7 also separates proposers from ESBMC checks.
4. **Is the distinction from Quadapter and QNNVerifier convincing?** It is clear, but it rests on the level of the guarantee, not on results. QNNVerifier was not run, so the "state-space explosion" argument is the paper's, not measured here. Do not overstate it.
5. **Are the fixed-point C semantics correct?** Slide 8 follows Eq. (5) and Sec. 4.4. Weights and inputs are rescaled by 2^{F[l−1]}, and the clamp is written as a clamp (see P5). The kernel description (int128 MAC, RHAZ, bias, clamp, ReLU) matches a generated harness I inspected (`layer_0_block_0_n0_2_Q13_F8.c`).
6. **Is block-wise verification understandable?** Yes. Slide 10 shows 10 neurons grouped as β = 5, 2, 1 with the query count per row, and Eq. (13). The "split, not weakened" line is the message.
7. **Are the 26 encoded-contract outcomes interpreted accurately?** Yes. Slide 12 gives the per-dataset split and the 26-region denominator, and a "Proved / Not proved" panel for what the proofs cover.
8. **Is the deployed-transfer limitation communicated?** Yes. The real-input limitation is on slide 12 and in the conclusions. The earlier 1/10 is no longer shown next to 26/26 as if from the same cohort; it has its own backup slide with provenance.
9. **Are the benchmark comparisons fair?** Yes. Slide 15 names the property in every column header, states the budget and tensor-identity caveats, and says "positioning, not ranking". The cut ablation sits on the same slide without being called an improvement.
10. **Is the evidence sufficient for the conclusions?** For the narrowed conclusions on slide 16, yes. Feasibility on small FC ReLU networks, and smaller maximum-query cost with smaller blocks, are directly supported. The evidence would not support general scalability, end-to-end real-input robustness, or memory savings, and the slides do not claim them. Single timing runs are a weakness.
11. **Academic look rather than corporate?** Yes: white background, dark titles, numbered sections as in the GCCE reference, plain tables, one native-shape flowchart, two native charts. There are no cards, icons, stock images or banners. Two slides (5 and 12) use boxed regions; both carry content, not decoration.
12. **Comfortable to present?** Mostly. Slide 7 (workflow) is dense, with 65 s planned; walk it in three rows, left to right, then right to left, then bottom. Slides 9 and 15 carry two ideas each; keep to the planned time.
13. **Does it fit the time?** The planned narration is 760 s (12 min 40 s) for 17 slides in a provisional 15-minute slot. The notes average about 135 words per minute. Real delivery usually runs 10–15 % longer, so there is little slack. If time is short, shorten slides 5 and 11.
14. **Consistent with UFAM identity?** Yes. The only image in the file is the UFAM coat of arms (`assets/ufam_logo.png`, from the LADC Beamer package, 1763×2296 px, downscaled). There is no Sidia, Samsung, IEEE or GCCE logo or watermark: the template's slides were dropped, and its master and layouts contain no images. "Sidia Institute" appears once, as author affiliation 2 on the title slide, as the paper requires.

## 3. Deck-level weaknesses still open

- **Logo authenticity.** The coat of arms comes from `PreQ_BMC_LADC_2026_Beamer_Expanded.zip`. It looks like the official UFAM brasão, but I did not check it against UFAM's brand manual.
- **Venue label.** Only "LADC 2026"; add the official event name or logo if the organizers require it. The 15-minute slot is an assumption; check the program.
- **Per-network nominal reductions (slide 14).** The paper gives only the 59.6–78.4 % range. The per-network values are the means from `data/cohort_summary.csv`; their extremes match the paper's range.
- **Fonts.** Text is Arial, equations Cambria Math, code Courier New. All ship with Office and Windows.
- **Rendering.** Checked with LibreOffice (Windows) and with ONLYOFFICE's own conversion engine (`x2t.exe` from ONLYOFFICE Desktop, using its font cache). Both render all 31 slides with matching layout, equations, charts, logo and slide-number fields. ONLYOFFICE garbled the ⟨ ⟩ brackets in Arial text; those were replaced. Not opened in Microsoft PowerPoint. `validate.py` passes.
- **Charts.** Fig. 2 is rebuilt as native XY charts from `data/figure_block_cost.csv`; values match Table 4 and the paper's figure. In (b) the three RSS curves coincide, which the caption says.

## 4. Provenance of every number on the main slides

| Slide | Numbers | Source |
|---|---|---|
| 3 | 0.30, −0.20, 1.00, 1.40, ⟨1,2⟩ | Hand-made example (labelled) |
| 11 | shapes, regions, samples, radii, tools, limits | Sec. 5.1, Table 2 |
| 12 | 26/26 (10/3/13), 1/10, 9 inconclusive, 156 runs | Sec. 5.3 |
| 13 | 68.5→2.6 s, 610→190 MiB, 209.2→100.8 s, 14→22 calls; chart points | Table 4, Fig. 2; `data/figure_block_cost.csv` |
| 14 | Q per layer, accuracies, 59.6–78.4 %; per-network means | Table 2, Sec. 5.3; `data/cohort_summary.csv` |
| 15 | Table 3 values; 82.3 %; 26 pairs | Table 3, Sec. 5.3 |
| Backups | Tables 1, 2, 4; Eqs. 9–17; query ledger | Paper; `data/query_stages.csv` (ablation slide only) |

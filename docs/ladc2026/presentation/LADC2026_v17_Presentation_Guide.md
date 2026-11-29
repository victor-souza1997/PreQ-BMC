# PreQ-BMC at LADC 2026 · v17 presenter’s guide

**Planned delivery: 18:30.** The six methodology slides take **5:21** (slides 12–17). The 20-minute slot leaves **1:30** for variation, followed by **5:00** for questions. Slide 27 ends the talk. The 22 appendix slides serve Q&A only.

## Running the talk

One digit connects the first half of the talk. A rounded weight can change a decision. Define the decision to protect, then ask what code actually computes it. In the methodology, keep returning to one hidden neuron. The source model proposes an interval, the integer code computes a value, and the harness checks two bounds. Python carries their overlap to the next layer. After the last hidden layer, compare the target and each rival on the same vector. This makes the experimental result intelligible before the audience sees 26/26.

The timed text is in each PowerPoint slide’s speaker notes. The paragraph marked **For questions only** is outside the script. At a pace of 115 words per minute the 1919-word script takes about 16:41 of continuous speech. The schedule below includes pointing, pauses and slide changes. It is a calculated rehearsal target.

| Slide | Title | Time | Finish | Cue |
|---:|---|---:|---:|---|
| 1 | Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural Networks | 0:21 | 0:21 | Introduce the integer C decision. |
| 2 | Agenda | 0:15 | 0:36 | Trace the route from arithmetic to evidence. |
| 3 | Embedded Inference Under Resource Constraints | 0:41 | 1:17 | Point to the digit and name the memory and compute constraints. |
| 4 | Model Compression for Embedded Inference | 0:33 | 1:50 | Point to the rounded weight in the third diagram. |
| 5 | Fixed-Point Quantization | 0:48 | 2:38 | Point to 0.30, then to 0.25. Decode a stored 1 by dividing by four. |
| 6 | Fixed-Point Layer Arithmetic in C | 0:42 | 3:20 | Follow the five operations. Stop at the pre-activation before adding ReLU. |
| 7 | Quantization and Decision Boundaries | 0:40 | 4:00 | Compare the two signs at the same point. |
| 8 | Local Robustness Property | 0:43 | 4:43 | Read the inequality as “the target beats every rival.” |
| 9 | Implementation-Level Verification | 0:39 | 5:22 | Use the assume, compute and assert lines of the C example. |
| 10 | SMT-Based Bounded Model Checking | 0:41 | 6:03 | Explain the three possible solver outcomes. |
| 11 | Related Work | 0:45 | 6:48 | Identify the verification objective of each method. |
| 12 | PreQ-BMC: Methodology Overview | 0:54 | 7:42 | Follow the upper row to the right, then the lower row to the left. Finish at the output. |
| 13 | Preimage-Guided Quantization | 0:56 | 8:38 | Point to the intermediate layer, then the safe outputs. Read the arrows in both directions. |
| 14 | Layer-Wise Verification | 0:58 | 9:36 | Introduce the C result, then the two independent sources of bounds. |
| 15 | Contract Composition | 0:48 | 10:24 | On the interval drawing, point to minus one and then zero. |
| 16 | Block-Wise Verification of Hidden Layers | 0:48 | 11:12 | Compare the top and bottom rows. Keep the same full input box. |
| 17 | Hidden-Layer and Output Verification Obligations | 0:57 | 12:09 | Contrast two endpoints per hidden neuron with one shared symbolic vector per rival. |
| 18 | Experimental Setup | 0:45 | 12:54 | Explain centers, radii and the 26-region denominator. |
| 19 | Encoded-Domain Verification Results | 0:45 | 13:39 | State the encoded result and explain the raw partial status. |
| 20 | Impact of Block Size on Verification Cost | 0:52 | 14:31 | Read the three budget-matched block rows first. |
| 21 | Block-Size Trend at Hidden Widths 10, 25 and 100 | 0:34 | 15:05 | Follow one network width across block sizes. |
| 22 | Accuracy and Nominal Storage Reduction | 0:46 | 15:51 | Explain one row, then the packing assumption. |
| 23 | Comparison with Quadapter and CEG4N | 0:42 | 16:33 | Name the distinct property next to each tool. |
| 24 | What Does Our Verification Guarantee? | 0:30 | 17:03 | Start at the verified domain on the right. Trace back to the encoder and say which coverage proof is still needed. |
| 25 | Limitations and Future Work | 0:42 | 17:45 | Use the observed cost of wider networks and cut validation to motivate the next steps. |
| 26 | Conclusions | 0:35 | 18:20 | Give the scope, the individual query result and the nominal saving. |
| 27 | Thank you. Questions? | 0:10 | 18:30 | Invite questions. |

## The three sentences to rehearse

1. **Slide 14.** “The backward analysis tells us what interval we want. The forward calculation tells us what the integer layer can produce. ESBMC checks that the C result lies inside both.”
2. **Slide 15.** “Keep the overlap and apply ReLU. Here minus one becomes zero. The green interval is what the next layer may assume.”
3. **Slide 17.** “For one hidden neuron we check two extreme inputs. At the output we compare two scores on the same input. The target must win every comparison.”

## Changes from v15

| v15 → delivered | Edit and reason |
|---|---|
| 5 → 5 | Kept the signed grid and moved format, width, scale and decoding onto the same slide. The original midpoint and clamping examples are available in the notes and arithmetic appendix. |
| 6 → 6 | Moved the format definitions to slide 5. Staged the five C operations in one row and moved the full Eq. 5 to appendix B. |
| 8 → 8 | Kept the MNIST digit and reference-image caption. Set the intended property on two readable equation lines, identified the target and rival, and stated the empirical proof domain. |
| 10 → 10 | Separated the violation query, its three components and its three outcomes. Added the reachability caveat beside the result interpretation. |
| 12 → 12 | Kept the pipeline and retry path. Named integer contract construction, Python composition and the final rival check. Identified the inherited source guidance. |
| 13 → 13 | Kept the original network and colored regions. Put the two directional questions and the ideal preimage inclusion together. Moved target construction and error budgeting to appendices C–D. |
| 14 → 14–15 | Split checking from composition. Slide 14 introduces the assumption, C result, backward-derived contract and forward enclosure. Slide 15 reuses the v15 integer interval drawing and names the owner of each step. This is the only extra main slide. |
| 15 → 16 | Kept all three neuron partitions. Added the query-size motivation and the conjunction of block guarantees. The fully quantified form is in appendix G. |
| 16 → 17 | Replaced the mixed discussion of hidden checks, cuts and output checks by two questions. Juxtaposed deterministic endpoints with a shared symbolic state and moved cuts to appendix I. |
| 17–26 → 18–27 | Preserved the results tables, charts, conclusions and acknowledgments. Slide 24 was hidden in the saved v16 and is now visible in the main talk. It follows real inputs through encoding to the assumed integer domain. Slide 25 replaces the table with two lists. The cost statement is specific to the measured MNIST widths. |
| v15 appendix → 28–49 | Grouped the existing notation, budget, quantified block proof, output obligations and cut ablation with new explanatory pages. Preserved Algorithm 1, the C excerpt, detailed controls, earlier campaign, comparison and four reference pages. |
| All 27 main slides | Replaced timed notes with one speakable script and a separate Q&A paragraph per slide. Kept v15 as the source for all institutional assets and original figures. |

## Equations and proof obligations

**A** marks equations needed to follow the main argument. **B** marks a supporting identity or intuition used when it helps. **C** marks a derivation or expanded query reserved for technical questions. The left column gives the delivered slide number. A paper number denotes the accepted manuscript.

| Slide and class | Question and relation | Where the quantities come from | What is done with the result |
|---|---|---|---|
| 5 · B | What does a code mean? ζ = ⟨I,F⟩, Q = 1 + I + F, S = 2ᶠ, value = n/S. | A candidate specifies integer and fractional widths. The sign bit counts separately. | Decode the grid spacing, representable range and scale that enters the C layer. |
| 7 · B | Can rounding change a decision? The two worked scores are +0.02 and −0.10. | One illustrative point, the same real features and two weight representations. | The sign change motivates a whole-region decision property. |
| 8 · A · Eq. 4 | Must the encoded network rank t above every j for every admissible real x? | The center and radius specify the neighborhood. q is the input encoder. | Define the intended property. The measured proof starts at the first integer box. |
| 10 · A · Eq. 12 in bounded-execution form | Can an allowed bounded C execution violate G? A ∧ Cₖ ∧ ¬G. | The harness supplies assumptions and assertions. ESBMC encodes the program and configured unwinding. | UNSAT discharges that obligation. SAT gives a modeled witness. An unresolved query leaves the candidate open. |
| 13 · A | Which original-network intermediate values are sufficient? P is proposed inside the inverse image of O. | DeepPoly provides forward bounds. The Quadapter-inspired backward MILP proposes P for the remaining source computation f. | Use the proposal to select formats and construct integer contracts. This equation describes the search objective. |
| 14 · A · Eqs. 6–7 | Does every clamped integer pre-activation satisfy its required interval? | A-in is the initial integer box or the previous checked activation box. C produces ẑ. The scaled backward proposal and budget produce G-pre. | The harness checks containment in G-pre and in forward-computed E. Only a checked candidate can propagate. |
| 15 · A · tightened §4.2 | Which box can be passed? A-in-next = ReLU(G-pre ∩ E). | Both intervals were checked for the same pre-activation under the same input assumption. | Python intersects them, maps through ReLU and passes the resulting integer bounds at the same scale. |
| 16 · A summary / 35 · C · Eq. 13 | Why is it enough to check blocks? The layer guarantee is the conjunction of all block guarantees. | The output partition covers every neuron. All blocks use the complete input domain, one format and one kernel. | Every block must pass. The quantified form distributes ∀ over the conjunction. |
| 17 · A | Are the hidden bounds respected? ẑ ∈ G-pre ∩ E. | Two deterministic sign-selected extrema use the quantized row and input box. | ESBMC checks the minimum and maximum results. Monotonic arithmetic extends containment to the full box. |
| 17 · A / 36 · C · Eq. 17 | Does the target strictly beat each rival on the same â? | The final hidden box and any validated cuts constrain one symbolic vector. The C output layer computes both scores. | An accepted result for every rival closes the classification proof. A tie fails. |
| 24 · A (in words) / 39 · C (equation) | Can the encoded result transfer to all real inputs? q(Bε(x₀)) ⊆ A-in[1]. | The left side is the exact encoder image of the real region. The right side is the implemented assumed box. | This additional obligation remains open for the cohort. State the 26 results in the encoded domain. |
| 30 · C · Eq. 5 | What does the C neuron compute? Integer MAC, rounded division by the input scale, bias and signed clamp. | Quantized row and bias use the current scale. The incoming activation has the previous scale. | The hidden pre-activation assertion uses the clamped value. ReLU follows in hidden layers only. |
| 31–32 · C · Eqs. 9–11 | How is a real proposal translated? Outward integer hull, inward budget, then re-expansion. | Real endpoints, candidate scales, source weight magnitudes, predecessor input bounds and inherited budgets. | Reject an empty target. For a nonempty one the harness checks the re-expanded interval, equal to the outward hull. |
| 33–34 · B | Where does E come from, and why are two inputs sufficient? Take product extrema per coordinate, sum, then apply the scalar kernel. | Positive and negative integer weights select endpoints in different orders. Rounding and saturation are monotone for representable intermediates. | The result is exact for each coordinate over the assumed box. A product of these intervals can contain jointly unreachable states. |
| 36 · C · Eq. 16 | Can independent score bounds separate the target and rival? Compare their bounds with output allowances. | Lower target bound, upper competitor bound, per-output error budgets. | Strict separation suffices. Overlap leaves a rival unresolved. Tightening in the evaluated cohort used explicit competitor queries. |
| 37 · C · Eqs. 14–15 | Can a relation remove spurious combinations? Bound Dᵀâ between C⁻ and C⁺, then prove it on the exact integer prefix. | A candidate direction relates hidden coordinates. The original encoded box supplies the inputs for the separate prefix harness. | Only a verified relation may be assumed later. Slide 38 gives the observed cost and outcomes. |

The source-network affine and activation definitions (Eqs. 1–2) underlie the network diagram. The signed quantizer (Eq. 3) is illustrated by the grid. The ordinary post-activation inclusion (Eq. 8) is explained in the slide 15 Q&A notes. The main equality on slide 15 is the tightened rule used by the recorded runs.

## Q&A navigation

| Topic | Slide | Topic | Slide |
|---|---:|---|---:|
| A · Notation, indices and operators | 28–29 | G · Quantified block argument | 35 |
| B · Full integer arithmetic | 30 | H · Output interval test and symbolic proof | 36 |
| C · Integer hull and target | 31 | I · Relational cuts and observed cost | 37–38 |
| D · Budget terms and units | 32 | J · Encoder coverage and trusted chain | 39 |
| E · Computed enclosure | 33 | Algorithm and generated C excerpt | 40–41 |
| F · Endpoint soundness | 34 | Results, controls, comparison, earlier campaign | 42–45 |

References are on slides 46–49. For Eq. 14, a short answer is: “Two neurons that copy the same bit both lie in [0,1]. Their difference must be zero. Equation 14 expresses that relation. Equation 15 checks it for every encoded input before we use it.”

## Scientific checks and open issues

- **The result denominator.** Table 2 covers 10 Iris, 3 Seeds and 13 MNIST configured regions across five principal models and 16 model/sample centers. All 26 passed the encoded contract component. The raw status was PARTIAL_VERIFIED because the optional no-saturation proof was skipped. Clamping is part of the generated arithmetic. The earlier 1/10 campaign has a different revision and success criterion. The separate width-100 case lies outside the 26. [Accepted manuscript, §§5–6](../../papersANDdissertation/LADC_2026_Jo%C3%BDo_Victor%20%281%29.pdf) · [Cohort summary](data/cohort_summary.csv)
- **Accuracy and storage.** The five mean C accuracies, in slide order, are 89.00%, 90.48%, 89.72%, 89.90% and 91.31%. Nominal packed savings relative to FP32 span 59.6–78.4%. These depend on parameter-count weighting and ideal packing. The generated parameter arrays use int64_t. Test-split agreement with the Python reference is empirical. The paper provides no measured packed RAM, energy or hardware latency for this result. [Cohort summary](data/cohort_summary.csv)
- **Cost and baselines.** At MNIST hidden width 10, β = 5 → 1 reduced the maximum hidden query from 68.5 to 2.6 s and sampled RSS from 610 to 190 MiB. Calls rose from 14 to 22. Larger-budget full-width controls were separate runs. In the four corresponding MNIST comparisons, the three tools addressed different obligations. The stage ledger attributes 82.2701% of recorded ESBMC time to cut validation, rounded to 82.3%. The 26 region-matched ablation pairs yielded the same number of verified regions. [Block data](data/figure_block_cost.csv) · [Full-width controls](data/monolithic_controls.csv) · [Matched cases](data/corresponding_baseline_cases.csv) · [Stage ledger](data/query_stages.csv)
- **Source sufficiency and units.** The backward MILP proposes sufficient intermediate regions for the original network. Outward-rounded integer endpoints can extend beyond the proposed real interval. Eq. 11 omits the unit conversion in its printed form. Appendix C makes it explicit. A nonempty deflated target, re-expanded by its allowance, gives the outward integer hull. The integer harness assertions and the output proof carry the classification claim. [Handbook, synthesis chapter](technical_handbook/chapters/synthesis.tex)
- **Arithmetic notation.** The signed saturation expression in §2.2 Eq. 3 uses the rounding name where the code clamps to signed endpoints. Slide 6 and appendix B distinguish rounded division from the subsequent signed clamp. The rounding-error derivation assumes unclipped parameter rounding and a suitable reference range. The hidden-endpoint argument also relies on representable intermediates. [Paper inconsistencies audit](PAPER_INCONSISTENCIES_LADC2026.md)
- **What ESBMC checks.** The high-level description in §4.4 permits a symbolic interpretation. The hidden harness evaluates deterministic sign-selected endpoints. Symbolic vectors appear in the rival checks and in the original-input prefix validation. Eq. 8 describes ordinary composition. The evaluated tightening checks both pre-activation intervals and uses their ReLU-transformed intersection as the next box. Python chaining and wide-integer preconditions remain trusted. [Soundness audit](SOUNDNESS_AUDIT.md) · [Handbook, verification chapter](technical_handbook/chapters/verification.tex)
- **Rivals and solver selection.** Eq. 16 is sufficient in the general pipeline. Analytic-only rival discharge was disabled under the evaluated tightening configuration. The full saved stage ledger has 767 verified competitor queries. Section 5.1 names Z3 generically. The archived commands identify Z3 for MNIST and Bitwuzla for Iris and Seeds. Slide 18 follows the per-query evidence. [Stage ledger](data/query_stages.csv) · [Technical study and evidence index](LADC2026_Technical_Study_and_Defense_Guide.md)
- **Real-input coverage.** Project documentation identifies a rounding edge case involving endpoint conversion to single precision. Coverage for every real perturbation remains a separate proof obligation. A witness in a hidden abstraction by itself does not establish misclassification of a benchmark input. Slide 24 states the required coverage in words. Slide 39 gives the formal inclusion. [Handbook, transfer chapter](technical_handbook/chapters/transfer.tex)

## Three review passes

| Perspective | Walk-through and resulting edit |
|---|---|
| First-time reader | Trace one digit through the grid, a changed decision, the strict target property, a proposed interval and both C checks. Keep the same one-neuron interval drawing between checking and composition. The graph, arrows and definitions introduce P, O, A-in, ẑ, G-pre and E before later slides reuse them. |
| Formal verification researcher | For each equation above identify its domain, computation, quantifiers, verifier and downstream use. Separate per-coordinate extrema from joint reachability, and Python composition from its ESBMC premises. Keep the encoder bridge and the independently validated cut prefix explicit. |
| Presenter | Walk through the notes using each slide’s pointing cue. Split the overloaded layer slide, remove repeated kernel arithmetic, and keep one intelligible answer to “what does a cut do?” in Q&A. Timing is based on the English script and the slide-by-slide allocation. |

## Delivery and layout decisions

This revision starts from the saved v16 Didactic PowerPoint. Its layout and main narrative originate in v15. One additional main slide separates verification from composition. The mathematical appendix uses seven additional slides alongside the original technical backups. The figure examples, experimental data, comparison tables and institutional artwork come from v15. The two-neuron example illustrates Eq. 14 and supplies no experimental data.

The deck uses editable Office Math for the revised equations and editable PowerPoint text, diagrams and captions. Institutional artwork and the original research figures retain their original asset formats. The export was checked in LibreOffice by rendering all 49 pages. Subscripts, superscripts, interval endpoints, equation labels, output order, figure placement and visible slide numbers were inspected, including the first appendix page after the invitation to questions. The PDF is the checked rendering for projection. The timing estimate has not been measured in a live rehearsal.

Sources for the revision are the accepted LADC manuscript, v15, its illustrated handbook, and the saved LADC evidence. [Baseline PPTX](LADC2026_PreQ-BMC_UFAM_v15.pptx) · [Accepted paper](../../papersANDdissertation/LADC_2026_Jo%C3%BDo_Victor%20%281%29.pdf) · [Illustrated handbook](technical_handbook/PreQ-BMC_Illustrated_Technical_Handbook_ladc.pdf)

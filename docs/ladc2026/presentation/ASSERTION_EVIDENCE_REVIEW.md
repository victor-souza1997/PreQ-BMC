# LADC 2026: Assertion–Evidence review (v3 → v4)

**Talk:** 20 min plus 5 min of questions. v4 has 22 main slides with 970 s (16.2 min) of planned narration, from about 1,800 words of script; a rehearsal is likely to take 17–18 min. Backup slides are not timed.

**Framework.** Every substantive main slide has a sentence headline that states its claim (the *assertion*). The body carries the evidence (diagram, equation, chart or table). The explanation is in the notes. Title, agenda, the research-questions slide, conclusions and Q&A keep conventional headings. A small section label above each title keeps the agenda visible.

**Source note.** I applied the Assertion–Evidence principles from Michael Alley's published guidance, but I did not re-read the listed web pages in this session.

## Narrative audit (v3 order)
1. **Motivation was clear,** but v3's slide 4 asked the audience to read a 2-D decision-boundary plot in an introduction.
2. **Notation slide placement.** The notation glossary (v3, slide 6) interrupted the story between "local robustness" and the tools. It is reference material, so it moved to backup.
3. **Tools came before their purpose.** v3 introduced DeepPoly, MILP and ESBMC (slide 7) before the float→C bridge (slide 8). v4 reverses this: the bridge first, then the tools as roles in solving it.
4. **Detail before overview.** The method started with a dense flowchart (v3, slide 11), so readers met every branch before the three stages. v4 opens the method with a three-stage overview; the flowchart is in backup.
5. **Composition was hidden.** v3 put it in the bottom third of the synthesis slide. It is the step that makes the 26/26 claim valid, so v4 gives it its own slide.
6. **Results and RQs were already aligned.** The result titles now name the RQ they answer.
7. **The conclusion already stated findings.** It is kept, with a findings-oriented title.

## Slide-by-slide

| v3 # | v3 title | Main message | Evidence on slide | Action | v4 # | v4 title (assertion) | Time (s) |
|---|---|---|---|---|---|---|---|
| 1 | Title | — | — | Rebrand (full event name, SBC primary) | 1 | Title | 25 |
| 2 | Agenda | — | 7 parts | Keep | 2 | Agenda | 15 |
| 3 | 1. Why quantize neural networks? | Values sit on a grid with a fixed step and range | Number line (0.30 → 0.25, 2.40 → 1.75) | Retitle | 3 | Fixed-point quantization stores every value on a grid with a fixed step and range | 45 |
| 4 | 1. Quantization can change a decision | A small difference flips the class | v3: two calculations + 2-D plot. v4: three-box comparison +0.02/A → −0.25/B | **Simplify; full version to backup** | 4 | Quantization changed the classification in this illustrative example | 35 |
| 5 | 2. Local robustness | One class must win over a whole region | MNIST digit, Eq. 4, accuracy/robustness/correctness table | Retitle | 5 | Local robustness asks one class to win for every input in a region | 55 |
| 6 | 2. Background: Mathematical notation | — | Glossary | **Move to backup (first backup slide)** | B23 | Backup: Mathematical notation | — |
| 7 | 2. Background: preimages, BMC, SMT and ESBMC | (v3: definitions) | Table of tools + BMC flow | **Replace** with a roles diagram, moved after the bridge | 7 | DeepPoly checks the source model, MILP guides synthesis, and ESBMC verifies the C | 45 |
| 8 | 2. From the float network to the generated C | The property must be re-established for C | Two-path diagram + the two inequalities | Retitle; moved before the tools | 6 | A property proved for the float network must be re-established for the generated C | 50 |
| 9 | 3. Related work and positioning | Inherited vs. added; different guarantee types | Two columns + four guarantee lines | Retitle | 8 | PreQ-BMC adds C-level verification to Quadapter's preimage-guided synthesis | 55 |
| 10 | 3. Research questions and contributions | RQ1–RQ3 | RQs + contributions | Retitle | 9 | Three research questions structure the evaluation | 40 |
| 11 | 4. PreQ-BMC workflow | (flowchart) | Full Fig. 1 | **Replace** with a three-stage overview; flowchart to backup | 10 | PreQ-BMC analyzes the source network, synthesizes formats, and verifies the generated C | 55 |
| 12 | 4. Fixed-point semantics and layer contracts | ESBMC checks the deployed kernel | Eq. 5, contract, kernel facts | Retitle | 11 | The generated C fixes rounding, saturation and operation order, and ESBMC checks it | 50 |
| 13 | 4. Preimage-guided synthesis and composition | Preimages give targets | Forward/backward diagram; T equation; check ẑ ∈ T ⊕ [−δ, δ] | **Split**: composition removed | 12 | Backward preimages give each layer a contract target | 45 |
| — | (part of 13) | Each verified box is the next assumption | Chain diagram + three formal lines (checked inclusion, constructed assumption, output ⇒ encoded-domain theorem) | **New slide** | 13 | Layer contracts compose because each verified output box is the next layer's assumption | 55 |
| 14 | 4. Block-wise verification | Blocks split the query, not the obligation | Neuron grouping + Eq. 13 | Retitle | 14 | Block-wise decomposition preserves the layer obligation while reducing query size | 50 |
| 15 | 5. Experimental setup | Scope of the evaluation | Benchmark table, tools | Retitle | 15 | The evaluation covers 26 regions on five small fully connected ReLU networks | 40 |
| 16 | 6. Verification outcomes (RQ1) | 26/26 encoded domain | 26/26 + formal proved / not-yet-shown panel | Retitle | 16 | All 26 encoded-domain contract sets were verified (RQ1) | 55 |
| 17 | 6. Impact of block size (RQ2) | Smaller blocks cut the largest query | Two charts; per-query vs. pipeline lines | Retitle | 17 | Smaller blocks reduced the largest hidden query in the evaluated networks (RQ2) | 55 |
| 18 | 6. Accuracy and quantization (RQ3) | Accuracy kept; savings nominal | Table + three labelled quantities | Retitle | 18 | Selected formats kept 89–91 % C accuracy; the memory savings are nominal (RQ3) | 40 |
| 19 | 6. Comparison with Quadapter and CEG4N | Different properties | Table 3 + ablation | Retitle | 19 | Quadapter, CEG4N and PreQ-BMC prove different properties, so times do not rank them | 50 |
| 20 | 6. Verification scope and trusted assumptions | Proof boundary | Established / not-yet / trusted | Retitle; trusted line now includes the Python input box | 20 | The 26 results hold over the encoded input box, not yet for every real input | 55 |
| 21 | 7. Conclusions and future work | Findings | 3 takeaways, 3 limitations, 4 future items | Retitle | 21 | Conclusions: what the evidence supports | 45 |
| 22 | Questions | — | SBC logo, presenter e-mail | Rebrand | 22 | Thank you. Questions? | 10 |

**New backup slides.**
- B24: numerical example with decision boundaries (v3 slide 4).
- B25: detailed workflow (v3 slide 11).
- B39: author contacts (the five paper e-mails).

The other backups are unchanged, except two wording fixes in B28 and B38.

## Is every headline supported by its evidence?
- **Slides 3, 4.** Illustrative and labelled as such.
- **Slides 5, 6, 11–14.** The equations or diagrams are the evidence.
- **Slide 7.** The roles diagram, plus the sentence "outputs are not assumptions inside that proof", backed by `SOUNDNESS_AUDIT.md` §4.
- **Slide 16.** 26/26 plus the formal statement. The title says "encoded-domain", so it does not overclaim.
- **Slide 17.** Charts. The title says "largest hidden query" and "evaluated networks", the scope of the data.
- **Slide 18.** The table supports 89.00–91.31 %. "Nominal" is backed by the second panel.
- **Slide 19.** The table's column headers name three different properties.
- **Slide 20.** Two columns of established / not yet established items.

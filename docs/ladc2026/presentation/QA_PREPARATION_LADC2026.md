# LADC 2026: Q&A preparation

## V5 presenter index

The Q&A begins on page 21 after the 20-minute talk. Use the following pages during the five-minute discussion.

| Audience question | Answer and page |
|---|---|
| What does 26/26 establish? | Strict target dominance throughout each configured encoded integer box. The independent real-input coverage obligation is open. Pages 16 and 19. |
| Which checks depend on mathematical or implementation assumptions? | Hidden C checks use sign-aware endpoints and monotonicity. Trusted Python passes the checked box forward. The output queries use a common symbolic vector per rival. Pages 12, 14, 25 and 27. |
| Why does splitting preserve the property? | The blocks partition all output indices, and each assumes the same full box and format. Pages 13 and 26. |
| What was the cost of smaller blocks? | The largest hidden query shrank in the equal-budget MNIST 10 observations. Total calls increased from 14 to 22. Pages 17 and 29. |
| Did the cuts add successful cases? | Both settings produced the same encoded-contract count and formats. Cut validation accounted for 82.3% of recorded ESBMC time. Page 30. |
| How should the cross-tool comparison be interpreted? | The four cases use different properties, representations and budgets. Page 31 identifies each tool's obligation. |
| Is the historical one-of-ten result a subset of these proofs? | It counts deployed-transfer outcomes under an earlier pipeline revision. Page 32 gives its scope. |

See [the v5 evidence and timing review](EVIDENCE_V5.md) and [the audit of unresolved issues](OPEN_ISSUES_V5.md).

## Earlier-version Q&A archive

Slide numbers and descriptions below refer to earlier versions of the talk.

Answers use only the LADC paper (camera-ready text, 2026-11-14) and the run records in `data/` (copied from `docs/LADC_2026/results_revision/generated/` on the external disk). When an answer depends on the records rather than on the paper, it says so. Keep answers short; offer the backup slide.

---

**1. Why use preimages at all? Why not just verify the quantized network end to end?**

The preimage tells us, for each layer, which intermediate states are good enough for the remaining floating-point suffix to keep the output property. That gives each layer a target, so formats can be chosen and checked layer by layer, and the solver queries stay small. Verifying the whole network as one query is what QNNVerifier does, and it suffers state-space explosion on dense topologies. Backup: "Algorithm 1 and the preimage step".

**2. What exactly is inherited from Quadapter?**

DeepPoly forward analysis, the MILP backward preimage construction, and the preimage-guided, layer-wise synthesis structure. The paper says so explicitly (Sec. 4, 4.2). What PreQ-BMC adds is the C backend, the bit-precise harnesses, the layer contracts with composition and output obligations, the error budget that turns a preimage into an integer contract, and block-wise verification.

**3. Why verify C rather than an idealized QNN?**

Because the deployed program fixes details an idealized model leaves open: the rounding direction (half away from zero), clamping before ReLU, finite-width accumulation and the order of operations. Different choices can change a decision near a boundary (slide 3 shows a hand-made example). The harness and the backend instantiate the same arithmetic kernel, so the property is checked on the arithmetic we export.

**4. What does ESBMC actually establish?**

For each harness, that the formula Assum ∧ ¬Guar is unsatisfiable (Eq. 12), with all loops fully unwound and unwinding assertions on. So, within the C semantics of the harness, no input in the assumed integer box violates the guarantee. It does not prove compiler correctness, hardware behaviour, or the correctness of DeepPoly/MILP: those only propose; ESBMC decides.

**5. How are layer contracts composed?**

Three kinds of obligation: (i) each layer maps its input box into its guarantee (Eq. 7, by ESBMC); (ii) the post-activation guarantee is contained in the next layer's input assumption (Eq. 8); (iii) the output layer satisfies the margin Ψ_j for every competitor j ≠ t (Eq. 17, by ESBMC). Only when all of them hold is the region reported verified. A single verified layer says nothing about the class.

**6. Why is block-wise decomposition sound?**

The blocks partition the output neurons, every block uses the complete layer assumption and the same format, and universal quantification distributes over conjunction (Eq. 13). Each output neuron depends only on the layer input, not on other outputs of the same layer. Nothing is dropped and no block gets a different format or a smaller domain. Backup: "Why block-wise verification is sound".

**7. What is the difference between encoded-contract verification and deployed transfer?**

The 26 verified regions are proved for every integer input in the **encoded input box** A_in^[1] = q(B_ε(x)). The generated C does not contain the input quantizer: `qnn_forward_fixed` takes integer-encoded inputs, and the real input region is encoded by the pipeline before the C. Claiming robustness for every real-valued input in B_ε(x) also needs a proof that this box contains the deployed encoding of every real input in the region. The paper lists that validation as future work (Sec. 6). So 26/26 is an encoded-domain result, not 26 robustness certificates for real inputs. Main slide 17 (verification scope) is the slide to return to.

**8. Why only 1/10 MNIST regions under the stricter criterion?**

That number is from an **earlier campaign**, run with an earlier pipeline revision on MNIST sample 3: MNIST 10 and MNIST 10×10, five radii each. One region was certified (MNIST 10, ε = 0.25); the other four MNIST 10 radii were margin-inconclusive and all five 10×10 regions were layer-inconclusive. None was refuted. The current campaign covers the same ten regions and verified their encoded-domain contracts, but the two runs used different pipeline revisions, so they are not a paired comparison and the 1/10 is not a subset of the 26. Backup slide 20. (Provenance: the earlier manuscript draft and the results-revision reviewer map; the raw reports of that campaign were not found on the external disk.)

**9. Block size: total runtime vs maximum query cost?**

Smaller blocks reduce the largest single query: MNIST 10, β 5 → 1, 68.5 s → 2.6 s, and 610 → 190 MiB. They also increase the number of calls (14 → 22). In this case total pipeline time still went down (209.2 s → 100.8 s), but for MNIST 25 at β 1 vs 2 the totals are close (1135 s vs 1174 s), and the relational-cut queries can dominate total time anyway. So the claim is about query size and memory, not a general total-time speed-up. The β = 0 and β = 10 controls used 1200 s and 900 s limits, so they are not a controlled comparison.

**10. Why did relational cuts not improve certification coverage?**

With cuts disabled, the same 26 regions passed with identical formats, so in this suite the boxes were already tight enough. Cuts cost a lot: validating them took 82.3 % of recorded ESBMC time, and median cuts-on/off runtime ratios were 4.87, 5.79 and 7.73. In the run records, 208 of 308 cut-validation queries timed out (`data/query_stages.csv`; not in the paper). A cut is only used as an assumption after its validation returns VERIFIED, so a timed-out cut is not used. Twenty of the 26 pairs share a source revision and six do not, so the timing difference is not attributed only to cuts.

**11. Are the nominal parameter savings realized by the current C?**

No. 59.6–78.4 % is computed from the selected bit-widths, as if parameters were packed at those widths. The generated C stores parameters in `int64_t` arrays and computes with `__int128` intermediates (Sec. 5.3), so this backend does not realize the savings. The RSS numbers on the block-size slide are the verifier's memory, not the model's.

**12. Can the method scale to CNNs?**

Not shown. The evaluation covers small fully connected ReLU networks only; the paper says it does not establish scalability to convolutional or substantially larger architectures. Block-wise verification bounds the number of output neurons per query, but query size also grows with fan-in. Larger networks and CNNs are future work.

**13. What remains trusted, or outside the guarantee?**

ESBMC 7.11.0 and Z3; the harness generator (harness and backend share the kernel helpers); representability of every `__int128` intermediate; the input-encoding coverage (see Q7); the C compiler and hardware. DeepPoly, MILP and CBC are untrusted proposers. Backup: "Limitations and trusted assumptions".

---

## Harder follow-ups

**"Your hidden-layer harness has no nondeterministic inputs. Is that really verification?"**
The hidden-layer harnesses compute sign-aware interval endpoints of the affine map over the input box, then apply RHAZ rescaling, bias and clamp. For an affine map over a box those endpoints are attained, and the later operations are monotone, so checking the endpoint interval covers every input in the box (Sec. 4.4). ESBMC checks this computation bit-precisely. The output-competitor harnesses quantify nondeterministic inputs.

**"Section 4 says you use the SMT theory of fixed-point arithmetic. Do you?"**
The experiments run Z3 in bit-vector mode on integer C code (Sec. 5.1). Fixed-point semantics are written out explicitly as integer operations in the C; we do not use Baranowski et al.'s dedicated fixed-point theory. (See the review: the wording in Sec. 4 is loose.)

**"Is CEG4N's timeout a fair comparison?"**
No ranking is claimed. CEG4N proves top-1 equivalence of the float and quantized networks over the region, a different and harder property for these MNIST cases. Budgets differ, and tensor identity between the Keras and ONNX models was not established.

**"Why is Quadapter so much faster?"**
It checks preimage containment on its quantization model, without generating or checking C arithmetic. PreQ-BMC pays for bit-precise C harnesses, block queries, output-margin proofs and, in the matrix, cut validation.

**"Single runs. How stable are the timings?"**
Each configuration has one timing observation. Repeated timing measurements are listed as future work; treat the times as indicative.

**"What happened in the MNIST 100 run?"**
One exploratory run: encoded contracts verified at β = 1, 2 and 5. In each run, 9 relational-cut validation queries hit the 300 s limit (run records; not reported in the paper). It is not part of the 26-region denominator.

---

## Added for the context slides (context_v2)

**"Is the A→B decision flip on slide 4 something you observed?"**
No. It is a hand-made example to show that floating-point and fixed-point arithmetic can disagree near a boundary. It is not an experimental result and not a difference between an ideal QNN and its C code. The plot ignores input rounding; the full fixed-point computation also rounds x2 to 1.5.

**"Does quantization make networks less robust?"**
Not necessarily, and the paper does not claim it. The point is that a property proved for the float network has to be established again under the semantics of the generated program.

**"Your ε is 0.25 on a 0–255 scale. Is that meaningful?"**
It is a small region by design. Because ε can be a fraction of a grey level, the region contains real-valued images; mapping them to the integer box is the input-encoding step whose coverage is not yet validated (slide 19).

**"Is the digit on slide 5 one you verified?"**
It is MNIST test image 3, the centre of the MNIST 10 and 10×10 regions. Table 3 of the paper reports that PreQ-BMC verified its encoded C contracts for MNIST 10 at raw ε = 0.25. That is an encoded-domain result.

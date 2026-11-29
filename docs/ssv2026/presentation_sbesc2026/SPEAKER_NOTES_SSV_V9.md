# Speaker notes — SBESC 2026 SSV talk (v9)

Main slides 1–27; planned 17 min 05 s. References and acknowledgment are shown, not read.

| # | Slide | Time (s) | Cumulative |
|---|---|---:|---:|
| 1 | Title | 20 | 0:20 |
| 2 | Agenda | 15 | 0:35 |
| 3 | Perception networks run as quantized code on vehicle hardware | 30 | 1:05 |
| 4 | Small physical changes can make a sign classifier fail | 30 | 1:35 |
| 5 | A margin that holds for the real-valued model can vanish in fixed-point C | 50 | 2:25 |
| 6 | Research objective and contributions | 40 | 3:05 |
| 7 | Local robustness | 50 | 3:55 |
| 8 | Fixed-point C arithmetic | 40 | 4:35 |
| 9 | Independent interval bounds lose relationships | 45 | 5:20 |
| 10 | CROWN: linear bounds for nonlinear activations | 45 | 6:05 |
| 11 | CROWN: backward propagation of the classification margin | 50 | 6:55 |
| 12 | SMT, BMC and ESBMC | 45 | 7:40 |
| 13 | From CROWN candidate bounds to verified C obligations | 50 | 8:30 |
| 14 | Verification of generated C obligations | 55 | 9:25 |
| 15 | Proofs cover the C source; the board run gives measurements | 40 | 10:05 |
| 16 | Box facts, relational chains and composition | 55 | 11:00 |
| 17 | Verification boundary and trust base | 40 | 11:40 |
| 18 | Experimental configuration | 40 | 12:20 |
| 19 | 1/80 regions certified in the primary run, 2/80 after the rerun | 60 | 13:20 |
| 20 | Decomposition reached the full CNN at substantial checking cost | 50 | 14:10 |
| 21 | On the Cortex-A73, both integer implementations were slower than float32 | 50 | 15:00 |
| 22 | Interpretation of Cortex-A73 latency | 30 | 15:30 |
| 23 | Limitations | 40 | 16:10 |
| 24 | Conclusions and future work | 45 | 16:55 |
| 25 | 9. References | — | 16:55 |
| 26 | 10. Acknowledgment | — | 16:55 |
| 27 | Thank you | 10 | 17:05 |

## 1. Title

[20 s] Assertion: We verify the C code that runs, not only the trained model.

Good morning. I am presenting work done at the Sidia Institute in Manaus. We took a traffic-sign classifier, generated fixed-point C code for it, and asked: can we prove a robustness property for that exact C code, and what does it cost?

## 2. Agenda

[15 s] Assertion: One argument from the numerical gap to what we proved and measured.

I will motivate the problem, define the property, explain intervals, CROWN and ESBMC, show how we combine them, and then report certification, cost and on-target results.

## 3. Perception networks run as quantized code on vehicle hardware

[30 s] Assertion: Perception networks run as quantized code on vehicle hardware.

Evidence on the slide: A real test image from our study (06267), after resizing to 32 × 32.

Traffic-sign recognition is one of the perception tasks in driver assistance. On embedded hardware these networks are often quantized, so the model is smaller and uses integer arithmetic. But a classifier can change its answer when the input changes a little. This image is from our test set; it is one of the two regions we certified.

Remember: The question is about the code that runs on the car's computer.

If asked: Class 40 (roundabout mandatory); resized with the same centre-aligned nearest-neighbour map as the C encoder.

## 4. Small physical changes can make a sign classifier fail

[30 s] Assertion: Small physical changes can make a sign classifier fail.

Evidence on the slide: Eykholt et al. (CVPR 2018): black and white stickers made a road-sign classifier read a Stop sign as Speed Limit 45.

Why do we care? This is a well-known result from the literature. With a few black and white stickers on a real Stop sign, a road-sign classifier read it as Speed Limit 45, in all of their lab images. This is not our experiment, and we do not test stickers. It shows that a network can be right on the normal image and wrong on a slightly changed one. Our question is smaller and exact: for one image, does the class stay the same for every small byte change?

Remember: Networks can fail on small input changes; we ask a smaller, exact question.

If asked: Eykholt et al., Table 1: 100% targeted-attack success for 'Camouflage Art' against LISA-CNN in the lab; 84.8% in drive-by tests (abstract). The clean sign shown is a different photo (GTSRB test image 00251), used only to show a normal Stop sign.

## 5. A margin that holds for the real-valued model can vanish in fixed-point C

[50 s] Assertion: A margin that holds for the real-valued model can vanish in fixed-point C.

Evidence on the slide: Two weights that differ in the real model become the same Q7.8 integer.

A small example, not experimental data. With real weights 0.3010 and 0.2995, class c wins by a small margin. In Q7.8 we multiply by 256 and round: both become 77. The two scores are now equal, and our property needs a strict win, so it fails. The deployed C adds more effects: rescaling after every layer, the rounding mode, a 16-bit clamp and a finite accumulator. So the guarantee we want is about the C code that runs.

Remember: A guarantee must be about the code that runs.

If asked: 0.3010 × 256 = 77.056 → 77 and 0.2995 × 256 = 76.672 → 77 (round half away from zero). A model-level quantized verifier would also see this tie; it may idealize rounding, clamp or accumulator width.

Equation Notation — Presenter Reference (not to be spoken)
- w_c, w_k: weights of the true class c and a competitor k for the same input
- a: the shared input activation (1.0, i.e. Q7.8 code 256)
- z_c − z_k: margin of the real-valued model; g_c − g_k: margin of the fixed-point C program
- Q7.8: 16-bit fixed point with 8 fractional bits; a value v is stored as round(256·v)
- →: 'is stored as'

## 6. Research objective and contributions

[40 s] Assertion: We study whether the generated C can be certified, and how it runs on AAOS.

Evidence on the slide: Objective and the three contributions of the paper.

Our objective: can we establish local robustness for the generated fixed-point C code, and how does that code run on Android Automotive? We make three contributions: a workflow that checks candidate bounds against the real C arithmetic, with the format fixed before verification; a certification criterion that says exactly what must hold; and a pre-registered campaign plus native measurements on the board. We did not invent CROWN or model checking; the contribution is how we combine and evaluate them.

Remember: The contribution is the integration and its evaluation.

If asked: Unlike our LADC work, there is no per-layer format synthesis and no MILP in this campaign. Closest related tools: QNNVerifier (C code, one SMT query), CEG4N and Quadapter (format synthesis); none was run here (backup).

## 7. Local robustness

[50 s] Assertion: Local robustness: every input in the region keeps a positive margin.

Evidence on the slide: Region around test image 06267 → C program → 43 scores; the three formulas below.

Here is the property, first as a picture. Around this test image we take every image whose 3,072 colour values each change by at most one level, all at the same time: up to 3 to the 3,072 images. Each goes through the C program and gives 43 scores. The margin m k is the true class score minus the score of class k. Robustness means all 42 margins stay strictly positive for every image in the region; a tie counts as a failure. Testing can only try some of these images. Verification reasons about all of them symbolically.

Remember: All 42 margins must stay strictly positive for every image in the region.

If asked: Channels at 0 or 255 have only two admissible values, so 3^3072 is an upper bound. ε = 1 byte is 1/256 after normalization. The region is defined on the resized 32×32 RGB bytes.

Equation Notation — Presenter Reference (not to be spoken)
- x: the resized test image (3,072 byte values); x′: any image in the region
- ‖x′ − x‖_∞ ≤ ε: no single value changes by more than ε = 1 level; X: valid byte images
- Q_in: the input encoder (byte b → Q7.8 code b)
- g_c, g_k: scores (logits) of the C program for the true class c and a competitor k
- m_k(x′): margin of the true class over class k; '> 0' excludes ties

## 8. Fixed-point C arithmetic

[40 s] Assertion: The generated C computes each neuron in Q7.8 integer arithmetic.

Evidence on the slide: The six steps of every neuron in the generated C, and the format/storage facts.

This is what the C code actually computes for every neuron. Inputs and weights are Q7.8 integer codes. The products are summed in a signed 128-bit integer, divided by 256 with rounding half away from zero, the bias is added, the value is clamped to the 16-bit range, and hidden layers apply ReLU. Precision and storage are different things: the certified file stores values as int64, the compact build as int16, with the same Q7.8 arithmetic. Overflow of the accumulator is ruled out by a static bound computed in Python.

Remember: This exact integer arithmetic is what we verify.

If asked: Generator: c_qnn_generator.py (mac_i128, div_round_half_away_from_zero_i128, clamp_to_signed_range_i128). After ReLU the value is clamped again. The output layer has no ReLU.

Equation Notation — Presenter Reference (not to be spoken)
- ⟨16, 7, 8⟩: 16 bits in total, 7 integer bits (plus sign), 8 fractional bits
- n · 2^−8: the real value represented by the integer code n (so 256 means 1.0)
- 2^35 ≈ 3.4 × 10^10: the largest per-layer sum of |w|·|a|, far below the __int128 limit

## 9. Independent interval bounds lose relationships

[45 s] Assertion: Independent interval bounds lose relationships between neurons.

Evidence on the slide: A two-input toy network: interval range [−8, 7] versus the true range [−2, 1].

Why are intervals not enough? In this small network, bounding each neuron alone gives y between minus 8 and 7. But y is really minus x1, so the true range is minus 2 to 1. The box allows z1 equal to 4 and z2 equal to minus 3 together, and no single input does that. Keeping the relation, as CROWN does, removes those impossible combinations. In our CNN, the boxes could not prove the margins for this reason.

Remember: Interval boxes may be too loose because they discard dependencies.

If asked: In this linear example substitution is exact. With ReLUs whose sign is not fixed, CROWN replaces ReLU by linear upper and lower bounds, so it is sound but can still be conservative; it does not always give the exact range. Example adapted from H. Zhang, ECE598HZ lecture 7.

Equation Notation — Presenter Reference (not to be spoken)
- x1, x2: the two inputs, each in its own interval
- z1, z2: hidden neurons (linear, no ReLU here)
- y: the output; [a, b] means every value between a and b
- ⇒: 'therefore, by interval arithmetic' (top line) or 'by substitution' (bottom line)

## 10. CROWN: linear bounds for nonlinear activations

[45 s] Assertion: CROWN replaces each nonlinear ReLU by two linear bounds that enclose it.

Evidence on the slide: A plot of ReLU on [−1, 2] with its linear upper bound (2/3)(z + 1) and lower bound 0.

ReLU is nonlinear when the pre-activation interval crosses zero. CROWN constructs conservative linear bounds for this region, so relations can be propagated backward instead of treating each neuron independently. The difficulty is the ReLU. If its input is always negative, ReLU is zero; if always positive, it is the identity. The hard case is when the input can be both, here between minus 1 and 2. CROWN then encloses ReLU between two lines: below by zero, and above by the line through minus 1, 0 and 2, 2, which is two thirds of z plus 1. Every true value lies between them. That turns a nonlinear network into linear inequalities, which are easy to propagate. In our tool the same idea is done in exact integers, and the cases also include the 16-bit clamp.

Remember: Linear bounds enclose the ReLU; they never cut it.

If asked: Our finder uses five ReLU classes (bound-free, no-saturation, lower, upper, two-sided), with integer constants recomputed in C. The choice of lower slope α is what α-CROWN optimizes; our reported campaign does not use α-CROWN.

Equation Notation — Presenter Reference (not to be spoken)
- z: pre-activation of one neuron; [l, u]: its proven lower and upper bound
- u/(u − l) · (z − l): the line through (l, 0) and (u, u), the upper chord
- α: slope of an alternative lower bound αz, any value from 0 to 1 is valid

## 11. CROWN: backward propagation of the classification margin

[50 s] Assertion: CROWN starts from the margin and substitutes linear bounds backwards to the input.

Evidence on the slide: Forward inference vs backward bound propagation; the bound L_k; a worked one-neuron example.

Inference runs forward. CROWN runs backward from the property: it starts from the margin and replaces each layer by its linear bounds, one layer at a time, until the margin is a linear function of the input. The minimum of that linear function over the region, L k, is easy to compute. If L k is positive, the margin is established. If not, we only know the relaxation was too loose; it is not an attack. Small example: 3 minus ReLU of z, with z between minus 1 and 2. ReLU has a negative sign here, so we use its upper bound; the worst case is 1, still positive.

Remember: L_k > 0 proves the margin; L_k ≤ 0 proves nothing either way.

If asked: Over a box, min of aᵀx′ + b takes each x′_i at its lower end if a_i > 0, upper end if a_i < 0. In PreQ-BMC margins are integer, so the finder needs L_k ≥ 1; the division by 256 at each layer is carried exactly as a rounding residual (next slides).

Equation Notation — Presenter Reference (not to be spoken)
- a_k, b_k: coefficients and constant of the final linear lower bound for margin k
- a_kᵀ x′: the weighted sum of the input values; L_k: its minimum over the region
- m(z) = 3 − ReLU(z): a one-neuron toy margin; (2/3)(z + 1): the upper bound of ReLU from the previous slide

## 12. SMT, BMC and ESBMC

[45 s] Assertion: SMT-based BMC decides one C obligation at a time.

Evidence on the slide: A four-line harness run with ESBMC 7.11; the formula A ∧ C_k ∧ ¬G; the three outcomes.

How is one check decided? Each check is a small C program. The assumptions restrict the inputs, the code does the integer arithmetic, and the assertion is the property. Bounded model checking writes the program as constraints; ESBMC builds the formula: assumptions, and the C execution, and not the property. An SMT solver, Z3, looks for a solution. None, UNSAT, means the obligation is verified. A solution, SAT, is a violating assignment for that obligation, like x equals 255 here. A timeout gives no answer.

Remember: UNSAT = verified; SAT = an assignment for that obligation; timeout = no answer.

If asked: Files: data/esbmc_demo/demo_assume.c and demo_assume77.c. In our harnesses loops are fully unwound, so the bound k cuts nothing. FAILED on an abstract obligation (e.g. an interval-box margin) is an assignment of the abstraction, not a byte image that breaks the C inference.

Equation Notation — Presenter Reference (not to be spoken)
- A: the __ESBMC_assume conditions (input assumptions)
- C_k: constraints describing the C code, with loops unrolled up to k
- G: the __ESBMC_assert property; ¬G its negation; ∧: AND
- Satisfiable: some input meets A and C_k but violates G

## 13. From CROWN candidate bounds to verified C obligations

[50 s] Assertion: The CROWN finder proposes; ESBMC checks each proposal in C; Python composes the results.

Evidence on the slide: Pipeline with dashed (candidate), blue (ESBMC-checked) and grey (trusted) steps.

This is how the two tools work together. Our integer CROWN-style finder proposes candidates: bounds for neurons, linear relations, and ReLU relaxation steps, all as exact integers. We do not trust it. Each proposed step is written as a small C harness with the real arithmetic, and ESBMC checks it. A fact is used only after all its checks are verified. Then a Python step composes the facts across layers and binds them to the weights in the C file; that step is trusted. Why both? CROWN alone works over real numbers and is our own code; ESBMC alone did not reach the whole network.

Remember: CROWN proposes, ESBMC checks, Python composes.

If asked: Implementation: crown_chain_export_v2.py (finder), crown_chain_v2.py (harness rendering and checking), aggregate_crown_chain_v2.py (closure). ESBMC does not check the Python finder or the translation itself; harness translation is in the trust base.

Equation Notation — Presenter Reference (not to be spoken)
- B_1(x): the region of all images within one byte level of x per channel

## 14. Verification of generated C obligations

[55 s] Assertion: ESBMC checks each candidate step as C assertions with the deployed integer arithmetic.

Evidence on the slide: Two harnesses taken from the generator crown_chain_v2.py: a shared ReLU lemma and the template of one affine step.

Here is what ESBMC actually sees. On the left, a shared lemma, proved once: if the raw value is below an upper fact, then ReLU of the clamped value is below that fact too. The blue-purple lines are assumptions, the black lines are the deployed computation, the blue lines are what must hold. On the right, one column of a CROWN back-substitution step: the coefficients are multiplied by the real weights, divided by 256 with floor, and the result and the remainder must equal the numbers in the certificate. So the integer CROWN step is re-done in C and checked, rounding included.

Remember: Every CROWN step is re-done in C with the real arithmetic and checked by ESBMC.

If asked: Left: render_relu_class_lemmas (R is the literal raw_abs_limit; a 'lower' variable and its assumption are omitted here). Right: _render_affine; the affine_close harness then checks bias_dot, residual_dot and the rounding term 128·‖λ‖₁, and recomputes the output constant. Shared lemmas and instance checks together give ≈49k–51k harnesses per certified image.

Equation Notation — Presenter Reference (not to be spoken)
- R: the largest raw value the lemma covers; U (upper): an already verified upper fact
- clamp_16(r): r limited to [−32768, 32767]; ReLU: max(0, ·)
- W_rj: deployed weight; λ_r: coefficient from the next layer; G_j = Σ_r W_rj λ_r
- A_j = ⌊G_j / 256⌋: coefficient on the previous layer; R_j = G_j − 256·A_j: the remainder
- |256·round(acc/256) − acc| ≤ 128: the rounding error of one rescale is at most half a step

## 15. Proofs cover the C source; the board run gives measurements

[40 s] Assertion: Proofs cover the C source; the board run gives measurements.

Evidence on the slide: Fig. 1 of the paper: one C file feeds off-line verification and on-target execution.

This is our workflow, Figure 1 of the paper. One C file, identified by its hash, feeds two paths. On the left, ESBMC checks the generated harnesses off-line: that gives the formal result. On the right, the same source is compiled and run on the VIM3 under Android Automotive: that gives latency, memory and output parity. The board path measures; it does not prove the binary or the operating system.

Remember: Left path proves things about the C source; right path measures the binary.

If asked: The compact int16 build is a separate file with the same arithmetic; it is measured, not certified.

## 16. Box facts, relational chains and composition

[55 s] Assertion: Independent interval bounds could not establish the 42 margins; relational chains did.

Evidence on the slide: Per certified image: 589/589 box blocks verified, box margins not established, all 42 chain margins verified; the four composition rules.

This is the interval example from before, inside our real network. Stage one: interval boxes for every neuron, in blocks of 24. ESBMC verified all 589 blocks, but boxes alone could not establish the 42 strict margins, because they forget the relations. Stage two: integer CROWN chains relate each margin to earlier layers; about 50 thousand C harnesses check them, and all 42 margins were verified. Stage three composes the pieces. Composition is not automatic: each layer's established region must fit the next layer's assumption, and every fact needs exactly one verified source.

Remember: Boxes were too loose; the relational chains closed the margins.

If asked: Solver outcomes per certified image (06267 and 04083): box stage 689 calls, 605 VERIFIED, 84 FAILED abstract obligations (42 interval margins + 42 abstract witnesses), marked not required. Detail in backup (verification cost, Table IV).

Equation Notation — Presenter Reference (not to be spoken)
- Q_in(B_ε(x)) ⊆ A_1: the encoded input region fits the first layer's assumption
- ∀a ∈ A_l: f_l^C(a) ∈ G_l: the C code of layer l maps every admissible input into G_l
- G_l ⊆ A_{l+1}: each established region implies the next layer's assumption
- G_L ⊆ {z : z_c > z_k}: every reachable output keeps the true class strictly ahead
- A_l: admissible input region; G_l: established output region; L: last layer

## 17. Verification boundary and trust base

[40 s] Assertion: ESBMC proves local obligations; composition and binding are trusted.

Evidence on the slide: Three columns: proved by ESBMC, trusted Python and tools, outside the guarantee.

This is the honest boundary. ESBMC proves each obligation: box arithmetic, chain steps, rounding and clamp lemmas, and the margin closure. A Python checker composes them and binds them to the weights in the C file; ESBMC only spot-checks that binding. After submission we found that zero-product columns had not been asserted; we checked them separately, and they passed. The compiler, the board, Android Automotive and the int16 build are outside the guarantee.

Remember: The network-level claim is conditional on a trusted Python composition.

If asked: Post-submission supplement: 241 (06267) + 264 (04083) harnesses, all VERIFIED; status 'accepted with supplement'.

## 18. Experimental configuration

[40 s] Assertion: The setup: one CNN, 80 preregistered test regions, one host and one board.

Evidence on the slide: Data partitions, model and accuracy; verification campaign; deployment; four evaluation dimensions.

Training and validation images are split by physical sign track, so no sign appears in both; the official test set is kept apart. The CNN has 14,123 neurons and runs in a global Q7.8 format. During model selection, on validation data, an 8-bit Q3.4 version reached only 80.75 percent, below our 90 percent gate, so we fixed Q7.8 before any verification. We then fixed 80 test images, the radius and all rules in a protocol. We report four things: certification coverage, verification cost, on-target execution, and numerical fidelity.

Remember: Q7.8 was chosen by accuracy, before verification; the 80 regions were fixed in advance.

If asked: Paper §IV-B and Table II. The paper's Table II says '20 GB RAM'; the WSL2 limit was configured as memory=20GB, which WSL interprets as 20 GiB (MemTotal 19.5 GiB visible). Board build: AOSP Baklava (Android 16 pre-release), userdebug.

## 19. 1/80 regions certified in the primary run, 2/80 after the rerun

[60 s] Assertion: 1/80 regions certified in the preregistered run, 2/80 after the disclosed rerun.

Evidence on the slide: Stacked bars for both runs (denominator 80), Wilson intervals, and the outcome categories.

All 80 regions stay in the denominator. In the preregistered run, one region was certified. Some checks had been stopped by the host memory guard; we resumed them with the same certificates and limits but fewer parallel jobs, and one more completed: 2 of 80. There are two kinds of inconclusive outcome. Finder inconclusive: the CROWN-style finder could not produce a strong enough margin bound; 54 regions. Checker inconclusive: the bounds were positive, but checking did not finish within the resources; 16 after the rerun. An inconclusive result does not show that the region is non-robust. Eight images are already misclassified at the centre.

Remember: Inconclusive is not non-robust; the limits were bound precision and checking resources.

If asked: Paper Table III. Refuted (solver-found counterexample) category: 0 in both runs. Among the 72 correctly classified pairs: 1/72 and 2/72. Finder ceiling: 18/80 = 22.5%. We did not run a falsification search, so we do not claim that no adversarial example exists.

## 20. Decomposition reached the full CNN at substantial checking cost

[50 s] Assertion: Decomposition reached the full CNN for the reported cases, at a substantial checking cost.

Evidence on the slide: Left: where one direct ESBMC query stopped. Right: summed chain-stage time and calls per image.

On the left, ESBMC applied directly to one C file, with a simpler interval property: 24 first-layer outputs were verified; 48 ran out of memory; the whole network timed out. On the right, the composed proof for the two certified images: about 49 and 51 thousand chain checks and 12 to 20 hours of ESBMC time summed over calls. These are not wall-clock times, and the memory values add up all parallel jobs. The two sides differ in file, image, solver and property, so this is not a speed comparison. What it shows is that decomposition reached the whole network, at a high cost.

Remember: Complete-network certificates were possible, but each cost about 50 thousand checks.

If asked: Paper Table IV. 11.8 h = 42,541 s, 20.5 h = 73,714 s. 04083 partly ran at 12 jobs. Observed cost 177–188 µs per exported multiply term above ≈4k terms per harness; layer 2 took 56–58% of chain time. Full table in backup.

## 21. On the Cortex-A73, both integer implementations were slower than float32

[50 s] Assertion: On the Cortex-A73, both integer implementations were slower than float32.

Evidence on the slide: Paper Fig. 2: accuracy, single-pass latency (median and p95) and peak RSS for three builds.

We ran three builds on the board: float32, the certificate-linked int64 reference, and a compact int16 build with the same arithmetic. Accuracy is almost the same, nine images apart. Both integer builds were slower: in three passes, 31.67 and 27.75 milliseconds against 21.99 for float32. Only the compact build used less memory than float32. Both integer builds gave exactly the host scores for all 7,830 images. That is measured fidelity, not a proof that the binary is equivalent.

Remember: Bit-exact outputs on the board, but no latency gain; only int16 saves memory.

If asked: Single-pass medians in the chart: 21.99 / 31.68 / 27.94 ms (paper ratios 1.44× and 1.27×). Three-pass ratios: 1.44× and 1.26×. The compact int16 file is not covered by the certificate. Energy, temperature, frequency and CPU utilisation were not measured.

## 22. Interpretation of Cortex-A73 latency

[30 s] Assertion: The integer MAC loops are longer scalar sequences; no inspected loop uses NEON.

Evidence on the slide: objdump of the three board binaries: 6 vs 10 scalar instructions per weight.

Why slower? We looked at the machine code of the inner loops. None uses NEON, not even float32. Float32 needs six scalar instructions per weight; our integer code needs ten, because it accumulates in 128 bits. This is a plausible reason, but we measured whole inferences, not cycles, so we do not claim it is the only cause.

Remember: A plausible contributor, not an isolated cause.

If asked: We only claim 'no NEON in the inspected MAC loops', not for the whole binary. GCC 13.3 -O2 does not vectorize a float reduction without -ffast-math. A 64-bit accumulator would fit the static bound; that would be a new file needing its own certificate.

## 23. Limitations

[40 s] Assertion: The guarantee is local, conditional on trusted steps, and costly.

Evidence on the slide: Three groups: scalability, scope, and trust and deployment.

Three groups of limits. Scalability: 54 regions stopped at the relaxation, 16 at checker resources, and each certificate needs about 50 thousand chain checks. Scope: one network, one radius, resized crops, and a guarantee about the C source under our assumptions. Trust and deployment: translation, composition, binding and the overflow bound are trusted, and we do not verify the executable, the operating system or the hardware.

Remember: Local, conditional and costly.

If asked: The loose-intermediate-bound diagnosis comes from two validation images; it is not shown for all 54 test cases.

## 24. Conclusions and future work

[45 s] Assertion: Integer CROWN-style candidates checked by ESBMC can certify the deployed C locally; precision and cost are the current limits.

To conclude. Integer CROWN-style analysis proposes candidate relations; ESBMC checks the corresponding obligations under the generated fixed-point C arithmetic; with our composition and binding assumptions, these facts establish local robustness for specific regions. That worked for 2 of 80 test regions after the rerun, where a direct query did not reach the whole network. Bound precision and cost are the limits today. On the board the outputs matched exactly, but the integer code was not faster.

Remember: Feasible, transparent about its limits.

If asked: Future-work wording keeps the four headings of the presenter's v7 slide.

## 25. 9. References

Goal: References cited on the slides.

## 26. 10. Acknowledgment

This research is part of Project SEICO, executed by Sidia Institute of Science and Technology in partnership with Samsung Eletrônica da Amazônia LTDA under the cited Brazilian Informatics Law and decree.

## 27. Thank you

[10 s] Assertion: Thank the audience.

Thank you. I am happy to take questions.

If asked: Backup map: see QA_PREPARATION_SSV_V8.md.

---

# Backup slides

## 28. Backup: from an integer CROWN certificate to an ESBMC obligation

Assertion: Backup: one real chain, from candidate relation to ESBMC assertions and the resulting fact.

This is a real chain from the hardened validation pilot. The finder wants an upper bound for neuron 3052 of layer 2. It writes the relation scaled by 2 to the 16 and substitutes backwards. Each step becomes C: here one column, minus 26 times minus 65536, divided by 256, must give exactly 6656 with remainder 0; the step closure recomputes the constant with the rounding term. The last harness evaluates the bound over the input box and asserts the final value 18. All were verified, so the fact 'neuron 3052 is at most 18' can be used by the next layer.

If asked: Files and hashes: data/real_chain_3652_L2_n3052_upper/ (README). −26 × −65536 = 1,703,936; 1,703,936 / 256 = 6656 exactly. −65536 × 195 = −12,779,520; −12,779,520 + ⌊−8,388,608/256⌋ = −12,812,288. ⌊1,180,899 / 65,536⌋ = 18. Same generator and checker as the test campaign; the test harnesses are on the external disk, which was unreadable during this revision.

Equation Notation — Presenter Reference (not to be spoken)
- z_3052: the value of neuron 3052 in layer L2 (Q7.8 code)
- λ: the chain coefficient carried to the current layer (here −2^16 at the start)
- g, q, residual: coefficient times weight, its floor after ÷256, and the remainder
- 128·|λ|: worst-case rounding error of one rescale, scaled by |λ|

## 29. Backup: mathematical notation

Assertion: Backup: one place for all the notation used on the slides.

Use this slide if someone asks what a symbol means.

Equation Notation — Presenter Reference (not to be spoken)
- All symbols are explained in the table itself.

## 30. Backup: Cortex-A73 MAC-loop disassembly (full excerpts)

[30 s] Assertion: No inspected loop uses NEON; the integer loops are longer.

Evidence on the slide: objdump excerpts of the board binaries: 6 scalar instructions per weight for float32, 10 for int16.

We looked at the machine code. No inspected loop uses NEON, not even float32. Our integer loop has ten scalar instructions per weight against six, because the C accumulates in 128 bits. On x86 the int16 build was faster than float32. So this is a likely reason on the A73, but we measured whole inferences, not cycles.

Remember: The longer 128-bit loop is a plausible contributor, not a measured cause.

If asked: The static envelope (< 2^35) would allow a 64-bit accumulator (smaddl); that would be a new file with its own certificate.

## 31. Backup: How ESBMC checks a C property

Goal: How ESBMC checks one C obligation.

This is a simplified version of one generated ReLU lemma. Assumptions restrict the domain: a pre-activation value in a range, and an upper fact that was already proved. The code then uses the deployed clamp helper and ReLU. ESBMC turns this into a verification condition, and Z3 looks for values that satisfy the assumptions but break the assertion. If there are none, the obligation is VERIFIED.

If asked: Toy run with ESBMC 7.11: y = (77x + 128)/256 for any byte x; assert y ≤ 77 → VERIFIED; assert y ≤ 76 → FAILED with x = 255 (data/esbmc_demo).

## 32. Backup: interval vs. linear bounds, full worked example

Goal: Intervals lose the correlations between neurons; linear bounds keep them, which is why we need CROWN-style bounds.

A whole network is too big for one query, so we first bound every neuron. Intervals are cheapest: with x1 in minus 1 to 2 and x2 in minus 2 to 1, z1 lies in minus 2 to 4, z2 in minus 3 to 6, and y in minus 8 to 7. But y is really minus x1, so its true range is minus 2 to 1. Intervals forget that z1 and z2 move together. Linear bound propagation, the idea behind CROWN, keeps each neuron as a linear function of the input and gets minus 2 to 1; with ReLUs it relaxes, so it is sound but not exact.

If asked: Example adapted from H. Zhang, ECE598HZ Lecture 7 (bound propagation; IBP vs. linear bounds). In our study, interval boxes alone left all 42 output margins open for the certified images; the exact-integer CROWN chains closed them.

Equation Notation — Presenter Reference (not to be spoken)
- x1 ∈ [−1, 2], x2 ∈ [−2, 1]: input intervals; z1, z2: hidden neurons; y: output
- Linear (CROWN-style) bound: y written as a linear function of the inputs, here y = −x1

## 33. Backup: roles of CROWN, BMC, SMT and ESBMC

Goal: Give each tool one clear role, and show which parts are trusted.

Four names will come up. CROWN is a bound-propagation method: it relaxes ReLUs with linear bounds and substitutes backwards to bound a neuron or a margin. In our pipeline it only proposes candidates. Bounded model checking turns a program into logical constraints, within fixed limits, and an SMT solver, here Z3, decides those constraints with exact machine integers. ESBMC is the model checker that does this for C. The flow on the right is the whole idea: candidate bounds become small C proof obligations, ESBMC checks each one, and a Python step composes them. That composition and the binding to the weights are trusted, not proved by ESBMC.

Remember: CROWN proposes, ESBMC checks small C obligations, and Python composes them.

If asked: ESBMC never checks the whole CNN in the successful runs: alone, it stopped at 24 first-layer outputs (RQ2). A FAILED obligation means the candidate was wrong or too loose, not that the network is wrong.

## 34. Backup: what the C program computes, and the property

Goal: Make the verified arithmetic and the property concrete.

This is what every neuron in the C file computes. The input byte b becomes the Q7.8 code b. The dot product is accumulated in a signed 128-bit integer, divided by 256 with rounding half away from zero, the bias is added, the value is clamped to 16 bits, and hidden layers apply ReLU. The property below is exactly the one from the background slide, now written for the program g: the true class must strictly beat every other class for every input in the region.

Remember: We verify this integer arithmetic, clamp and rounding included.

If asked: Accumulator overflow is excluded by a static Python envelope: the largest layer bound is 33,948,696,576, below 2^35. The int64 and int16 builds differ only in storage type.

Equation Notation — Presenter Reference (not to be spoken)
- B_ε(x): byte images within ε of x per channel (ε = 1)
- Q_in(x′): the encoded input (byte b → code b)
- g_c, g_k: C-program logits for true class c and competitor k
- ‖x′ − x‖_∞: the largest change over all channels

## 35. Backup: verification cost in detail (paper Table IV)

Goal: Show what the verification cost and where direct checking stopped.

The table has two different experiments. On top, ESBMC directly on a C file: the compact int16 build, a validation image, and a simpler interval property. The whole network timed out; 24 first-layer outputs verified, and more ran out of memory. Below, the composed proof for the two certified test images. The box stage verified its blocks but not the margins; the chain stage proved them with about 49 to 51 thousand calls, and 12 to 20 hours of ESBMC time summed over calls. This is not a controlled comparison; it shows where each configuration stopped.

Remember: About 50 thousand checks and 12–20 hours of summed ESBMC time per certified image.

If asked: Summed time is not wall-clock or CPU time; on validation images checking took 3–5 h at 4 jobs. 04083 partly ran at 12 jobs, hence its larger time and aggregate RSS. Layer 2 took 56–58% of the chain time.

## 36. Backup: What each line of work verifies

Goal: Existing work verifies real-valued models, quantized models, or synthesizes formats; few check the generated program.

I group related work by what it reasons about. Reluplex, Marabou, DeepPoly and CROWN reason about real-valued networks, without finite-width arithmetic. Mistry and colleagues, and QEBVerif, reason about a quantized model, not the generated code. QNNVerifier is closest: SMT-based model checking of a C implementation, as one query. CEG4N and Quadapter synthesize quantization formats. We take a given C file and ask for local robustness of exactly its arithmetic.

If asked: We did not run QNNVerifier, CEG4N or Quadapter. The monolithic ESBMC baseline in RQ2 is the QNNVerifier-style C-level comparison, run on our own artifact.

## 37. Backup: Composition: verified pieces become a network claim

Goal: Layer contracts compose into the network property; the links between layers are essential.

Each layer has an admissible input region A and a proved output region G. ESBMC proves, per block or chain, that the C layer maps A into G. The links matter: the encoded input ball must fit the first A, each G must fit the next A, and the last G must keep every margin strictly positive. If all hold, every input in the ball is covered under the implemented integer semantics.

If asked: Layer sizes: conv 5×5 stride 2 (6,144 outputs), conv (4,096), conv (3,072), 2×2 depthwise pooling stored dense (768), dense output (43). Interval boxes did not close the 84 output margins of the reported certified cases; CROWN chains did.

Equation Notation — Presenter Reference (not to be spoken)
- (3) Q_in(B_ε(x)) ⊆ A_1; (4) ∀a ∈ A_l: f_l^C(a) ∈ G_l; (5) G_l ⊆ A_{l+1}; (6) G_L ⊆ {z : z_c > z_k}
- A_l: assumed input region of layer l; G_l: proved output region; f_l^C: the C code of layer l

## 38. Backup: Bit-precise semantics: pseudocode for a hidden layer

Goal: Backup: the exact per-neuron arithmetic in the generated C.

This is the per-neuron code the generator emits, shortened. The accumulator is signed 128-bit. Rounding is half away from zero on the dot product, then the bias is added, then the value is clamped to the 16-bit range, ReLU is applied on hidden layers, and the value is clamped again. Overflow of the accumulator is excluded by a Python-computed static bound, which is part of the trusted base; sampled ESBMC arithmetic-safety checks are separate.

If asked: Helper names are those of the deployed file (mac_i128, div_round_half_away_from_zero_i128, clamp_to_signed_range_i128). Measured layer accumulators stay below 2^35.

## 39. Backup: From certificate to ESBMC harnesses

Goal: Backup: how a certificate becomes C harnesses.

A certificate contains box facts and CROWN chains. The checker renders them into straight-line harnesses, with constants recomputed in C. Affine chunks assert the exact integer coefficients of a back-substitution step; ReLU chunks use five shared lemma classes; a rounding lemma is proved on the deployed kernel; breakpoint checks and a margin clamp-closure finish the chain. All loops are fully unwound. The per-layer counts on the right are from the hardened run on validation image 3652, where all 58,695 harnesses were verified.

If asked: Validation pilot 3652 is development data, not a test result.

## 40. Backup: Trust base and post-submission re-audit

Goal: Backup: the trust base, and the post-submission coverage re-audit.

These are the components the network-level claim relies on but ESBMC does not prove. After submission we found that the original exports lacked assertions for zero-product affine columns, and that two structural checks were missing: a chain could skip a layer, and a fact could cite another neuron's chain. Both test exports pass the added structural checks. The missing columns were checked in supplementary harnesses with the original settings: 241 for 06267 and 264 for 04083, all VERIFIED. Across seven saved exports that is 1,510 harnesses. The status of both test exports is accepted with supplement: the published results stand, but their justification now includes this later evidence.

If asked: Zero-product columns: 448 (06267) and 535 (04083). Coverage complete in all 35 shards of 7 exports (2 test, 5 validation); 241 s summed ESBMC time for the supplement. Old shard summaries never edited.

## 41. Backup: Inconclusive outcomes: meaning and causes

Goal: Backup: what each outcome means, the test ceiling, and the validation diagnostics.

Finder-inconclusive means the untrusted CROWN bound stayed below one for at least one competitor; that is a property of the relaxation, not a reachable counterexample. Checker-inconclusive means the finder was positive but host free memory fell below the 6 GiB guard; in-flight chain obligations ended UNKNOWN or MEMOUT. On the test sample, 18 pairs were finder-positive, so 22.5 percent is the ceiling of this finder. Separately, on two validation images, the bound lost a few hundred units with exact intermediate bounds but thousands with the inherited ε = 1 bounds; refinements improved bounds but certified no extra image. That diagnosis covers two validation images, not all 54 test pairs.

If asked: Validation campaign of 2026-10-14 (n = 20, seed 20261014): 5/20 VERIFIED; a separate sample, never pooled with the test cohort.

## 42. Backup: The disclosed rerun

Goal: Backup: what the disclosed rerun changed, and what it did not.

The workstation froze and rebooted three times during the campaign because the Linux page cache starved host memory. The protocol was amended three times, changing only the number of parallel ESBMC jobs. Obligations, per-call limits, solver profile, pinned sources, certificates, sample and outcome rules were unchanged; the number of jobs changed only whether a check finished before a memory abort. The rerun resumed each aborted image at the aborted layer shard. Image 04083 finished layer 4 with four jobs, and aggregation re-checked all 50,851 harness hashes. The other 16 aborted again.

If asked: Amendments: 7aa4a929 (4→12 jobs), b390496e (12→6), 23e4fcf3 (6→4). Two ledgers are kept: results_preregistered_primary.json and results.json.

## 43. Backup: Verification scalability

Goal: Backup: where the verification cost went, and what we did not measure.

In our runs, checking cost per exported multiply term was flat at 177 to 188 microseconds above about 4,000 terms per harness. Layer 2 took the largest share: 56 and 58 percent of summed chain time for the two test certificates. Splitting harnesses more finely added calls without lowering total time. Depth is the harder wall: on a deeper model explored during model selection, sound interval boxes at one byte saturated to the full 16-bit range by block 4. We did not sweep the radius or network size.

If asked: Layer 2 hours: 6.66 of 11.82 (06267), 11.97 of 20.48 (04083); pilot 3652: 7.97 of 13.92. The paper states 57–69%. Wall time per validation image: screening ≈ 35–45 s; box stage ≈ 650–800 s; checking 3–5 h at 4 jobs. Deeper model: conv24_48_96_128_dense384, 91.54% test; block 5 gave no verdict after ≈ 22 min at 20.3 GB.

## 44. Backup: Cortex-A73 and host performance

Goal: Backup: complete performance table, A73 and host.

This table puts the board and host numbers side by side. The ordering of int16 and float32 flips between platforms, which is why we do not call the slowdown intrinsic. The certificate-linked int64 file has the largest static size and resident set; only the compact int16 build is smaller than float32.

If asked: A73: three passes over 7,830 images (23,490 inferences per build), taskset -c 2-5, one thread; memory in a separate one-image × 1,000 run. Static size: GNU size text + data, decimal MB, BSS excluded. The depthwise 2×2 layer is stored dense in all builds (767 of 147,456 entries non-zero).

## 45. Backup: Scope of the Android Automotive claims

Goal: Backup: what the Android Automotive part does and does not claim.

Android Automotive is the deployment target. We ran the certified C, unmodified, as a native executable in an AAOS build on the VIM3, and its integer outputs matched the host. We did not integrate it into an AAOS service, a vehicle HAL or an app, and we verify nothing in the operating system. NDK or JNI integration and a vehicle HAL are future work.

If asked: Build fingerprint: Android/aosp_yukawa_car/vim3:Baklava/BP1A.250505.005.B1:userdebug; ro.build.version.release 15, codename Baklava, SDK 35, preview SDK 1 (an Android 16 pre-release build); kernel 7.1.0 mainline, 4 KiB pages. Benchmark: taskset -c 2-5, one thread.

## 46. Backup: Differences from QNNVerifier, CEG4N and Quadapter

Goal: Backup: how this differs from QNNVerifier, CEG4N and Quadapter.

QNNVerifier verifies C implementations of quantized networks with SMT-based model checking. Our separate baseline ran ESBMC directly on the compact C file in that spirit; we did not run QNNVerifier. CEG4N uses verification to guide quantization refinement and checks classification equivalence between networks. Quadapter synthesizes layer-wise formats with backward preimages and MILP under-approximations. Both solve synthesis problems. We take a fixed format and a given generated C file and certify local robustness of that program.

If asked: No quantitative comparison with these tools was run; the paper states this as a threat to validity.

## 47. Backup: Interval-analysis flags and overflow

Goal: Backup: ESBMC interval-analysis flags and accumulator overflow.

Two items in the trust base deserve a direct answer. First, the pinned profile enables ESBMC's interval analysis and its simplification, so ESBMC's abstract interpreter is trusted. After the campaign, on one validation image, 66 sampled obligations were still VERIFIED without those flags; that is reassurance, not a re-proof of the test certificates. Second, accumulator overflow is excluded by a static envelope computed in Python: the largest layer envelope is about 3.4 times 10 to the 10, below 2 to the 35, far inside the 128-bit accumulator.

If asked: Envelopes per layer (proof_summary.json, accumulator_safety): 892,108,800; 658,243,584; 3,963,617,280; 33,948,696,576; 5,435,817,984 — status PROVED_BY_STATIC_INTEGER_BOUND (Python). Sampled post-hoc checks with --overflow-check and UBSan on image 3652 were clean.

Equation Notation — Presenter Reference (not to be spoken)
- Σ|w|·|a|: sum over a neuron's terms of |weight| × |input|, the overflow envelope
- 2^35 ≈ 3.4 × 10^10; 2^127: the largest signed __int128 value (approximately)

## 48. Backup: testing vs. formal verification (v8 slide 5)

[40 s] Assertion: A proof must cover every input in the region, not a sample of it.

Evidence on the slide: The same test image and its region: every channel may move by one level, up to 3^3072 images.

Testing runs chosen inputs; that is good evidence, but only for those inputs. Formal verification asks whether a property holds for every input in a domain. Our domain is this crop, where every colour value may change by one level, all at once: up to 3 to the 3,072 images. The property is that the true class keeps a strictly higher score than all 42 others. A proof covers that whole region, and only that region.

Remember: A proof covers every input in one small region, not every traffic sign.

If asked: Channels at 0 or 255 have two admissible values, so 3^3072 is an upper bound. ε = 1 byte is 1/256 after normalization.

Equation Notation — Presenter Reference (not to be spoken)
- B_1(x): all byte images whose channels differ from image x by at most 1
- x′: any image in that region
- g_c(x′), g_k(x′): scores (logits) of the C program for the true class c and a class k
- k ≠ c: every other class (42 competitors)

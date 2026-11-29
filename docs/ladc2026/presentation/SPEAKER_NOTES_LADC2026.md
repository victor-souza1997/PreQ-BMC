# LADC 2026: speaker notes

Deck: `LADC2026_PreQ-BMC_UFAM_maintrack.pptx`. Main slides: 19; planned narration 16 min 20 s (about 16.3 min), inside a provisional 15-minute slot. Backup slides have no planned time.

Durations are estimates at roughly 135–145 words per minute, plus time to point at figures.

## Slide 1: Title (25 s)

**Goal.** Introduce the work, the group and the question.

Hello, everyone. I am João Victor de Souza, from the Federal University of Amazonas. This is joint work with Janislley de Sousa, Iury Bessa, Eddie Filho and Lucas Cordeiro. Our question: when we quantize a neural network and generate C code for it, can we prove properties of that C code, and not only of the model we started from?

**Main result.** We verify the generated fixed-point C, not only the trained model.

_Narration: 60 words._

## Slide 2: Agenda (20 s)

**Goal.** Show the structure of the talk.

I will start with the motivation and the background we need. Then I will position the work against Quadapter, CEG4N and QNNVerifier, present the methodology and the experimental setup, discuss the results and what exactly they prove, and finish with conclusions and future work.

_Narration: 44 words._

## Slide 3: 1. Motivation: quantization changes the program (60 s)

**Goal.** Show that quantization changes what the program computes.

Quantization replaces floating-point values with fixed-point integers. That reduces memory and arithmetic cost, which is why it is common in embedded inference. But it is not a neutral change: rounding, rescaling, saturation and finite-width accumulation change what the program computes. Here is a small illustrative example with two fractional bits. In floating point the score is plus 0.02, so the input goes to class A. After quantization, the integer accumulator gives minus 2, and rescaling with round-half-away-from-zero gives minus 1, which is minus 0.25. The sign flips, and so does the decision. So a guarantee proved for the floating-point network, or for an idealized quantized model, does not automatically hold for the deployed program. In a dependable embedded system, that is exactly the kind of gap we want to close before deployment.

**Main result.** A guarantee for the model is not a guarantee for the generated C.

**If asked.** The example is constructed by hand for the slide; it is not taken from the experiments. Format <I, F> = <1, 2>, so Q = 4 bits, resolution 0.25, range [-2.0, 1.75]. Weights and inputs are rounded with RHAZ; the product carries scale 2^4 and is rescaled by 2^2 as in Eq. (5).

_Narration: 132 words._

## Slide 4: 2. Background: testing vs. formal verification (45 s)

**Goal.** Contrast testing with formal verification over a region.

Testing runs selected inputs and checks the outputs. It is very useful, but it covers only the points we tried. Formal verification asks a different question: does a property hold for every input in a specified region? Here the region is an L-infinity ball of radius epsilon around an input, and the property is local robustness: the target class keeps the largest score for every input in the ball. The answer is only as good as the model of the program and the stated assumptions. That is why, in this work, the model is the generated C code itself.

**Main result.** Verification covers the whole region, under a stated program model and assumptions.

**If asked.** The ball is clipped to the valid input domain (Sec. 2.3); q(·) includes input clipping and quantization, so the property is stated on the quantized network applied to q(x).

_Narration: 99 words._

## Slide 5: 2. Background: preimages, BMC, SMT and ESBMC (55 s)

**Goal.** Give each tool a clear role before the method.

Five ingredients appear in the method. DeepPoly propagates the input region forward through the floating-point network and over-approximates the reachable activations. MILP preimages go backward from the safe output region and describe intermediate regions that are sufficient for the property. Both of these come from the Quadapter methodology, and we use them to guide synthesis. Bounded model checking turns a C program and the negation of its property into a logical formula, and an SMT solver decides it: unsatisfiable means the property holds within the bound; satisfiable gives a counterexample. ESBMC is the model checker that discharges our C obligations. A timeout or a memory-out is reported as inconclusive; it is never counted as a proof or as a refutation.

**Main result.** DeepPoly and MILP propose; ESBMC decides on the C code.

**If asked.** MILP results alone are not certificates (Sec. 4.9). ESBMC 7.11.0 runs Z3 in bit-vector mode with full loop unwinding and unwinding assertions, so the bound covers every loop iteration.

_Narration: 120 words._

## Slide 6: 3. Related work and positioning (60 s)

**Goal.** Separate what is inherited from Quadapter from what PreQ-BMC adds; name guarantee types.

Before the method, let me be precise about what is ours. From Quadapter we inherit the analysis side: DeepPoly as the forward abstraction, the MILP backward preimages, and the idea of a layer-wise, preimage-guided search over formats. What PreQ-BMC adds is the implementation side: we generate C harnesses that use the deployed integer arithmetic, ESBMC checks every certifying obligation, layer contracts are composed with explicit inclusion and output-margin proofs, and dense layers are split into neuron blocks. The related tools prove different kinds of guarantees. QNNVerifier runs ESBMC on an existing implementation, as one monolithic query, with no format synthesis. CEG4N synthesizes formats and proves top-1 equivalence between the float and quantized networks. Quadapter proves preimage containment on its quantization model. So when I compare with them later, I am comparing guarantee types, not ranking tools.

**Main result.** Analysis is inherited from Quadapter; the C-level checking, contracts and blocks are ours.

**If asked.** QNNVerifier: ESBMC on a pre-existing quantized implementation under uniform precision, monolithic. CEG4N: counterexample-guided bit-width refinement at the model level. Quadapter: backward preimages for layer-wise synthesis at the model level. Full table: backup slide 'Related work in detail'.

_Narration: 136 words._

## Slide 7: 3. Research questions and contributions (50 s)

**Goal.** State the research question, the three RQs and the contributions.

Our research question is: how can we synthesize fixed-point formats and, at the same time, obtain formal guarantees about the arithmetic of the generated C? We break it into three questions. RQ1: how many of the selected input regions can be verified. RQ2: whether block-wise verification reduces query time or memory compared with a monolithic baseline. RQ3: what accuracy and memory reduction the synthesized formats give. The contributions follow from that: the methodology that combines preimage-guided synthesis with checks on generated C, the layer contracts and their composition, the block-wise strategy, and an implementation evaluated on five networks and three datasets.

**Main result.** Three RQs: how many regions verify, what blocks buy, what accuracy and memory cost.

**If asked.** The RQs are stated in Sec. 4.9 of the paper. RQ1 is answered at the encoded-domain level (slide 13); RQ2 by the block-size runs (slide 14); RQ3 by Table 2 (slide 15).

_Narration: 101 words._

## Slide 8: 4. PreQ-BMC workflow (75 s)

**Goal.** Walk through Fig. 1: the decision points and the failure outcomes.

This is the workflow, redrawn from Figure 1 of the paper. We start from the trained network, the input, the radius and the target class, together with a set of candidate formats. DeepPoly must first establish the property for the floating-point source; otherwise the region is not eligible. The MILP preimages give one admissible region per layer. Layer by layer, we pick a candidate format, derive an error budget, build an integer contract from the preimage, and ask ESBMC to verify every neuron block. If all blocks verify, the post-activation guarantee becomes the assumption of the next layer. If not, we try the next candidate; when none is left, the outcome is inconclusive. After the hidden layers, the output layer has its own proof: the target logit must exceed every competitor. Only then is the region reported as verified, over the encoded input box. Notice that every failure path ends in inconclusive or not eligible; the workflow never turns a solver failure into a refutation.

**Main result.** A region is verified only when every block, inclusion and output obligation holds.

**If asked.** Algorithm 1 in the paper is the same loop. Candidates are tried in the order of the format set Phi; the first format that verifies is kept for that layer. Vacuity: each accepted assumption is checked for satisfiability (Sec. 4.8).

_Narration: 165 words._

## Slide 9: 4. Fixed-point semantics and layer contracts (60 s)

**Goal.** Explain the fixed-point format, the deployed affine computation and a layer contract.

Each layer has a signed fixed-point format with I integer bits and F fractional bits, so Q equals one plus I plus F. The deployed affine computation multiplies integer weights and activations, rescales with round-half-away-from-zero, adds the bias, and saturates to Q bits; hidden layers then apply ReLU. A layer contract is a pair: an integer input box and an admissible box for the clamped pre-activation. The obligation is that every input in the box produces an output inside the guarantee. Why verify the C? Because the harness and the deployment backend use the same arithmetic kernel: 128-bit multiply-accumulate, the same rounding, clamp and ReLU, in the same order. So what ESBMC checks is the arithmetic that is actually exported. One assumption remains: every 128-bit intermediate must be representable, which a static bound checks for the exported widths.

**Main result.** ESBMC checks the same integer kernel that the backend exports.

**If asked.** Weights and biases are quantized at scale S^[l] = 2^F[l], activations at S^[l-1]; the product has scale S^[l]S^[l-1], and dividing by 2^F[l-1] restores S^[l] before the bias. The equivalence argument requires every __int128 intermediate to be representable (Sec. 4.4).

_Narration: 138 words._

## Slide 10: 4. Preimage-guided synthesis and composition (60 s)

**Goal.** Show what forward and backward analyses provide and why composition is needed.

The forward and backward analyses play different roles. Forward, DeepPoly tells us which activations are reachable. Backward, the MILP preimage tells us which activations are good enough: any state inside it keeps the floating-point suffix safe. We cannot use the preimage directly as a contract, because quantization moves the computation. So we derive a per-neuron error budget delta and shrink the preimage by delta on both sides; if a coordinate becomes empty, the candidate is rejected before ESBMC runs. The bottom of the slide is composition. ESBMC checks each layer from its assumption to its guarantee, and the guarantee must be contained in the next assumption. A verified layer contract on its own says nothing about the class; we need the whole chain, including the output-margin proof.

**Main result.** Layer contracts become a robustness result only through the inclusions and the output proof.

**If asked.** By construction T ⊕ [-δ, δ] ⊆ P whenever T is nonempty (Sec. 4.3). The budget covers weight quantization, rescaling and bias rounding, and error inherited from earlier layers; ReLU does not increase it because it is 1-Lipschitz.

_Narration: 127 words._

## Slide 11: 4. Block-wise verification (60 s)

**Goal.** Explain block-wise verification and why it keeps the full obligation.

Dense layers can make a single query large, so we split the output neurons of a layer into disjoint blocks of at most beta neurons. With ten neurons, beta equal to five gives two queries, two gives five, and one gives ten. Every block uses the complete layer assumption and the same fixed-point format. Because the blocks partition the outputs and share the same quantified input domain, verifying all blocks is equivalent to verifying the whole layer obligation. No neuron is dropped, and no block gets its own format. The trade-off: smaller blocks give smaller formulas but more solver calls. Each block query in the first MNIST layer still sees all 784 inputs, so the block size bounds the number of output neurons per query, not its fan-in.

**Main result.** Blocks split the query, not the obligation.

**If asked.** Universal quantification distributes over conjunction, so the equivalence in Eq. (13) needs only that the blocks cover every output index and share the input domain. β = 0 means one query for the whole hidden layer; for a 10-neuron layer β = 10 has the same cardinality.

_Narration: 128 words._

## Slide 12: 5. Experimental setup (45 s)

**Goal.** Give the benchmark, tools and limits; keep MNIST 100 outside the denominator.

We evaluated five fully connected ReLU networks on Iris, Seeds and MNIST, with 26 local regions around 16 model and sample centres. ESBMC 7.11 runs with Z3 in bit-vector mode, full loop unwinding and unwinding assertions; CBC computes the MILP preimages and relational cuts. Each ESBMC query had 300 seconds and 20 gibibytes, on an Intel Core Ultra 7 155H machine. The main results use block size two. A 100-neuron MNIST network was run once as an exploratory case, and I keep it outside the 26 regions. Longer limits, up to 1800 seconds, were used only to study timeouts.

**Main result.** 26 regions, 16 centres, 5 networks; MNIST 100 is a separate exploratory run.

**If asked.** Longer limits of 900–1800 s were used only to study timeout escalation. MNIST radii are in raw pixel units. Shared models, samples and radii reduce confounding in the tool comparison.

_Narration: 99 words._

## Slide 13: 6. Verification outcomes (RQ1) (60 s)

**Goal.** State the 26/26 result and exactly what it covers.

For all 26 regions, ESBMC discharged every hidden-layer block, every inclusion between layers and every output-margin obligation: ten Iris, three Seeds and thirteen MNIST regions. What these proofs cover is the encoded integer input box. The generated C takes integer inputs; the real input region is encoded into that box before the C runs. Showing that the box contains the encoding of every real-valued input in the region is a separate step that we have not yet validated. So I read 26 out of 26 as verified contracts over the encoded domain, not as robustness for every real input. I will come back to exactly what is and is not established in a moment.

**Main result.** 26/26 regions: all contract, inclusion and output-margin obligations hold over the encoded integer input box.

**If asked.** The denominator is the 26 regions, not the 156 block-size and ablation executions derived from them. If asked about the paper's 1/10: backup slide 'The earlier 1/10 deployed-transfer result'. It is the earlier MNIST sample-3 campaign: MNIST 10 and 10x10, five radii each; 1 certified, 9 inconclusive, none refuted. The same ten model/sample/radius regions are among the 26 in the current campaign, so the two numbers are different pipeline revisions, not a paired result.

_Narration: 114 words._

## Slide 14: 6. Impact of block size (RQ2) (65 s)

**Goal.** Present the block-size evidence and its limits.

These plots are our scalability evidence. For MNIST sample 3 at raw epsilon 0.25, reducing the block size from five to one lowered the maximum hidden-query time from 68.5 to 2.6 seconds, and the sampled memory of the solver process tree from 610 to 190 mebibytes. The same trend appears for the 25- and 100-neuron networks. Two cautions: these are the largest individual queries, not total runtime, and each point is a single run. For MNIST 10 the whole pipeline went from about 209 to 101 seconds, while the number of ESBMC calls grew from 14 to 22. The monolithic controls ran under longer limits, so we do not report a controlled speed-up against them. What the data support is narrower and still useful: on these fully connected networks, smaller blocks keep every individual solver query small.

**Main result.** β 5 → 1 on MNIST 10: largest hidden query 68.5 s → 2.6 s and 610 → 190 MiB; whole pipeline 209.2 s → 100.8 s.

**If asked.** Monolithic control (β = 0): 454.1 s max query under a 1200 s limit; β = 10: 378.3 s under 900 s (Table 4). MNIST 100: 109.6 s → 3.9 s and 611 → 191 MiB. RSS is a sampled process-tree maximum per ESBMC query, in MiB = 2^20 bytes.

_Narration: 137 words._

## Slide 15: 6. Accuracy and quantization (RQ3) (50 s)

**Goal.** Report accuracy and keep nominal savings separate from real memory.

On accuracy, the generated C reached between 89.00 and 91.31 percent on the full test sets of the five networks. The selected widths would correspond to 59.6 to 78.4 percent fewer bits than float32 if the parameters were packed at those widths. That is a nominal estimate: the current C backend stores parameters in int64 arrays and computes with 128-bit intermediates, so it does not realize these savings. And the memory on the previous slide is the verifier's memory, not the model's. Packing parameters at the selected widths would be a different C artifact, and it would need its own checks.

**Main result.** Accuracy 89.00–91.31 %; 59.6–78.4 % is a nominal packed estimate, not a measured saving.

**If asked.** Accuracy is mean ± sample SD across the region-specific QNN configurations, not across training runs. Per-network reductions are the means in data/cohort_summary.csv; the paper reports only the range. The generated C matched the Python fixed-point reference on all full test splits.

_Narration: 101 words._

## Slide 16: 6. Comparison with Quadapter and CEG4N (55 s)

**Goal.** Position against Quadapter and CEG4N fairly; mention the cut ablation.

For four MNIST cases we ran all three tools. PreQ-BMC verified its encoded C contracts, Quadapter verified preimage containment in about seven seconds, and CEG4N timed out on top-1 equivalence. These tools prove different things: PreQ-BMC targets the integer C semantics, Quadapter its quantization model, and CEG4N equivalence between the float and quantized networks. Budgets differ, and the Keras and ONNX models were not checked tensor by tensor. So this table supports positioning, not a ranking. We also ran a relational-cut ablation: with cuts disabled, the same 26 contracts and the same formats were obtained, and cut validation took 82.3 percent of ESBMC time. In this evaluation, cuts did not increase the number of certified regions.

**Main result.** Different properties, different budgets: positioning, not ranking.

**If asked.** Compatibility adapters change only each tool's interface and output format. Median cuts-on/off runtime ratios: 4.87 (MNIST 10), 5.79 (MNIST 25), 7.73 (MNIST 10x10). Twenty pairs share a source revision and six do not, so timing differences are not attributed only to cuts.

_Narration: 116 words._

## Slide 17: 6. Verification scope and trusted assumptions (70 s)

**Goal.** State precisely what the 26 proofs establish, what they do not, and what is trusted.

Let me put the proof boundary on one slide. What is established, for all 26 regions: every hidden-layer block maps its encoded input box into its contract; every guarantee lies inside the next layer's assumption; and the target logit beats every competitor over the encoded input box. Each of these is an ESBMC result on generated C that uses the same integer kernel as the exported backend. What is not yet established: first, that the encoded box contains the encoding of every real-valued input in the region; the input quantizer runs before the C, and that coverage needs its own validation. Second, anything about larger or convolutional networks. Third, the compiled binary: we verify C semantics, not the compiler or the hardware. And so there is no end-to-end guarantee for a deployed system yet. Finally, what we trust: ESBMC and Z3, the harness generator, and the 128-bit range bound.

**Main result.** Established: encoded-domain contracts, composition and output margins on generated C. Not yet: real-input coverage.

**If asked.** The exported C entry point is qnn_forward_fixed(const int64_t* input, int64_t* output): it takes integer-encoded inputs. DeepPoly, MILP and CBC are untrusted proposers; a bad proposal can make a check fail, not make a false VERIFIED. Backup: 'Limitations and trusted assumptions'.

_Narration: 149 words._

## Slide 18: 7. Conclusions and future work (55 s)

**Goal.** Close with three takeaways, the main limitations and the next steps.

Three takeaways. First, bit-precise checking of generated fixed-point C contracts with ESBMC was feasible for the networks we evaluated: all 26 regions, over the encoded input box. Second, layer contracts become a region-level result only through the composition and output-margin proofs; that structure is what lets us check one layer, and one block, at a time. Third, smaller neuron blocks reduced the largest hidden query from 68.5 to 2.6 seconds on MNIST 10. The limitations are the ones on the previous slide: the encoded input box, small fully connected networks with single timing runs, and memory savings that the current C does not realize. Next, we want to validate the input encoding, make relational cuts cheaper and more useful, move to larger networks and CNNs, and repeat the timing measurements on the exported code.

**Main result.** Encoded-domain contracts verified on small FC ReLU networks; smaller blocks cut the largest queries.

_Narration: 134 words._

## Slide 19:  (10 s)

**Goal.** Open the floor.

Thank you. I am happy to take questions.

_Narration: 8 words._

## Slide 20: Backup: The earlier 1/10 deployed-transfer result (backup)

**Goal.** Provenance of the paper's 1/10 deployed-transfer result.

The 1/10 in Sec. 5.3 of the paper comes from the earlier MNIST campaign on sample 3, run with an earlier pipeline revision. It is reported separately and is not a subset of the 26-region cohort.

**If asked.** Documented in the earlier manuscript version and in the results-revision notes (reviewer map: 'previous MNIST 1/10'). The raw run reports of that campaign were not found on the external disk on 2026-11-22. The current campaign covers the same ten model/sample/radius regions and records encoded-domain contract evidence for all of them; the two are not a paired comparison.

## Slide 21: Backup: Related work in detail (backup)

**Goal.** Full related-work table (Table 1 of the paper).

Use only if asked about related work; this is Table 1 of the paper.

## Slide 22: Backup: Algorithm 1 and the preimage step (backup)

**Goal.** Algorithm 1 and the role of the preimage step.

Algorithm 1 is the workflow of slide 7. Lines 1–2 are inherited from Quadapter; lines 4–15 are the bit-precise part. MILP output is never a certificate on its own.

**If asked.** DeepPoly and MILP encodings are those of Zhang et al. [27]; the paper does not restate them. If DeepPoly cannot establish the source property, the region is NOT_ELIGIBLE.

## Slide 23: Backup: Derived implementation-error budget (backup)

**Goal.** Error-budget equations (Eqs. 9–11).

The budget bounds how far the fixed-point computation can move from the float computation at each neuron, so that a guarantee proved around the deflated target stays inside the preimage.

**If asked.** Term 1: weight quantization. Term 2 (+1): rescaling and bias quantization in output units. Term 3: error inherited from the previous layer. ReLU is 1-Lipschitz, so it does not increase the bound.

## Slide 24: Backup: A generated block harness (excerpt) (backup)

**Goal.** Show what a generated hidden-layer harness checks.

This is a simplified excerpt of a generated block harness for MNIST 10, layer 0, two neurons, format Q = 13, F = 8. It computes sign-aware interval endpoints with the deployed kernel and asserts the contract.

**If asked.** For an affine map over a box the sign-aware endpoints are attained; RHAZ division by a positive denominator, bias addition and clamp are monotone, so checking the endpoints covers the whole box (Sec. 4.4). Output-competitor harnesses quantify nondeterministic inputs. Full harnesses are in the artifact.

## Slide 25: Backup: Why block-wise verification is sound (backup)

**Goal.** Formal justification of block-wise decomposition.

The equivalence only uses that the blocks partition the outputs and share the input domain.

**If asked.** What would break it: a block with its own, smaller input domain, a missing output index, or a different format per block. None of these is allowed.

## Slide 26: Backup: Relational refinement and validated cuts (backup)

**Goal.** Relational refinement and validated cuts (Eqs. 14–15).

Boxes forget correlations between neurons. A cut is a linear inequality over the previous layer's activations, validated over the quantized input domain before it is used.

**If asked.** A cut enters an assumption only after its prefix harness returns VERIFIED (Sec. 4.6).

## Slide 27: Backup: Output-layer verification obligations (backup)

**Goal.** Output-layer obligations (Eqs. 16–17).

The last hidden contract does not establish the class. A cheap interval check may settle a competitor; otherwise ESBMC proves the margin directly.

**If asked.** Failure of Eq. (16) is not a violation: the two extrema may come from different hidden vectors. Only Eq. (17) decides.

## Slide 28: Backup: Benchmarks, formats and runtimes (Table 2) (backup)

**Goal.** Full Table 2 of the paper.

Table 2 of the paper, with MNIST 100 separated as the exploratory run.

**If asked.** Runtime brackets are [Q1, Q3]. MNIST 100: one run in the timeout-escalation campaign; its 9 relational-cut validation queries timed out, which the paper does not report.

## Slide 29: Backup: Block-size controls (Table 4) (backup)

**Goal.** Full block-size comparison including monolithic controls (Table 4).

Smaller blocks lowered the maximum hidden-query time and memory. The two controls ran under longer limits, so their runtime ratio is not a controlled speed-up.

**If asked.** β = 0 is one query for the whole hidden layer (monolithic per layer, not whole-network). For this 10-neuron layer β = 10 has the same cardinality.

## Slide 30: Backup: Relational-cut ablation (backup)

**Goal.** Relational-cut ablation in numbers.

The cuts did not change the outcome and dominated solver time.

**If asked.** Query counts come from the artifact query ledger (data/query_stages.csv), not from the paper text. A cut whose validation timed out is not used as an assumption.

## Slide 31: Backup: Quadapter and CEG4N: what each result means (backup)

**Goal.** Details of the Quadapter and CEG4N comparison.

Each tool's Verified means something different; the table names the property.

**If asked.** Adapters change only the interface and output format. The export did not establish tensor-by-tensor identity between the Keras and ONNX models.

## Slide 32: Backup: Limitations and trusted assumptions (backup)

**Goal.** Limitations and what remains trusted.

These are the assumptions behind a VERIFIED result and the scope of the evaluation.

**If asked.** The equivalence between harness and backend relies on shared kernel helpers and on every __int128 intermediate being representable. The proof is about C semantics, not the compiled binary.

## Slide 33: References (backup)

**Goal.** References cited on the slides.

Reference list.

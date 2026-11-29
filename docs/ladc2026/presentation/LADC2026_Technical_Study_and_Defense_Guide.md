# PreQ-BMC at LADC 2026 · Technical study and defense guide

**The sentence to defend.** For 26 configured cases on small dense ReLU classifiers, the saved evidence supports strict target dominance on the assumed **integer input boxes**, through generated C obligations and a compositional argument. Extending that statement to every real input in the requested neighborhoods requires a separate encoder-coverage result. An existing diagnostic shows exactly how that implication can fail.

## Executive scientific assessment

| Kind of finding | Assessment |
|---|---|
| Established | The method selects one signed format per layer and checks obligations for the resulting fixed-point operations. Fixed-point rounding can change a decision even when aggregate accuracy looks good. The contribution is linking property-directed precision synthesis to an explicit integer C semantics, with checkable local obligations and output-neuron decomposition. DeepPoly, backward preimage search, MILP, ESBMC, and the underlying logical distribution over blocks are established techniques. |
| Conditional | If the harness faithfully instantiates the deployed transition, intermediates fit, all required checks close, and Python correctly composes same-scale bounds, the target strictly beats every competitor for all inputs in the assumed box. This is a proof about a specific quantized candidate, target and domain. The source abstraction and preimage generator affect which candidates are found. |
| Empirical | The fixed suite contains 26 regions around 16 model/sample centers. Smaller blocks reduced the largest hidden query on the reported MNIST controls. Test-split integer Python/C logits agreed. Logical widths imply packing opportunities. None of these measurements establishes a population success rate, binary equivalence, energy savings or actual packed footprint. |
| Soundness | The real-to-integer transfer gap is concrete. A separate concern is the lack of a general implication from membership in an outward-rounded integer target to membership in a real safe preimage. Neither implication is necessary to finish the tightened, explicitly checked integer output argument. Accumulator safety and renderer correspondence remain substantive dependencies. |
| Presentation | V15 is more precise than the manuscript on domains, statuses, solvers and cost metrics. Its slide 13 language about admissible preimages, slide 17 setup and slide 30 excerpt need oral qualification. Slide 18's success numerator is defensible only together with its stated denominator and status. |
| Open evidence | A per-case coverage certificate, a proof connecting the actual export to every generated harness, and an independently checkable proof bundle for each final candidate would strengthen the result. Two primary records name a commit whose clean source lacks a safety-status field required by the evidence builder. Recovering the executed worktree matters for an exact reproduction. Some original campaign paths are offline here. The normalized records preserve outcomes and provenance but do not replace all original C and solver output. |

## Contents

- [Evidence and version boundaries](#evidence)
- [How the method works](#method) · [network](#m1) · [arithmetic](#m2) · [DeepPoly](#m3) · [CBC and preimages](#m4) · [error budget](#m5) · [format search](#m6) · [C export](#m7) · [BMC](#m8)
- [Hidden endpoint proof and real harness](#m9) · [composition](#m10) · [blocks](#m11) · [symbolic output](#m12) · [cuts](#m13) · [network theorem and coverage](#m14)
- [Worked two-input network](#worked) · [severity-ranked scientific audit](#audit)
- [Research questions, measurements and interpretation](#results) · [related work and novelty](#prior)
- [Slide-by-slide speaking guide](#talk) · [backup slides](#backups)
- [Ranked technical questions](#questions) · [technical traps](#traps) · [three defense simulations](#defenses)
- [Scientific verdict](#verdict) · [rapid-study guide](#rapid)

<a id="evidence"></a>
## Evidence and version boundaries

Use the manuscript for what was claimed, the query and run ledgers for what executed, and the code at the recorded revision for what the checks mean. A mathematical deduction below is an argument about those semantics. An illustrative example is never a new benchmark result.

| Evidence key | What it identifies and how to find it |
|---|---|
| M | [Accepted manuscript](../../papersANDdissertation/LADC_2026_Jo%C3%BDo_Victor%20%281%29.pdf), §§2–3 background and prior work, Fig. 1 and Algorithm 1, §§4.1–4.9 Eqs. 4–17, §§5–6 Tables 2–4 and Fig. 2. Page numbers below are printed manuscript pages. |
| S | [V15 presentation](LADC2026_PreQ-BMC_UFAM_v15.pdf) and [editable file with notes](LADC2026_PreQ-BMC_UFAM_v15.pptx). Slide numbers use presentation order, including the moved initial-evaluation backup. |
| R | [Frozen records directory](../../LADC_2026/results_revision/generated). Read per_run.csv at campaign=matrix, arm=A, beta=2 for the main suite. Join per_query.csv by run **and campaign**, and use the individual command. figure_block_cost.csv selects individual controls, paired_cuts.csv matches regions, corresponding_baseline_cases.csv matches external reports. source_snapshot.json records source-file provenance. The wider matrix and selected cohort have different denominators. |
| H | Historical source. The main rows name e7b1aa868f5c7bf75273a55172877a31e1266f9a, 0e63f4e6e11efda40bdf12170c9184cc04f905dc and 59042988f686691cf42e5e213f09fe6291382bb2. Also inspected escalation-era a848dc16 and checked the range-guard/reporting code at supplemental revisions c9a97453 and ebee0c15. Use e.g. `git show a848dc16:src/synthesis/preqbmc.py`. Line numbers below for that file refer to a848dc16 unless specified. Current workspace HEAD 4f35936a is a locator, not the published revision. Especially important difference: the earlier e7b1aa86 invariant implementation lacks the later explicit signed-128 intermediate range guards. |
| C | [Real archived Iris block harness](../../../prominent_results/all_datasets_source_aware_runs/iris_source_aware_sample18_eps0p001/layers/blocks/layer_0_block_0_n0_10_Q10_F8.c) and the [archived MNIST export](../../../prominent_results/all_datasets_source_aware_runs/mnist_source_aware_sample8157_eps0p25/c_export/qnn_model.c). This is an inspectable example of the renderer family, from a different sample and campaign. S30 shows a simplified main-case excerpt. |
| A | [Methodology audit and recorded diagnostic](../../ladc2026_review/methodology_audit_response.md), [diagnostic source](../../ladc2026_review/check_input_domain_boundary.py), [mathematical audit](MATHEMATICAL_AUDIT_LADC2026.md), [soundness audit](SOUNDNESS_AUDIT.md), [paper/slide discrepancies](PAPER_SLIDE_INCONSISTENCIES.md). Treat earlier reports of solver execution as existing evidence, not independently repeated observations. |
| P | Zhang et al., *Certified Quantization Strategy Synthesis for Neural Networks*, original PDF available locally. Historical upstream-style implementation at a8b08327:tool/utils/quadapter_encoding_robustness.py. Compare underPreImageMILP and forward_quantization with H. [Authors’ artifact](https://github.com/zhangyedi/Quadapter). The local path /home/joao/code/Quadapter resolves to this project's checkout. [DeepPoly, QNNVerifier, CEG4N and QNNRepair primary papers](../../study_library/02_LADC_Preimagens_e_Sintese). Local QNN_Verifier contains NNet2C, fixed-point generators and ESBMC examples. |

Experiments were not rerun for this guide. The output symlink points to an unavailable external mount. Reproduction metadata do not comprehensively pin CBC, SMT library and C compiler versions, the training-split provenance or identical thread counts across tools. A hash or absolute path in a manifest is an identifier, not access to its bytes. The MNIST coordinate calculation below uses existing test tensors and frozen formats only. The summary predicate in [build_results.py](../../LADC_2026/results_revision/build_results.py) lines 59–80 requires synthesis success, verified contract and output statuses, enforced successful chaining, a passed nonvacuity check, verified tightening with shared Q/I/F and arithmetic safety, and declared use of the shared clamped kernel. It reads report fields rather than replaying proofs. The independent-coverage audit field is set to false by the builder; it records the lack of that audit rather than an observed coverage failure for each region.

**Two rows have a concrete reproducibility discrepancy.** The MNIST 10, sample 3, β=2 rows for ε=.25 and .5 identify e7b1aa86 and pass that predicate. The tracked source at e7b1aa86 does not emit `arithmetic_safety_status`, and does not contain the historical matrix configuration file. At 0e63f4e6 the status emission, explicit intermediate checks and matrix configuration are present. A clean checkout of the earlier hash alone therefore cannot account for all report fields consumed for those rows. A locally modified working tree or subsequent report processing could explain the discrepancy; the normalized snapshot does not distinguish those explanations. The two rows remain in the published 26. **Do not infer that the actual two runs omitted the guard** or that their integer classifications are false. Recover the original worktree diff, hashes of executed sources and unmodified reports to close this provenance gap.

<a id="method"></a>
## How the method works

<a id="m1"></a>
### 1. From a trained classifier to a verification problem

**Intuition.** A digit classifier assigns ten scores. Moving a pixel slightly or rounding a weight can change which score is largest. Correctly classifying the center answers one question. Keeping the same winner throughout its neighborhood answers another.

**Mechanism.** A dense layer takes activations from the previous layer, forms one weighted sum and bias per neuron, then applies a nonlinearity. With input a⁰=x, zˡ=Wˡaˡ⁻¹+bˡ and aˡ=max(0,zˡ) componentwise in hidden layers. The last affine layer produces logits y. Softmax is unnecessary for comparing their order. A trained floating-point file supplies the coefficients. The source analysis treats the affine/ReLU computation mathematically using those coefficients. The quantized network uses integer transitions with rounding and clipping at prescribed points.

**Formal handoff.** Define B={x: maxₖ|xₖ−x₀ₖ|≤ε} intersected with valid feature limits. Choose the target t, usually the model prediction at the center. Strict robustness is ∀x∈B, ∀j≠t, yₜ(x)>yⱼ(x). Strictness excludes ties even if a particular argmax picks t. Label correctness additionally needs t to equal the ground truth. Numerical equivalence demands equality or bounded distance of scores. Top-1 equivalence compares two models pointwise and can hold even if both change class within B. Test accuracy averages agreement with labels over finitely many samples. A small gap between the two largest source scores can disappear after rounding. This distinction determines the gate on the source and the separate obligations on the candidate. Without a specified target and domain there is no property to certify. M §§2, 4.1, S7–9.

<a id="m2"></a>
### 2. Fixed-point arithmetic, with units attached

**Intuition.** Store grid positions as signed integers. A word's width determines the extreme codes. Moving the binary point changes the distance between them. Holding code 3 can mean 0.75 at scale 4 or 0.375 at scale 8.

**Mechanism.** Public notation excludes the sign from I. Q=1+I+F, S=2ᶠ, code n denotes n/S. Two's complement has 2^Q codes from −2^(Q−1) through 2^(Q−1)−1, hence range [−2ᴵ,2ᴵ−2⁻ᶠ] and spacing 2⁻ᶠ. Clip a rounded code to these limits. At Q=4,F=2, 0.30 becomes code 1, ±0.125 become ±1, 2.40 becomes 7 and −2.40 becomes −8. Saturation is the specified mapping to an endpoint. Overflow is an out-of-range intermediate in the host arithmetic and can invalidate the reasoning before a clamp runs.

**Formal handoff.** Write r(n,d)=sgn(n) floor((|n|+floor(d/2))/d) for positive integer d and integer n. The Eq. 5 dot product, in order, is
`z = sat_Q(r(Σ Wint[k]·A[k], S_in) + bint)`, then `a=max(0,z)` for a hidden neuron. Wint and bint carry S_out. Products carry S_out·S_in, so dividing by S_in puts the sum in bias units. Example with S_in=4, S_out=8: activation 0.74→3 and −0.50→−2, weights 0.62→5 and 0.25→2, bias −0.12→−1. MAC=15−4=11, r(11,4)=3, bias gives 2, interpreted value 0.25. For a 4-bit signed output, raw 10 clamps to 7; raw −9 clamps to −8 and ReLU yields 0. Rounding each product can change the sum (two quarter-units sum to a half). Biasing before an inappropriately scaled division changes units; even shifting a half tie across zero can change RHAZ. C stores coefficients in 64-bit containers, widens operands before multiplication and accumulates in signed __int128. The logical width determines clipping. Without the exact operation order, a verification of an abstract fixed-point model can address a different program. H src/verification/arith_kernel.py:4, src/backends/c_qnn_generator.py; S5–6.

<a id="m3"></a>
### 3. DeepPoly forward analysis and source eligibility

**Intuition.** Enclose every activation reachable from the input region. If the lowest possible target score is already above the highest rival score, a counterexample cannot fit inside that enclosure. Overlap leaves the answer open.

**Mechanism.** An abstract domain represents families of concrete states. A sound transfer includes every concrete successor. It may include unreachable combinations, making it incomplete for proving properties. Intervals lose relationships, e.g. x−x becomes [−1,1] when two occurrences of x∈[0,1] are treated independently. DeepPoly stores lower and upper affine expressions as well as numerical bounds, substitutes previous expressions backwards to bound each new forward node, and uses coefficient signs to choose upper or lower expressions. It retains part of that dependence.

**Formal handoff.** For x∈[−1,1], z=2x+1∈[−1,3]. For its unstable ReLU, 0 and z are valid lower lines; the upper chord is ¾(z+1). At z=0 this permits h=0.75 where concrete ReLU gives 0. Stable negative and positive neurons use 0 and identity exactly. The backward stage receives numerical l,u, the center pre-activations, and input-dependent affine lower/upper expressions. H src/symbolic_pp/DeepPoly_preqbmc.py and preqbmc.py:935,1295. The implemented source screen accepts target-lower ≥ max-rival-upper. Equality alone would allow a tie; the recorded minimum lower margins were positive: Iris 1.4033, MNIST 3.1746 and Seeds 4.7128, in each model’s own logit units (A §4). Ordinary NumPy bound arithmetic is also distinct from a directed-rounding proof about the exact IEEE execution. When the source screen stops a case, failure to separate bounding intervals is not a concrete violating input. If the screen fails, the implemented synthesis path stops as source-inconclusive/ineligible. One could pose a direct integer problem without this screen, but it would answer a different experimental question and lack this source-directed guidance. M §4.2, S12.

<a id="m4"></a>
### 4. Backward preimages and the actual CBC optimization

**Intuition.** Ask which intermediate states can still lead to an acceptable decision. For f(h)=2h+1 and desired output ≥3, the preimage is h≥1. For ReLU the preimage of 0 includes every nonpositive input. A preimage is a set, even when a function has no inverse.

**Mechanism.** The exact preimage is {h:f_suffix(h)∈O}, with O the intersection of all strict target-margin halfspaces. A sufficient subset permits a sound implication in the real model. A forward reachable enclosure answers which states might occur; a backward admissible set answers which states may safely be allowed. For a two-score suffix (h₁+h₂,1) the safe set is h₁+h₂>1. A small box entirely inside this halfspace suffices; separate projected ranges can lose the coupling. If a region is defined on pre-activations, include this layer's ReLU in the suffix.

**Formal handoff.** In H preqbmc.py:1207–1480, underPreImageMILP does more than invert an affine layer. It walks backwards, builds symbolic lower/upper affine expressions of the *same* original input, and allows their biases to expand by αᵢs, βᵢs. Here s∈[0,100], αᵢ=max(centerᵢ−lᵢ,0.001), βᵢ=max(uᵢ−centerᵢ,0.001). It links a variable between these bounds through max(0,z) and the next affine map. Continuous LP constraints handle affine pieces; the solver backend uses bounded disjunctions/binary variables where activation phase or a violated side must be chosen. At the output, search for max rival ≥ target + tolerance. Internally require at least one relaxed downstream bound violated, with indicator constraints, a fixed 1000 coefficient and tolerance offsets. Minimize s admitting such a violation. A positive optimum provides a boundary used to build proposals. After proven infeasibility over the capped family the implementation can remove the violation and maximize expansion. Zero, failed numerical solves and configured fallbacks need separate status handling. Check solver_backend.py for CBC translation; the gp-style method names alone do not identify Gurobi. Quadapter's historical source at a8b08327 lines 252, 285, 324, 449 and 708 shows the forward bounds, backward relaxation and forward search lineage.

The infimum of a violating family need not be safe as a **closed** box. A tolerated rival beating the target differs from a strict tie violation, and keeping only scalar endpoints can drop dependence on the shared input. CBC's floating solution is not a proof certificate of a universal safe Cartesian suffix. Removing this stage loses the proposed targets and search guidance. This concern would matter directly to a proof by real safe-preimage membership alone; the LADC tightened path finishes with separate integer margins. M §§4.2, 4.9, S12–13, 28.

<a id="m5"></a>
### 5. The implementation-error budget and the assertion it becomes

**Intuition.** Rounding a small weight matters more when it multiplies a large input. Errors inherited from an earlier layer matter more along strong connections. Reject a format when these allowances consume its target.

**Mechanism.** For input integer range [Lₖ,Uₖ], Mₖ=max(|Lₖ|,|Uₖ|). Let δprevₖ be a deviation in *input* integer units. Without coefficient clipping, nearest rounding gives weight error ≤1/(2S_out); multiplying by Mₖ/S_in and expressing the result in output ULPs gives Mₖ/(2S_in). Rescaling contributes at most half an output ULP and bias quantization another half. The previous activation deviation contributes |wᵢₖ|δprevₖ/S_in in real units. Multiplication by S_out converts that term to output ULPs. ReLU is 1-Lipschitz. A clamp is 1-Lipschitz when applied to both sides; comparing an unclamped source to a saturating implementation requires accounting for clipping separately.

**Formal handoff.** Eq. 9 as implemented is δᵢ=ceil(ΣMₖ/(2S_in))+1+ceil((S_out/S_in)Σ|wᵢₖ|δprevₖ). Using signed weights without absolute values permits cancellation and is wrong as an absolute bound. The implementation uses exact rational conversions of stored coefficients and integer ceilings for these terms (H:2490ff; Eq. 10 needs endpoint magnitudes). For S_in=4, S_out=8, M=(3,2), w=(0.5,−0.25), δprev=(1,0), the terms are 1,1,1, giving 3 output codes. For P=[0.1,1.2] at S_out=8, the outward integer hull is [0,10]; inward deflation gives T=[3,7]. The C lower/upper assertions compare against T_low−3 and T_high+3, exactly [0,10]. Code 10 denotes 1.25, outside P. When any coordinate inverts, reject before generating/accepting a contract. For nonempty T, expanding it exactly cancels deflation, under representable integer arithmetic. δ can change feasibility and hence search; it does not independently strengthen the final membership comparison for that given nonempty target. For a theorem requiring decoded membership in P one needs, e.g., the inward lattice endpoints ceil(Sp−), floor(Sp+) and appropriate nonemptiness. H:2322,2397,2490; M §§4.3–4.4 Eqs. 9–12; S29 is the clearest version. Without δ the implemented selection criterion changes; the final directly checked output obligation still has a clear meaning.

<a id="m6"></a>
### 6. Searching for a feasible format

**Intuition.** Try a cheap representation, check whether it works, and revisit earlier choices if no later layer works with them.

**Mechanism.** The layer starts from the rounded extrema of its weights and biases: internally a zero magnitude gets one sign-inclusive bit, magnitude one gets two, and larger magnitudes start at ceil(log₂ magnitude)+1. The range-preparation pass can raise that floor to cover the candidate contract. A filter+jump witness with an out-of-range preclamp value can raise the layer-wide integer width before fractional search continues (H:225–233, 582–608, 1750–1775). The internal int_bit includes the sign; exported I does not. The LADC matrix configuration searches fractional widths from 3 through 40 inclusive. H:1643ff initializes F at bit_lb for each layer, builds Q=int_bit+F, quantizes the weights and biases, applies available domain, target, representability and witness filters, and verifies the relevant obligations. A hidden candidate uses precisely the same W, b, Q and F in all its blocks. Success advances depth-first; failure or unresolved checks can trigger the next candidate or configured witness-based jumps. Exhaustion/backtracking can leave the original region inconclusive.

**Formal handoff.** Acceptance means there exists a complete candidate sequence for which the implemented sufficient checks closed. The ordering is not a minimization of ΣₗparametersₗQₗ. A timeout at F=3 followed by a proof at F=4 is compatible with the smaller candidate being truly safe. Even a genuine failure of one local abstract contract need not refute the whole network. Final Q/I/F vectors are per run, sometimes differing by radius at the same center. Removing verification leaves speculative synthesis; removing synthesis still allows a fixed format to be checked. M Algorithm 1; H forward_quantization_with_esbmc; experiments/ladc2026_experiment_matrix.json; R fields Q,I,F.

<a id="m7"></a>
### 7. Generated C, preprocessing and the deployment boundary

**Intuition.** Two implementations can have identical weights and different answers because they round at different points. Specify precisely what an input to the C function is.

**Mechanism.** The exporter lays out quantized rows and biases in integer arrays, loops over hidden layers, computes widened MACs, rescales, adds bias, clamps, applies hidden ReLU and emits the final signed logits. qnn_forward_fixed consumes an encoded integer vector. The surrounding evaluation normalizes raw features, rounds to the input grid and saturates; for MNIST the nominal normalization divisor is 255. This preprocessing happens outside that integer entry point. An output-margin harness can specialize two rows and introduce nondeterministic activations; a hidden harness instead emits constant bounds and a row range.

**Formal handoff.** H src/backends/c_qnn_generator.py, src/backends/fixed_point.py, src/synthesis/pipeline.py:128,1190, src/verification/{arith_kernel,c_templates}.py. The arithmetic kernel emits mac_i128, div_round_half_away_from_zero_i128 and clamp_to_signed_range_i128 into both families. Different emitters still choose layer order, biases, indexing, scales, activation kind, rows and assumptions. Shared primitive text and test-split logit equality reduce the risk of drift; neither proves equivalence for every tensor/input/compiler. In the archived deployment C, qnn_forward_fixed starts at line 70. Lines 82–94 perform the first MAC, rescale, clamp and hidden ReLU; lines 101–110 compute and clamp final logits without hidden ReLU. ESBMC checks assertions in the generated verification program; it does not establish correctness of Python, a target compiler, the binary or a physical processor. A packed backend or a different library needs an explicit correspondence. Removing this semantics boundary would make an implementation-level claim ambiguous. S6,9,16,23.

<a id="m8"></a>
### 8. What an SMT-based bounded model checker answers

**Intuition.** Ask for one execution violating an assertion. Finding none is meaningful only after specifying which executions the question includes.

**Mechanism.** SAT asks whether a Boolean formula has a satisfying assignment. SMT adds interpreted operations, here including fixed-width bit-vectors and their arithmetic/comparisons. Signed comparison and sign extension differ from unsigned comparison and zero extension. ESBMC symbolically executes bounded C control flow, tracks assignments in SSA-like versions, guards branches and emits verification conditions. A nondeterministic variable ranges over possible values. Assume restricts feasible paths. Assert poses an obligation. Stage-specific instrumented C includes indexing, types and property checks. No native SMT fixed-point sort is required.

**Formal handoff.** A∧Cₖ∧¬G is the **conceptual** violation query. SAT yields a model for a violating path in that harness; UNSAT rules out such paths under A and the modeled semantics. A finite loop of known trip count can be fully expanded. Unwinding assertions check that execution cannot continue past the expansion; otherwise UNSAT can concern only a prefix. Vacuity is possible when A is empty. Timeout, memory exhaustion and unknown give no logical conclusion. Inspect R per_query.csv for --bv, --unwind, solver and flags; M §5.1 describes enabled unwinding checks. A recorded command and a successful stage are not an independent per-loop proof transcript. Recorded primary calls select Z3 on MNIST and Bitwuzla on the tabular data. Difficulties include bit-vector multipliers, branching ReLUs, repeated candidates and shared-input constraints. SAT is NP-complete; that fact alone assigns no complexity class to a whole tool pipeline with a format search, a MILP backend and finite timeouts. Bounded fixed-instance verification, symbolic network decision problems with succinct widths, and unbounded program reachability require different complexity statements. No asymptotic speedup theorem is claimed here. M §2, §4.4; S10.

<a id="m9"></a>
### 9. The hidden-layer proof and a real generated C file

**Intuition.** To minimize 3u−2v, take the smallest u and the largest v. Testing just the all-low and all-high corners would miss this minimum. Each neuron can need a different pair of corners.

**Mechanism.** For a fixed row w and integer box ∏[Lₖ,Uₖ], define m=Σ min(wₖLₖ,wₖUₖ) and M=Σ max(wₖLₖ,wₖUₖ). Every term lies between its two extrema. Summation preserves the inequalities. Independent coordinates allow simultaneous choices attaining m and M **for that row**. Positive-denominator nearest rounding is monotone, as are fixed bias addition, signed clipping and ReLU. Applying the deployed transfer in order to m and M gives attained scalar extrema on the box, although intermediate scalar values may be missing and different rows' extremizers may disagree.

**Formal handoff.** For all a∈A, fᵢ(m)≤zᵢ(a)≤fᵢ(M), where fᵢ denotes the post-MAC transformation for row i. Prove the two endpoints lie inside each promised enclosure, for every row. This yields universal containment. ESBMC checks the instantiated C arithmetic/assertions; mathematical reasoning supplies the quantifier over all a. This proof needs fixed parameters, consistent indexing, ordered nonempty bounds, appropriate monotonicity, common scales, no overflowing intermediate and faithful harnesses. Over a correlated subset the same box bounds remain safe but need not be attained on that subset. Removing the endpoint lemma would leave checks of two deterministic examples, insufficient on their own. M §§4.4–4.5, S16,30, A §3.2.

**Walk through a genuine artifact.** Open C in the evidence table. These line numbers belong to the archived Iris sample 18, Q10/F8 file itself. Its first row is (43,109,−119,42), b=35, A=[134,136]×[21,22]×[151,153]×[149,150]. The min corner is (134,21,153,149); the max is (136,22,151,150). Their sums are −3898 and −3423, rounded to −15 and −13, giving endpoints 20 and 22. Check the accepted interval against the actual constants below. This calculation describes row 0 only.

| Lines | What the C statement actually does |
|---|---|
| 1–10 | Include headers, set four inputs, ten rows, both scales 256, Q=10 and activation kind 0. Thus this instance checks clamped pre-activation. |
| 11–26 | Comments describe the local contract. Actual constants and executable assertions determine its meaning. |
| 28–37 | Embed weights, biases, the deflated row targets, both input endpoints and per-row tolerance. Row 0 target [20,22], tolerance 2 gives accepted [18,24]. |
| 39–50 | Reserve witness fields, declare ESBMC's assertion and bind the helper assertion macro. |
| 51–73 | Round by positive denominator, explicitly handle negative arguments, construct the signed limits, saturate, and widen each multiply before adding to the accumulator. |
| 74–125 | Absolute value, pairwise clamping and activation enclosure utilities. ReLU6 support in a template is unrelated to the evaluated networks. Kind 0 leaves these pre-activation values in place. |
| 127–143 | Assert positive scales, valid width and tolerance denominator. These configuration checks are insufficient to prove that every intermediate fits. |
| 144–156 | Iterate over rows, initialize two widened accumulators, widen stored target bounds, assert ordered target, load the row tolerance. |
| 157–167 | Read each weight and both bounds, assert lo≤hi, choose the minimum's input by the weight sign and the opposite for the maximum. No nondeterministic input is declared. |
| 169–182 | Round both sums by INPUT_SCALE_FACTOR, add integer bias, clamp, call the selected activation transformer and clamp again. |
| 184–207 | Expand target by tolerance, compare both sides. On failure choose the offending extremal input and record its coordinates for replay. |
| 208–243 | Recompute the witness through the pointwise kernel and assert membership on the failing branch so a trace identifies a concrete local corner. |
| 245–256 | Assert both endpoint inequalities for each row. main calls the checker and exits. |

The tightened historical template also emits the separate reachable-enclosure assertion when supplied with reachable bounds (H src/verification/c_templates.py and preqbmc.py:2821). The archive example and abbreviated S30 are good for reading the MAC. Neither should be substituted for every actual cohort harness. A local witness lives in that layer's assumed coordinates.

<a id="m10"></a>
### 10. Ordinary and tightened contract composition

**Intuition.** The next layer must accept every activation that its predecessor can actually produce. In particular, its assumption must **contain** every reachable outgoing activation; it may allow extra points. Reversing this inclusion can silently drop an execution.

**Mechanism.** Aˡ is the incoming integer box, Gpreˡ bounds clamped pre-activations, Eˡ is an independently asserted enclosure of those same pre-activations. Ordinary composition gives Gactˡ=ρ(Gpreˡ). With tightening use Hˡ=ρ(Gpreˡ∩Eˡ). On coordinate intervals a monotone ReLU and a nonempty intersection permit intersecting the two ReLU images. Slide 14 uses Gpre=[−3,8] and E=[−1,5]. Ordinary Gact=[0,8]; tightened H=[0,5]. Using the smaller box without the extra checked enclosure would be a missing proof obligation.

**Formal handoff.** Base: allow every integer in A¹. Step: assume all actual prefix activations belong to Aˡ. Each discharged row bounds zˡ in both Gpre and E. Therefore every actual next activation belongs to Hˡ⊆Aˡ⁺¹. H:2821–2989 emits E, clamps bounds to the logical width, applies max(0,·), intersects by coordinatewise maxima/minima, rejects inverted intersections, stores integer endpoints **with fractional width**, and refuses missing or differently scaled predecessor bounds at H:2207. In tightened mode the recorded inclusion can compare a box with the box just assigned from it. Its truth is a construction invariant, not independent validation of the assignment, enclosure, or artifact identity. Check row coverage, successful reachable assertions, shape, nonempty A¹, unchanged scales and identity of selected candidate. Vacuity sentinels probe assumptions in symbolic queries; an expected failure of a deliberately false assertion is evidence of feasibility, not proof of domain coverage or of the desired property. Without the induction, separate green status flags may concern incompatible inputs. M Eqs. 6–8, S14,16.

<a id="m11"></a>
### 11. Output-neuron blocks

**Intuition.** A layer promises ten individual bounds. One can check them in batches while feeding each batch the whole incoming box. The trained network still has ten neurons.

**Mechanism.** β=0 selects the full-layer route. At width ten, β=10 takes one block by the block route, β=5 takes two, β=2 five and β=1 ten. A final short block covers any remainder. Each row depends on the incoming vector and its fixed row parameters, not its neighboring outputs. Hold the assumption, parameters, scale, arithmetic and quantifiers fixed. No input split, pruning, subnet training or independent block format search occurs.

**Formal handoff.** Given a partition of row indices B₁…Bₖ, (∀a∈A, ∧ᵢGᵢ(a)) ⇔ ∧ᵣ(∀a∈A, ∧ᵢ∈BᵣGᵢ(a)). Distribute ∀ over a conjunction and regroup identical conjuncts. All required blocks must succeed. Deleting a row or introducing a smaller domain breaks the converse. Independent invocations reduce the formula and live state per query, but create front-end/solver startups and do not remove other query stages. Equality of proof obligations implies no runtime inequality. The result is a local layer proof; the whole network still needs induction and output checking. M Eq. 13, H:2075–2090,4681ff, S15,31.

<a id="m12"></a>
### 12. A shared symbolic state at the output

**Intuition.** If t scores h+1 and j scores h for h∈[0,3], the target always wins. Comparing its minimum 1 with the rival's maximum 3 misses this because the extrema require different h.

**Mechanism.** An interval screen of the Eq. 16 type requires pessimistic target lower bound to exceed pessimistic rival upper bound (with error allowances only if the bounds' interpretation needs them). Failing the screen leaves an unresolved competitor. Under the evaluated tightening option the analytic-only shortcut is disabled. The output harness chooses one integer activation vector nondeterministically, assumes its box and validated cuts, computes both fixed-point logits with that **same** vector, and asserts target > rival. The integer margin must be at least one code; comparing logits directly avoids overflow from a narrow subtraction.

**Formal handoff.** For every j≠t, prove Ψⱼ: ∀a∈Aᴸ∩Ccuts, yₜ(a)>yⱼ(a). Different queries may use different witnesses, but within each query the vector is shared. UNSAT for every negated margin completes the chain. SAT on this abstraction may produce an impossible hidden state. To call it a network refutation, find a valid original encoded input reaching a violation and confirm it with the correct fixed candidate and preprocessing. H forward_quantization_with_esbmc, _record_output_margin_check, src/verification/c_templates.py; R query_stages.csv counts 767 verified competitor calls across the completed matrix. M Eqs. 16–17, S16,32. Without a final margin proof, containment in ad hoc boxes is insufficient.

<a id="m13"></a>
### 13. Relational cuts and the price of validating them

**Intuition.** If h₁=h₂, their reachable states lie on the diagonal of a square. The enclosing square admits (0,1), a point the network cannot reach. A pair of inequalities for h₁−h₂=0 removes it.

**Mechanism.** A cut bounds a direction d·a between two constants. In the output path examined, H:3426ff forms competitor-minus-target weight directions. _solve_margin_direction_milp at H:3129ff builds a real hidden prefix with affine equalities, ReLUs and finite DeepPoly bounds. It optimizes the selected linear direction; direction selection itself is algebraic. The CBC adapter is python-mip, not implied by the name of a binding in the bibliography. Quantize the direction, convert both endpoints into product-scale integer units, and widen for inherited error and coefficient conversion using rational arithmetic. This gives a *proposal*. Distinguish this path from hidden contract-row proposals and from the separate optional refinement loop (zero recorded rounds). There is also a difference in trigger: M §4.6 presents refinement after a failed hidden/output query. In the inspected output path at H:4374–4399, _margin_cut_bounds runs **before** _verify_output_margin_competitors_with_esbmc and can choose competitors unresolved by the preceding analytic margin screen. A timed-out validation or a validated cut therefore does not imply that an earlier symbolic margin query returned SAT. Describing the accepted relations simply as “computed by CBC” omits both the trigger and the crucial integer validation step.

**Formal handoff.** H:3246,3302,3426,3578; M Eqs. 14–15. Build a symbolic original **integer** input in A¹, execute the selected deployed prefix, assert c⁻≤d_int·a≤c⁺. Only a successful exact-prefix obligation qualifies the candidate for an assumption. Cache validity depends on the same prefix formats, domain/parameters, direction, units and endpoints. On timeout/failure omit it; the unconstrained box remains conservative. Adding an unvalidated cut could delete the only reachable violating input. Across the matrix 100/308 validations passed; 208 timed out. Validation consumed 73,648.4 recorded solver seconds, 82.27% of recorded ESBMC time. The 26 matched cuts-off cases achieved identical accepted Q/I/F and coverage outcomes. This shows cuts were unnecessary for those final successes under those settings. It does not identify a unique cause or imply uselessness when a box includes a harmful unreachable state. R query_stages.csv, paired_cuts.csv; S35.

<a id="m14"></a>
### 14. The complete theorem and the encoder counterexample

**Intuition.** Start inside the first integer box. Each actual hidden state stays within the next proven bounds, satisfies every proven cut, and consequently reaches an output for which all rivals lose. The first words, “inside the first integer box,” matter.

**Mechanism.** Fix the tensors, target, selected formats and deployed transition. Source eligibility and backward synthesis choose a candidate. For the integer theorem, require nonempty A¹; representable intermediate calculations; exact instantiation of common weights, order, signedness and scales; full block/competitor coverage; sufficiently unwound, successful required checks; sound endpoint reasoning and activation propagation; valid prefix cuts and correct Python transfer to the correct successor. Applying the induction in §10 yields all reachable final hidden vectors in the symbolic output domain. Apply §12 to each rival. A weaker proposal can make this proof harder to obtain; passing the final obligations is what gives it its meaning.

**Formal handoff.** Encoded theorem: ∀u∈A¹, ∀j≠t, N̂(u)ₜ>N̂(u)ⱼ. Desired deployment theorem: ∀x∈B, ∀j≠t, N̂(q(x))ₜ>N̂(q(x))ⱼ. A sufficient bridge is q(B)⊆A¹ for the actual clip/normalize/round/saturate encoder, input type, rounding environment and chosen format. The proof is substitution u=q(x). Equality of the sets is unnecessary. A guarantee about preserving a source prediction additionally needs the same target and a valid source claim. Neither theorem establishes the physical ground-truth label.

**Concrete failure of the general bridge.** H src/synthesis/pipeline.py:1190 passes normalized endpoints through float32, then _layer_input_bounds_int quantizes them. The deployed evaluation can encode higher-precision real inputs. A §3.5 documents x₀=0.5, ε=0.437500000001, F=3, Q=6. The true lower endpoint is about 0.06249999999900002: multiply by 8 and it rounds to 0. Float32 first makes it 0.0625; that half tie rounds to 1. The assumed box is [1,8]. For h=ReLU(x) and logits (2h, float32(0.1)), the source minimum margin exceeds 0.02499. At integer input 0 the compiled toy produces [0,1]. The existing audit records ESBMC success on [1,8] and failure with witness 0 on [0,8]. This diagnoses the domain construction, not a failed member of the 26 or a reproduced false status from the full synthesis driver. Restricting the physical sensor to uint8 or float32 gives a different B and must be specified before making a deployment claim. A sound repair would derive endpoints with outward error control under the stated encoder and archive per-case inclusion evidence. S8,18,23,24.

<a id="worked"></a>
## One complete whiteboard derivation

This is an educational calculation. No solver output is claimed. To keep the arithmetic visible we choose a sufficient backward box by inspection, fix one candidate, use exact dyadic weights and a separable monotone input encoder. The implementation normally uses DeepPoly, CBC and a search.

1. **Source and target.** Let B=[¼,½]×[0,¼], a clipped infinity ball of radius ⅛ around (⅜,⅛). z₁=x₁−x₂, z₂=x₁+x₂−⅜, h=ReLU(z). Set yₜ=2h₁+2h₂+2, yⱼ=2h₁+2h₂. The desired strict margin is exactly 2 for every real source input.
2. **Forward bounds.** z₁∈[0,½], z₂∈[−⅛,⅜]. Therefore h∈[0,½]×[0,⅜]. The second ReLU is unstable. Bounding yₜ and yⱼ independently gives [2,3.75] and [0,1.75]. The target lower bound exceeds the rival upper bound by 0.25, so even this conservative source screen establishes eligibility. The exact symbolic difference is 2.
3. **Backward admissibility.** Every finite real hidden vector preserves this suffix's margin. For convenience choose the pre-activation box P=[−½,1]², a sufficient subset. There is no claim CBC would choose these bounds.
4. **Candidate.** Choose F_in=F_hidden=F_out=3, I=2 plus sign, Q=6, S=8. All coefficients/biases and relevant clamped results fit signed codes [−32,31]. This is feasibility checking of one choice.
5. **Encode.** Use clip then nearest RHAZ, with exact endpoints. A¹=[2,4]×[0,2]. Hidden integer rows (8,−8) and (8,8), biases (0,−3). Output rows both (16,16), biases 16 and 0. A code n means n/8.
6. **Budget.** Comparing the first affine map on the **same decoded lattice input**, take δprev=(0,0). M=(4,2), so δ=ceil(6/16)+1+0=2 per row. P maps to [−4,8], deflates to T=[−2,6], and the C comparison restores [−4,8]. A quantitative error theorem comparing arbitrary pre-encoding real inputs would need to budget their encoder deviation too.
7. **Hidden extrema.** First row uses (2,2) for its minimum, (4,0) for its maximum. Sums 0,32 divide by 8 to [0,4]. Second uses (2,0),(4,2); sums 16,48 divide by 8 and bias −3 gives [−1,3]. All four code endpoints are within the accepted target.
8. **Local C obligations.** For each row check lower≥−4 and upper≤8 after rounding, bias and signed clamp. For tightening additionally check the proposed E boxes [0,4], [−1,3]. These are algebraic evaluations of what a generated checker would assert.
9. **Block composition.** With β=1 check rows {1} and {2} over the same A¹ and Q6/F3. Their conjunction gives both bounds for each actual input. β=2 would group the same obligations in one check.
10. **Activation and propagation.** ReLU of the intersection of Gpre and E gives A²=[0,4]×[0,3]. Ordinary ReLU of the loose targets alone would give [0,8]². Both contain every reachable hidden vector, but the tighter one is substantially more useful.
11. **Output.** For a common symbolic (u,v)∈A², the logits in integer codes are 2u+2v+16 and 2u+2v. The largest target is 30, so the signed clamp never changes either result on this box. The difference is exactly 16. The separate output ranges [16,30] and [0,14] also separate on this tightened box. On the ordinary loose box the target can saturate at 31 and both logits can tie at 31; tightening has removed this spurious output witness.
12. **Encoded conclusion.** Every integer input in [2,4]×[0,2] gives a strict target win. No relation between hidden coordinates was needed because the margin identity holds even over their enclosing box.
13. **Real transfer.** q is monotone per coordinate here, uses the specified exact normalization and matches the deployment encoder. Quantizing the true endpoints gives (2,0) and (4,2), so q(B)⊆A¹. Substitution proves the real-input statement **for this example**. The endpoint premise is exactly the one that fails in the separate diagnostic above.

<a id="audit"></a>
## Scientific audit by severity

Severity measures the effect on **the named claim**. A confirmed gap in a stronger transfer claim is not evidence of a false integer result. No critical violation of the conditional encoded-domain theorem was demonstrated by this investigation.

| Severity and status | Claim under examination and evidence | Implication, wording for the talk, and required action |
|---|---|---|
| **High · confirmed general counterexample** | M Eq. 4 and Algorithm 1 discuss x∈B, while the final obligations start at A¹. S8,23; pipeline.py:1190 and A §3.5 supply the half-tie witness. | A real input can encode outside the proof domain and yield a different class. Say “coverage is an additional premise; our audit has an example where it fails.” Establish inclusion for each deployed encoder/region before claiming transfer. Published cohort failures are unestablished. |
| **High · confirmed logical nonimplication** | M §§4.2–4.4 and S13 describe sufficient real preimages. A closed minimum-violating boundary, tolerance and projection are present; Eq. 11 is implemented by outward scaling and integer deflation. See §§4–5 above. | Even exact integer containment does not imply decoded containment in P. Give the [0,10] example. Treat P as proposal in this proof. A stronger theorem needs safe boundary selection, certified inclusions and explicit units. |
| **High · conditional implementation correspondence** | M §§4.4,4.9 and S9,16 use generated C. Separate deployment/harness renderers and Python composition, E2E run mode and fallback off, finite comparison split. H c_qnn_generator.py, c_templates.py, R python_c_exact. | Actual object is local generated C plus mathematical composition. Full binary equivalence or verification of the whole executable would exceed the evidence. Bind model/harness hashes, prove transition correspondence or check complete exported execution. |
| **High for a general arithmetic theorem · conditional** | Endpoint monotonicity presumes mathematical MACs. Paper profiles omit --overflow-check. At the clean e7b1aa86 hash named by two primary runs the later per-prefix/rounding checks are absent; 0e63f4e6 and 59042988, named by 24 primary runs, contain them. The actual worktree for the first two cannot be identified from the hash alone. H invariants.py and preqbmc.py, R git_commit. | A 128-bit accumulator is finite and signed C overflow invalidates the mathematical lemma. Distinguish versions. Small actual widths permit a strong independent bound below; no overflow witness in the suite. Preserve checked intermediate-range certificates including auxiliary expressions before upgrading the general claim. |
| **High · confirmed provenance mismatch, cause unresolved** | Two primary rows pass a predicate that requires verified_bound_tightening.arithmetic_safety_status, a field absent from their recorded clean source revision. See the two-run comparison in Evidence above. | The run metadata support the encoded count, but the commit IDs alone are insufficient for exact reproduction. Report the discrepancy without subtracting cases or asserting that overflow occurred. Recover the executed sources and reports. |
| **High for status interpretation · confirmed** | Raw contract_status=VERIFIED, no_saturation_status=SKIPPED, raw_final_status=PARTIAL_VERIFIED; raw_guarantee_level can say deployed-transfer. Original matrix configuration required formal no-saturation for its strongest success label; quality refinement was off. M §§5.1,5.3, S18. | “26 contract-component successes” is defensible. “26 full pipeline passes under its configured criterion” is false. Give both statuses, name the skipped check, and distinguish the manuscript's encoded-evidence reanalysis from the original strict metric. |
| **Medium · confirmed** | H:935 uses a non-strict source gate, ordinary numerical bounds, and a finite sentinel for the rival maximum. M §§2,4.1–4.2 specify strict classification; S8,12. | Equality is insufficient; tabulated positive source margins avoid this particular tie problem in the observed runs. Do not equate numerical source analysis with certified IEEE execution. Use a strict gate, stable numerical enclosures and the same target throughout. |
| **Medium · confirmed trust boundary** | H:2821ff checks a reachable enclosure locally; the tightened chain record can compare the newly propagated box with itself. M Eqs. 7–8; S14. | The induction is sound if the boxes correspond, but a Python flag alone is no independent certificate. Validate selected row/format/scale associations across all stages, nonempty intersections and the identity of the actual next assumption. |
| **Medium · confirmed** | “Absence of saturation” and “correct inference with saturation” are distinct. Test diagnostics record nonzero maximum saturation, e.g. up to 41.111% on Iris in the saved diagnostic. M §5, S18,21; R table_gap.tex. | The clamped margin theorem permits clipping. Quality diagnostics operate on a test split and cannot prove absence on the local region. Formal no-saturation for a specified layer/domain would require proving preclamp bounds there. |
| **Medium · confirmed** | M §5.1 names Z3 throughout; R actual primary commands specify 486 Z3 calls on MNIST, 362 Bitwuzla calls on Iris, 36 Bitwuzla on Seeds. S17 gives the dataset split. | Correct the experimental-method description when speaking. The selected backend changes reproducibility and performance interpretation, not the intended integer semantics. |
| **Medium · confirmed qualification** | M §5.1 says CBC computed relational cuts. The historical output-direction path uses CBC optimization of a real prefix, algebraic directions, integer widening, then ESBMC validation. M §§4.6,5.3, S35. | In particular, output cuts can be prepared after an unresolved analytic screen and before the first symbolic rival query (H:4374–4399). The wording is adequate for the proposal's optimizer only. It would be wrong to call CBC the certifier, to claim every proposed inequality was used, or to present a successful hidden CEGAR refinement. Preserve per-cut provenance; missing original logs prevent independent candidate-by-candidate replay here. |
| **Medium · experimental** | R Table 4 controls differ in revision/limits; 20/26 cuts pairs share revisions; single timings and sampled memory. M Fig. 2, §§5.1–5.3, S19–20,34–35. | Give matched β=1,2,5 trends and descriptive controls. Runtime variation and different property budgets preclude a controlled global speedup. Match budgets, revisions and repeated seeds/timings for stronger attribution. |
| **Medium · experimental** | 26 cases, 16 model/sample centers and 156 derived executions; 1/10 earlier with a different success criterion. M §§5.1,5.3, S17–18,37. | Repeated radii and shared tensors limit independence. No statistical generalization or measured improvement from 10% to 100%. Keep denominators separate. |
| **Medium · experimental** | R bits, nominal_packed_saving_pct, python_c_exact; M §5.3; S21. int64 arrays and widened intermediates remain. Matched external cases lack independent Keras/ONNX tensor parity. | The reported savings refer to a hypothetical packed parameter layout. Empirical bit agreement refers to tested final integer logits. Measure an actual packed target and audit tensor parity for stronger performance/comparison claims. |
| **Medium · partially evidenced** | M §5.1, S17,30 claim full loop unwinding. H src/verification/esbmc.py:144–191 infers a bound from generated constants with room for exit; command records include --unwind. The paper profiles rely on default unwinding checks. | “Configured bounded checks on finite loops” is secure wording. The installed 7.11.0 help lists --no-unwinding-assertions as the disabling switch, and zero recorded commands pass it. This corroborates the setting; exact per-loop transcripts and correspondence to every historical binary remain a separate evidence requirement. A SAT witness at an unwinding assertion is different from a failed margin. |
| **Low to medium · mathematical notation** | M §2.2 Eq. 3 uses rounding-like notation for saturation; Eqs. 9–11 mix real/integer endpoints or leave magnitudes/scale easy to miss; Eq. 16 needs a precise interpretation of G and δ. S5,6,29,32. | Use signed clamp, distinguish F⁰, use absolute magnitudes and write scale conversions explicitly. Adding δ twice can make an interval screen needlessly weak or misstate what it checks. Report that explicit output queries handled all rivals on the tightened path. |

**How reassuring is 128 bits here?** For the primary architecture fan-in ≤784 and logical widths ≤15, even the deliberately loose bound 784·2¹⁴·2¹⁴ < 2³⁸ bounds the magnitude of every MAC prefix if its operands obey the reported signed widths. A bias and half-denominator at these formats leave ample headroom for the core MAC/round/add. This is a deduction from reported widths, not a replay of all emitted constants, index arithmetic, auxiliary cut products or unselected search candidates. For general inputs, check the product, each prefix accumulation, the negation of INT128_MIN, the half-denominator addition, the bias, shifts and narrowing to actual storage. “Final sum fits” alone is insufficient, since cancellation can follow an overflowing prefix.

<a id="results"></a>
## Research questions and what the records answer

The three questions below reproduce the wording in M §4.9, p. 11. Interpret the denominator and metrics through §5 and the frozen evidence.

### RQ1 · “What fraction of independently selected input regions is certified?”

The experiment asks whether synthesis can terminate with sufficient evidence on the selected suite. Select β=2, 300 seconds per query, 20 GiB per query, serial ESBMC jobs, ESBMC 7.11.0, Intel Core Ultra 7 155H. Five primary networks. Iris uses samples 0–9 at ε=.01. Seeds uses sample 13 at ε=.001,.005,.01. MNIST 10 and 10×10 use sample 3 at raw ε=.25,.5,1,2,4; MNIST 25 uses samples 3,2228,9389 at .25. Thus 10+1+1+1+3=16 **model/sample** centers, yielding 10+3+5+5+3=26 configurations. Two architectures at one digit count as two model/sample centers. The 156 **completed** matrix configurations reuse those 26 regions. The wider runner ledger also lists 13 failed and five skipped matrix entries. Reporting 26/26 for the prespecified arm-A, β=2 suite does not assert that every scheduled control completed. All 26 had encoded contract evidence, partial overall status, and no independent real-coverage audit. M Table 2 and §5.3; S17–18,23,33,37.

**Interpretation of small MNIST radii.** Raw ε=.25 gives normalized ε≈.0009804, below one raw gray-level step. A strictly uint8 sensor has no neighboring integer gray level within that radius. A continuous raw box around the same image can still cross internal rounding boundaries. For the *final selected candidates*, the following read-only reconstruction used the local Keras MNIST test samples, the R Q/F vectors, clipping to [0,255], division by 255, the historical float32 endpoints and nearest-away quantization. Count coordinates where the two endpoint codes differ. These are reconstructed counts, not counts supplied by per_run.csv or a new verification experiment.

| Model and center | Raw radii in order | First fractional widths | Varying encoded coordinates out of 784 |
|---|---|---|---|
| MNIST 10, 3 | .25, .5, 1, 2, 4 | 8, 7, 8, 7, 7 | 34, 58, 784, 784, 784 |
| MNIST 10×10, 3 | .25, .5, 1, 2, 4 | 8, 8, 8, 8, 8 | 34, 784, 784, 784, 784 |
| MNIST 25, 3 / 2228 / 9389 | .25 each | 8 / 7 / 7 | 34 / 19 / 109 |

For example, on the 34-coordinate case each varying coordinate has two possible codes; the product box then has 2³⁴ points. This measures lattice variation, not perceptual diversity. Candidate formats can change with radius, so varying-coordinate counts need not scale simply with ε. The comparison also works without floating-point assumptions about the reference endpoints. Represent each raw endpoint in quarter-pixel units as b=clip(4·pixel ± 4ε,0,1020). For nonnegative pixels the exact nearest-away code is floor((2·b·2ᶠ+1020)/2040), before logical clipping. Every coordinate of both reference endpoints agreed with the reconstructed float32-then-encode endpoints for all 13 selected MNIST cases. The integer widths leave these normalized pixel values representable. This diagnostic uses the available test tensors and assumed encoder; it does not establish the identity of every original generated harness or the semantics of future sensor inputs. Earlier reports of singleton *candidate* boxes cannot be substituted for final selected boxes.

### RQ2 · “Does the current evaluation quantify any reduction in query time or memory from block-wise verification compared with a monolithic baseline?”

Yes for descriptive controls and the matched small-block trend; a controlled general speedup is unresolved. Here “monolithic” means the whole **hidden-layer contract**. M Table 4, S19–20,34. All five entries below use MNIST 10, sample 3, raw ε=.25 and final Q=(13,8). Max time and RSS concern hidden queries; calls include all solver stages; pipeline wall includes the rest of the workflow.

| β | Per-query limit s | Pipeline s | Largest hidden query s | Peak sampled hidden RSS MiB | All calls |
|---:|---:|---:|---:|---:|---:|
| 0, full layer | 1,200 | 529.0 | 454.1 | 1,089 | 13 |
| 10, one block | 900 | 447.8 | 378.3 | 1,091 | 13 |
| 5 | 300 | 209.2 | 68.5 | 610 | 14 |
| 2 | 300 | 117.4 | 8.9 | 332 | 17 |
| 1 | 300 | 100.8 | 2.6 | 190 | 22 |

Figure 2 compares β=1/2/5 at 300 s, one run per point. Maximum hidden-query seconds for width 25 were 2.98/9.99/82.19, RSS 190/332/609 MiB. For exploratory width 100 these were 3.94/10.81/109.63 and 191/334/611. Width 10 appears in the table. Larger formulas can cost more memory and time per call, while many small invocations can cost more in aggregate (small Iris queries are particularly sensitive to startup overhead). Sampled process-tree RSS is not instantaneous peak allocation or target-device RAM. Whole-run peak query memory can be dominated by a cut. Separate completion/escalation entries in table_controls.tex include β=0 wall 625.5 s at 1,200 s and 465.7 s at 1,800 s, β=10 wall 413.4 s at 1,800 s. These are separate campaigns, not interchangeable replicates. Do not use their broader peak RSS as hidden-query RSS.

**Cut ablation.** At β=2 and 300 s/query, all 26 region-matched pairs have identical Q/I/F and successful encoded evidence with cuts on/off. Median paired time ratios for Iris, Seeds, MNIST 10, MNIST 25 and MNIST 10×10 are 1.00, 1.00, 4.87, 5.79 and 7.73. Respective median peak query RSS on/off is 79/79, 79/79, 5573/297, 2533/332 and 6249/368 MiB. Calls on/off are 36/36,12/12,19/16,29/24,60/52. Of 4,869 recorded matrix calls, 3,017 were deterministic preimage checks, 767 symbolic competitor checks, 777 expected-failure feasibility sentinels and 308 optional cut validations. 82.3% is the *sum of validation elapsed time divided by total recorded ESBMC elapsed time* across this matrix, not 82.3% of total end-to-end runtime or failures. Zero hidden refinement rounds. Six revision-mismatched pairs weaken causal timing attribution. S35.

### RQ3 · “What accuracy and memory reduction does the synthesized quantization format achieve?”

RQ3 links property-directed precision choices to predictive performance and storage estimates. Each row aggregates **region-specific formats**, not retrained replicas. Accuracy is integer C on the full test split (Iris 30, Seeds 42, MNIST 10,000). Runtime is median [Q1,Q3] seconds, not a confidence interval. Q ranges are per layer; mean bits are parameter-weighted. Saving = 100·(1−ΣₗnₗQₗ/(32Σₗnₗ)). M Table 2, §5.3; R per_run.csv, table_main.tex; S21,33.

| Model (shape) | Encoded | Q by layer | C accuracy %, mean ± sample SD | Runtime s [Q1,Q3] | Bits/parameter | Nominal saving |
|---|---:|---|---:|---|---:|---:|
| Iris 4–10–10–3 | 10/10 | 7–10 / 11–15 / 6–8 | 89.00 ±3.16 | 8.1 [7.4,8.8] | 10.45 | 67.3% |
| Seeds 7–15–3 | 3/3 | 7 / 6–7 | 90.48 ±0 | 3.8 [3.8,4.0] | 6.90 | 78.4% |
| MNIST 784–10–10 | 5/5 | 12–13 / 8 | 89.72 ±0.03 | 411.3 [390.1,1899.3] | 12.34 | 61.4% |
| MNIST 784–10–10–10 | 5/5 | 13 / 13–14 / 8 | 89.90 ±0.01 | 2763.4 [2755.6,2764.4] | 12.94 | 59.6% |
| MNIST 784–25–10 | 3/3 | 10–13 / 7–8 | 91.31 ±0.36 | 1174.3 [872.7,1438.4] | 11.29 | 64.7% |
| Exploratory 784–100–10 | 1/1 separately | 12 / 8 | 97.70, single run | 3637.7, single run | — | — |

Python fixed-point and compiled C agreed coordinatewise on every tested integer logit for the main comparisons. They use the same Python-side encoder. Keras quantized simulation versus integer deployment is a different comparison: mean prediction mismatches were 3.67% (Iris), 0% (Seeds), and 0.48%, 0.44%, 1.09% in MNIST table order. Exact deployment/reference logit agreement can coexist with these discrepancies. No board energy, flash, latency or packed binary size was measured here.

### Comparative and historical evidence

| Corresponding MNIST model/sample at .25 | PreQ-BMC encoded contracts s | Quadapter preimage verified s | CEG4N top-1 equivalence timeout s |
|---|---:|---:|---:|
| 10 / 3 | 117.4 | 6.9 | 1209.9 |
| 25 / 2228 | 571.1 | 6.9 | 1209.5 |
| 25 / 3 | 1174.3 | 6.9 | 1208.8 |
| 25 / 9389 | 1702.4 | 8.0 | 1222.3 |

M §5.2 Table 3, S22,36. The local logs describe native tool outcomes. Different searches, semantics, budgets and unestablished tensor identity preclude ranking algorithms by speed or concluding that CEG4N failed because these cases are unsafe. In M §5.3 and S37, **one out of ten** earlier MNIST cases met that campaign's stricter deployed-transfer criterion; the other nine were inconclusive. The later 26-case evaluation used a revised pipeline and encoded-contract metric, and included tabular cases. The historical label describes its campaign criterion; the general encoder caveat still applies. Subtracting the two percentages does not measure a methodological improvement.

<a id="prior"></a>
## Related work and the strongest novelty objection

| Prior work | Object, property and technique | What carries over and what changes |
|---|---|---|
| Quadapter, Zhang et al. [27] | Trained source and candidate quantized model; synthesize layerwise precision to preserve specified behavior using forward abstract reachable sets and backwards underapproximations of property preimages. Historical robustness code uses DeepPoly, MILP and a forward precision search. | Closest **synthesis** ancestor. PreQ-BMC adopts that direction of reasoning and replaces the final acceptance evidence with finite-word generated C obligations, an explicit composition chain and strict output-rival checks. Do not claim invention of backward preimages. |
| QNNVerifier, Song et al. [24] | Models neural-network implementations in C, uses ESBMC and abstraction to check safety/robustness properties including finite arithmetic. Local NNet2C and fixed-point generator files illustrate the implementation object. | Closest challenge to novelty from the implementation side. C-based QNN verification and using ESBMC are prior art. Here the question includes selecting a feasible layer format with property-directed proposals and block-wise local checks. |
| CEG4N, Matos et al. [19] | Quantizes a network and uses counterexamples from equivalence checking to refine candidate precision. The saved comparison asks for top-1 equivalence of two networks over a region. | Shares search/verification feedback. Quantizing to match the source at each input is different from proving one designated target dominates throughout an encoded region. Describe the compared configuration, not an impossibility for the tool. |
| QNNRepair, Song et al. [25] | Uses passing and failing repair tests, fault localization to identify responsible neurons, and a MILP to adjust selected weights in an already quantized model. | Related work on dealing with quantization errors. The LADC intervention selects formats for a given trained architecture and proves a local property under the resulting integer semantics. |
| DeepPoly, Singh et al. [23] | Abstract domain of numerical intervals and symbolic affine bounds for sound overapproximation of neural networks, including ReLU relaxation. | Provides source bounds and a pruning criterion. It does not supply the certificate for the actual integer C transition. |
| ReLU/bit-precise SMT verification [1,10,14,15] | Solvers for network satisfiability/counterexamples under specified network encodings. Real piecewise-linear and finite-word models have different operations. | No claim of first neural SMT encoding, first bit-exact quantization verifier or new SMT decision procedure. Here SMT receives C-derived bit-vector obligations as part of synthesis. |
| Fixed-point SMT theory [2] | Defines formal operators and semantics for fixed-point expressions and supports reductions/decision procedures. | Relevant semantics literature. The LADC implementation emits integer C with explicit scale and clamp, then uses bit-vectors through ESBMC. It introduces no new solver theory. |
| Software BMC / ESBMC [5,8] and implementation semantics [6] | Symbolically checks bounded program computations; program analysis depends on the language-level meaning of arithmetic, types and control. | Inherits bounded symbolic execution and the solver. The application contributes a particular generation, decomposition and evidence interpretation for property-directed quantization. |

**If challenged that this is integration:** agree. Simply putting three tool names next to one another would contribute little. Here the interface matters: real preimages must be turned into integer obligations with explicit units, signed clipping and rounding must agree across layers, the block checks must reassemble under one candidate, and competitor checks must preserve a common activation vector. Table 4 gives a measured reason for the decomposition. The implementation and the exposed failure modes make the combined method assessable. A first-ever claim or a claim of universally better efficiency is unnecessary and unsupported. See M Table 1, M §§4–5, S11 and S36–41.

<a id="talk"></a>
## V15 slide-by-slide speaking guide

The **Speak** paragraphs are the timed script. At approximately 114 spoken words per minute, 2105 whitespace-delimited words take **18:30**. This is a planning estimate, not a measured rehearsal. The 20-minute slot leaves 1:30 for pauses, pointing and slide changes, followed by 5:00 for questions. The original notes allocate the full 20:00. The cumulative checkpoints below use the shorter script.

### 1. Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural Networks

**Purpose and prerequisite.** Frame the research question. Read “bit-precise” as a statement about particular C operations.

**Visual and transition.** The title connects a synthesis method to a verification object. Open with that object, then give the route on slide 2.

**Speak · 21 s · finish 0:21.** Our starting point is a classifier that works in floating point. We want to choose a fixed-point format for each layer and explain what happens to one decision when the resulting integer C program runs on a whole input region.

**Short version.** We select layer formats and check a local decision property of the resulting integer C.

**Likely question and qualification.** Does this cover the compiled binary? The claim concerns modeled generated obligations.

### 2. Agenda

**Purpose and prerequisite.** Orient the audience. Know the seven headings in v15.

**Visual and transition.** Trace the list from constraints to background and related work, then method, experiments, limitations and conclusions. Hand off to the digit example.

**Speak · 15 s · finish 0:36.** I’ll use one digit to connect the arithmetic to the property. Then we can look at the synthesis method, the checks it produces, and what the experiments actually establish.

**Short version.** I’ll define the arithmetic and property, explain the method, and finish with its evidence and limits.

**Likely question and qualification.** Where will you discuss limitations? They have their own section after the results.

### 3. Embedded Inference Under Resource Constraints

**Purpose and prerequisite.** Make the device constraint concrete. Know the 28×28 input shape.

**Visual and transition.** The zero is sample 3. The illustration connects storing weights and activations to computation. It motivates the compression choices next.

**Speak · 46 s · finish 1:22.** Imagine a battery-powered reader that recognizes handwritten digits locally. The zero on the slide is an actual input from our evaluation. A device has to store the parameters and intermediate activations, fetch weights and carry out multiply–accumulates. These operations draw on its memory, compute and energy budgets. The study itself evaluates the network and its generated C. The costs occur in different places. Parameter storage is paid even between inferences, while temporary activations depend on the execution schedule. Our reported storage metric will cover the parameters only.

**Short version.** A digit takes 784 features. Storing and processing them motivates quantization on small devices.

**Likely question and qualification.** Did you measure power or use this reader? It is an illustrative deployment.

### 4. Model Compression for Embedded Inference

**Purpose and prerequisite.** Distinguish interventions on structure from interventions on representation.

**Visual and transition.** Point to removed connections, a narrower network, then the 0.30→0.25 weight. The last panel leads to the grid.

**Speak · 35 s · finish 1:57.** Pruning removes selected connections. A narrower architecture changes how many neurons the network computes. Post-training quantization preserves the trained architecture and changes how weights and activations are represented. Our objective is to synthesize layer-specific fixed-point formats while formally checking whether the generated C implementation preserves the required classification property. In the illustration, the highlighted weight is 0.30 in the trained model and 0.25 on the illustrated grid.

**Short version.** We keep the architecture and change its layer formats after training.

**Likely question and qualification.** Was pruning combined with quantization here? Only the precision selection was evaluated.

### 5. Fixed-Point Quantization

**Purpose and prerequisite.** Introduce the grid. Know how sign, I and F consume four bits.

**Visual and transition.** Mark zero, the spacing, positive/negative half ties and the asymmetric upper limit. Now turn one number into a full MAC.

**Speak · 60 s · finish 2:57.** Read the number line from left to right. Here one bit is for the sign, one is an integer bit, and two are fractional bits. Each neighboring pair is a quarter apart. The sixteen integer codes run from minus eight to seven. Divide them by four to get the displayed values. Point to 0.30: its nearest grid point is 0.25. At the exact midpoint, 0.125 goes to 0.25, and minus 0.125 goes to minus 0.25. Once we reach the edge of the grid, further increases saturate at 1.75. One more observation about the rightmost tick: seven divided by four is one and three quarters. The missing positive endpoint follows directly from the signed encoding.

**Short version.** Sixteen codes at F=2 give quarter steps, from −2 through 1.75.

**Likely question and qualification.** Why is +2 missing? Two’s complement has one extra negative code.

### 6. Fixed-Point Layer Arithmetic in C

**Purpose and prerequisite.** Specify the transition verified later. Distinguish product scale from output scale.

**Visual and transition.** Read Eq. 5 from the sum outwards: widen, divide by incoming scale, round, bias, clamp, then hidden ReLU. The next example isolates one effect.

**Speak · 53 s · finish 3:50.** For layer l, I excludes the sign bit. F selects the scale: the stored integer n represents n divided by two to the F. A weight uses the current layer’s scale, while an incoming activation uses the previous scale. Their product contains both factors. The C kernel accumulates the integer products in a widened accumulator. It then divides by the incoming scale and rounds half away from zero. Now the sum and quantized bias share a scale, so the kernel can add the bias, clamp to the signed width and apply ReLU in a hidden layer. The output comparison uses logits.

**Short version.** A product has two scale factors. Divide by the input scale before adding the output-scale bias.

**Likely question and qualification.** Why not divide by the output scale? That leaves the wrong units when the scales differ.

### 7. Quantization and Decision Boundaries

**Purpose and prerequisite.** Show how the label can flip. Know how to solve a linear score equal to zero.

**Visual and transition.** Original boundary x₂=1.5x₁; rounded boundary x₂=x₁. At (1,1.4) the two scores are +.02 and −.10. The shaded wedge motivates a local question.

**Speak · 42 s · finish 4:32.** Use a classifier with zero bias that chooses A when its score is positive. The two lines show where the score is exactly zero, before and after rounding the weights. Put a finger on the point one, one point four. With the original weights the score is 0.30 minus 0.28, just above zero. Round the weights to quarter steps and it becomes 0.25 minus 0.35, below zero. We deliberately keep the features real here so the comparison isolates weight rounding.

**Short version.** Rounding the weights alone flips the sign of this example’s score.

**Likely question and qualification.** Is that the complete deployed arithmetic? The features are deliberately held real in this illustration.

### 8. Local Robustness Property

**Purpose and prerequisite.** Define the desired real-input property. Distinguish x, q(x), t and j.

**Visual and transition.** The image box clips each pixel to [0,255]. Follow the formula through q to the logits. Next ask where the assertion lives.

**Speak · 40 s · finish 5:12.** Take this zero and allow each pixel to vary by at most epsilon in raw pixel units. Clip at the ends of the valid range. Their product is our input box. We want the target score to exceed every rival for every input in that box. A tie already violates the requirement. The formula includes an encoder because the C function takes integers. Later I’ll come back to exactly which of those inputs the proof covers.

**Short version.** Every encoded image in the requested neighborhood should strictly favor the target; coverage connects that goal to the integer proof.

**Likely question and qualification.** Can a tied target count as robust? It fails the strict property.

### 9. Implementation-Level Verification

**Purpose and prerequisite.** Place the property in generated code. Know assume versus assert.

**Visual and transition.** Follow one nondeterministic output vector through both logit rows. This leads directly to the violation query.

**Speak · 53 s · finish 6:05.** Cordeiro and colleagues describe neural-network verification as a programming-language challenge. Here, the source model, encoder and C kernel assign precise meanings to the computations we want to verify. The source analysis establishes eligibility. The C harness checks an obligation about the deployed arithmetic. In the output example, choose an arbitrary integer vector in the assumed box, run the output layer and assert that the target logit exceeds one rival. Repeat the check for the remaining rivals. This choice of entry point is deliberate. We can inspect exactly which weights, rounding rule and output comparison are encoded in the verification program.

**Short version.** Choose one shared hidden vector and ask whether a competitor can tie or beat the target.

**Likely question and qualification.** Are the hidden preimage harnesses symbolic too? Those use deterministic row extrema.

### 10. SMT-Based Bounded Model Checking

**Purpose and prerequisite.** Explain solver outcomes. Know why an unwind limit matters.

**Visual and transition.** Point to A, bounded execution and negated G, then the three outcome boxes. Relate checking a specified object to related work.

**Speak · 43 s · finish 6:48.** Read the formula as a request for a counterexample. A describes the allowed inputs. C sub k describes the C executions explored with the configured loop bounds. The last part asks for a failed assertion. A satisfying assignment gives us a witness to inspect. If the formula is unsatisfiable and the finite loops have been fully covered, the obligation holds under those assumptions. If the solver runs out of time, neither conclusion follows. The distinction will matter when we compare tools.

**Short version.** SAT yields a harness witness; UNSAT closes that obligation under its assumptions; timeout is unresolved.

**Likely question and qualification.** Can SAT at a hidden layer refute the image property? Reachability needs separate evidence.

### 11. Related Work

**Purpose and prerequisite.** Position the contribution. Know all three comparison objects.

**Visual and transition.** Move from fixed-network program checking to search/refinement and backward preimages; introduce the combination on slide 12.

**Speak · 46 s · finish 7:34.** QNNVerifier starts with a quantized implementation and uses ESBMC to check program properties with finite-word-length arithmetic. CEG4N searches for bit widths through counterexample-guided refinement. In the corresponding cases in the paper, its objective is top-1 equivalence between the original and quantized models. Quadapter guides layer-format selection using backward preimages and checks containment at the model level. Our position is at the intersection of those questions. The proposed format is chosen with the help of the source model, and a candidate is accepted through checks of generated integer arithmetic.

**Short version.** We inherit preimage-guided synthesis and add specified compositional C checks.

**Likely question and qualification.** Was this the first C verifier for QNNs? QNNVerifier is direct prior work.

### 12. PreQ-BMC: Methodology Overview

**Purpose and prerequisite.** Show the whole algorithm once. Know the roles of gate, proposal, local proof and final margin.

**Visual and transition.** Follow arrows forward, backward, then forward again. A failed candidate can trigger search; an unresolved region is inconclusive. Zoom into the backward/forward handoff.

**Speak · 46 s · finish 8:20.** We start with the trained network. DeepPoly checks source eligibility and bounds the activations. Working backwards, we use CBC to propose regions that guide the precision search. We then move forward through the network, trying one format for a layer and generating C checks for it. Every required block must pass. Python passes the checked bounds to the next layer. At the output we check each competitor. A candidate may fail along the way; we can try another one. If the search is exhausted, the region remains inconclusive.

**Short version.** Source bounds guide backward targets, formats are tried forward, and generated C obligations decide acceptance.

**Likely question and qualification.** Does CBC certify the final integer network? The local and output checks close that argument.

### 13. Preimage-Guided Quantization

**Purpose and prerequisite.** Explain precisely what crosses the model/C boundary. Know integer units and real endpoints.

**Visual and transition.** O and the suffix inverse define ideal admissibility. The lower equation scales outward, then deflates. Slide 14 explains the checked handoff.

**Speak · 52 s · finish 9:12.** Read the arrows in opposite directions. Backwards, we ask which intermediate states could safely feed the remaining layers. This idea comes from Quadapter. Forwards, we need an actual integer target for the candidate C layer. We scale the proposed real endpoints, round them outward and reserve an integer allowance for quantization and inherited error. If that leaves an empty interval, we reject the candidate. The harness expands a nonempty target by the allowance when checking its endpoints. Success certifies that integer comparison. Outward rounding can include a point beyond the original real preimage, so the output check still matters.

**Short version.** The MILP proposes intermediate bounds; a nonempty budgeted target becomes a generated integer contract.

**Likely question and qualification.** Does integer containment prove real preimage membership? The outward rounding can admit an extra lattice point.

### 14. Layer-Wise Verification and Contract Composition

**Purpose and prerequisite.** Teach tightened composition. Know pre-activation versus post-activation.

**Visual and transition.** Use the three numeric intervals and the ReLU image. This is the interface that every block on the next slide must respect.

**Speak · 46 s · finish 9:58.** Suppose the contract allows clamped pre-activations from minus three to eight. Applying ReLU would let the next layer assume zero through eight. But for this format we also check that the actual pre-activation stays between minus one and five. Both facts hold for the same executions. Intersect the intervals and apply ReLU. Now we can pass zero through five to the next layer. The smaller range is justified by the second assertion. Python has to pass those very endpoints at the same scale for the argument to continue.

**Short version.** Intersect [−3,8] with the checked [−1,5], then apply ReLU to pass [0,5].

**Likely question and qualification.** Why is [0,8] insufficient? It is safe as a loose contract but may make the output query harder.

### 15. Block-Wise Verification of Hidden Layers

**Purpose and prerequisite.** Explain row grouping. Know a ten-row partition at each β.

**Visual and transition.** Read the row groups as alternate verification schedules; each group uses all input coordinates. Slide 16 opens one hidden check.

**Speak · 57 s · finish 10:55.** Take one row at a time. With five neurons per block, two queries cover the ten neurons. With two per block we issue five queries. At one per block there are ten. Every group uses the full same input box and the same selected layer format, and together the groups cover each output once. Conjoining their conclusions gives the original layer obligation. We have changed how much verification work goes into a single call. All ten neurons are still computed in the deployed network. A block has to read the same incoming features as the full layer. Cutting down that assumption as well would change the logical problem.

**Short version.** Ten neurons become two, five or ten groups at β=5,2,1. The layer format stays fixed.

**Likely question and qualification.** Do blocks depend on one another? Dense output rows in one layer share inputs and have no within-layer activation dependencies.

### 16. Hidden-Layer and Output Verification Obligations

**Purpose and prerequisite.** Contrast hidden and output obligations. Know the endpoint lemma and shared vector.

**Visual and transition.** Left side uses fixed sign-aware extrema. Right side compares two logits on one symbolic vector, with only proven cut assumptions. Move from the proof to the test suite.

**Speak · 48 s · finish 11:43.** There are two different checks on this slide. For a hidden neuron, the sign of each weight tells us which input endpoint minimizes its contribution. Reverse those choices for the maximum. Rounding and clipping preserve their order, so checking both results bounds the whole box for that row. At the output we do something different. We choose one symbolic hidden vector and evaluate both logits on it. The target must strictly beat the rival. If we restrict that vector by a relation, an earlier exact-prefix check must have justified the relation.

**Short version.** Hidden bounds use checked endpoints plus monotonicity. The output proof checks strict margins on shared symbolic vectors.

**Likely question and qualification.** What part happens outside ESBMC? The endpoint lemma, Python composition and correspondence argument.

### 17. Experimental Setup

**Purpose and prerequisite.** Specify the experimental unit. Know each dataset’s center/radius selection.

**Visual and transition.** Five architectures and 16 model/sample centers produce 26 regions. Explain limits and actual dataset-specific solvers. These give the denominator for slide 18.

**Speak · 45 s · finish 12:28.** We evaluated five dense ReLU networks. Iris contributes ten distinct centers. Seeds varies the radius at one center. The narrower MNIST networks vary the radius around the same digit; the wider primary model uses three digits. In total that is sixteen model/sample centers and twenty-six configured regions. The main setting groups two neurons per block, with three hundred seconds and twenty GiB per solver query. We used ESBMC 7.11.0. The saved commands select Z3 for MNIST and Bitwuzla for Iris and Seeds, all in bit-vector mode.

**Short version.** Five dense networks, 16 model/sample centers, 26 regions, β=2 and 300 seconds per query.

**Likely question and qualification.** Are those 26 independent samples? Several radii reuse a center and model.

### 18. Encoded-Domain Verification Results

**Purpose and prerequisite.** Report the proof outcome. Know all status fields.

**Visual and transition.** Read 10+3+13, then state the raw partial status, skipped check and disabled E2E mode. Move from success count to cost.

**Speak · 43 s · finish 13:11.** Ten Iris, three Seeds and thirteen MNIST cases passed the encoded contract checks. For each selected candidate, the composed obligations establish a strict target win throughout its assumed integer box. Every raw run, however, has partial overall status. The separate formal no-saturation check was skipped. The margin argument includes saturating behavior, and the run used layer checks with end-to-end fallback disabled. This is a component result with a specific domain. The one-in-ten result in the paper refers to an earlier, stricter campaign.

**Short version.** All 26 passed the encoded contract component. All 26 retained a partial overall status.

**Likely question and qualification.** Why did the pipeline say partial? Its formal no-saturation requirement was unfulfilled.

### 19. Impact of Block Size on Verification Cost

**Purpose and prerequisite.** Explain Table 4 with one matched comparison. Know hidden RSS versus pipeline costs.

**Visual and transition.** Group β=1,2,5 separately from full-layer and one-block controls. Point from 68.5 to 2.6 s and 610 to 190 MiB, then count calls. Compare widths next.

**Speak · 56 s · finish 14:07.** Start with the bottom three rows. They use the same image, radius and three-hundred-second query limit. Moving from five neurons per block to one reduced the largest hidden query from 68.5 to 2.6 seconds. Its sampled memory fell from 610 to 190 MiB. We paid for more solver starts: fourteen calls became twenty-two. The two full-width controls also completed. They came from separate escalation runs with larger limits, so their wall times give context rather than a controlled speedup. Also distinguish the time spent on the largest hidden query from the pipeline time printed alongside it. They need not have the same trend on every network.

**Short version.** For β=5 to 1, the largest hidden query got cheaper and calls rose from 14 to 22.

**Likely question and qualification.** Is 529/100.8 a controlled speedup? The controls came from different campaigns and budgets.

### 20. Block-Size Trend at Hidden Widths 10, 25 and 100

**Purpose and prerequisite.** Read Fig. 2. Know its axes and single-run sampling.

**Visual and transition.** Left is maximum hidden-query time on a log scale; right is sampled hidden-query memory. The next table returns to whole models.

**Speak · 35 s · finish 14:42.** The left panel shows the largest hidden-query time, on a log scale. The right shows the memory sampled during those queries. Follow each width from one neuron per block up to five. Widths ten, twenty-five and one hundred all show smaller individual queries with smaller blocks. Each point is one run. We have evidence about that workload, with those bounds, rather than a general scaling law.

**Short version.** At widths 10, 25 and 100, smaller blocks reduced the largest hidden query in these runs.

**Likely question and qualification.** Does that prove scaling to arbitrary networks? Only these dense networks and operating points were observed.

### 21. Accuracy and Nominal Storage Reduction

**Purpose and prerequisite.** Separate deployment quality, logical size and verification time.

**Visual and transition.** Read one row across, locate Q ranges and runtime quartiles, then the separate width-100 line. Prepare comparison with other tools.

**Speak · 46 s · finish 15:28.** Read the Iris row across. The three layers choose different widths, average C test accuracy is eighty-nine percent, and the median synthesis and verification time is about eight seconds. On the two-hidden-layer MNIST model the median is about forty-six minutes. Weighting widths by parameter count gives nominal packed savings between 59.6 and 78.4 percent across the five models. Our arrays actually store 64-bit integers. We did compare full test-split logits with the Python integer reference and found exact agreement. The width-one-hundred result is a separate single case.

**Short version.** Mean C accuracy was 89.00–91.31%; selected widths imply 59.6–78.4% nominal packing savings.

**Likely question and qualification.** Are these actual flash savings? The emitted arrays use 64-bit containers.

### 22. Comparison with Quadapter and CEG4N

**Purpose and prerequisite.** Compare native objectives rather than ranking tools.

**Visual and transition.** Read one corresponding Table 3 case across all three columns. Specify the timeouts and differences in object, search and budget. Then ask exactly what our result covers.

**Speak · 42 s · finish 16:10.** These four rows match case labels across tools. In roughly seven to eight seconds Quadapter established its native preimage property. Our generated C contract checks completed in 117 to 1,702 seconds. CEG4N asked whether the two networks agreed on top one and timed out at about twenty minutes. The objectives, searches and budgets differ, and we did not independently establish tensor identity across the Keras and ONNX exports. I would use this table to explain which question each tool answered.

**Short version.** Four matching case labels gave four encoded-contract successes, four native preimage certificates and four equivalence timeouts.

**Likely question and qualification.** Did you establish Keras and ONNX tensor identity? The export did not independently establish parity.

### 23. Scope of the Encoded-Domain Guarantee

**Purpose and prerequisite.** Draw the boundary of the theorem. Know the direction of the subset sign.

**Visual and transition.** The dashed link maps the real box through q into the assumed integer box. Its inclusion is the premise needed for transfer. Make it the first future-work item.

**Speak · 42 s · finish 16:52.** The left-hand box contains real inputs around the reference point. The encoder turns each one into an integer vector. On the right is the set the first harness assumes. If every encoded point lands inside that box, we can substitute it into the integer theorem. That inclusion needs evidence of its own. In particular, rounding a real endpoint to single precision before encoding can move it across a half tie. This is why our headline result names the encoded domain.

**Short version.** The missing bridge is q(B)⊆A¹ for the actual encoder.

**Likely question and qualification.** Is this hypothetical? A prior toy diagnostic omitted code zero at a float32 rounding boundary.

### 24. Limitations and Future Work

**Purpose and prerequisite.** Name the limits in priority order. Know which evidence could resolve each.

**Visual and transition.** The five paired rows connect coverage, trust, scalability, cuts and measurements to follow-up work. Explain which result motivates cut selection.

**Speak · 47 s · finish 17:39.** The first priority is to check that encoder inclusion for each region. The second is to make the chain easier to audit, including intermediate arithmetic bounds and the correspondence with the generated backend. For scalability we would look at larger networks and how to choose block sizes. For cuts there is a concrete reason to be selective: validating them took 82.3 percent of recorded ESBMC time without adding a successful region in the ablation. Repeated controlled timings and measurements on an actual packed deployment would answer different open questions.

**Short version.** First certify encoder coverage, then strengthen checkability and evaluate larger, repeated and deployed cases.

**Likely question and qualification.** Was cut validation always productive? It consumed 82.3% of recorded solver time with no additional certified cases here.

### 25. Conclusions

**Purpose and prerequisite.** Conclude with the object, evidence and bounds. Know the four distinct claims.

**Visual and transition.** Point once to the integration, once to the numerator, then summarize block cost and nominal packing. Leave the last seconds for questions.

**Speak · 44 s · finish 18:23.** We used preimage-guided synthesis to choose formats and compositional C checks to establish strict class margins on twenty-six configured integer domains. Smaller blocks reduced individual hidden-query cost on the reported MNIST cases. The selected formats also offer a quantifiable packing opportunity. The domain, the cost metric and the storage assumption are part of those conclusions. For a deployment claim about raw sensor values, the next piece of evidence is the map from those values into the first checked box.

**Short version.** We connected property-directed precision selection to compositional C verification and measured it on 26 encoded cases.

**Likely question and qualification.** What is the most defensible novelty? The interface between synthesis and checked integer semantics.

### 26. Thank you. Questions?

**Purpose and prerequisite.** Close and open the floor. Know where the proof and evidence backups begin.

**Visual and transition.** The title and credits remain visible. Pause after the invitation, then select a backup by question.

**Speak · 7 s · finish 18:30.** Thank you to my coauthors and our institutions. I’m happy to take questions.

**Short version.** Thank you. I’m happy to take questions.

**Likely question and qualification.** Which slide first for a proof challenge? Use 30 for the code, 31 for blocks or 32 for output margins.

<a id="backups"></a>
## Backup slides · when to open each one

| V15 slide | When and what it answers | First sentence to say | Accuracy check |
|---|---|---|---|
| 27 · Mathematical notation | Someone asks what carries scale or what a hat means. | “A hat marks a code in the integer computation; the format tells us how to interpret it.” | I excludes sign. Interpret P as intended sufficient real region/proposal, with the §4 caveat. |
| 28 · Algorithm 1, from source to logits | Someone asks which tool proves which property. | “Read this as a sequence of gates followed by obligations.” | CBC proposes, Python chains, ESBMC checks. The last step covers every unresolved rival; input coverage is additional. |
| 29 · Derived implementation-error budget | Units, clipping, deflation or Eq. 11. | “Every term in delta is in output codes, so first scale the real preimage.” | Correct outward bounds and cancellation. The half-ULP argument needs representable parameters and a compatible reference transition. |
| 30 · A generated block harness | Someone doubts the universal hidden bounds. | “There is no arbitrary hidden input in this loop; each weight selects its extremal endpoint.” | Simplified excerpt; full tightening includes a second enclosure. Treat the unwinding description as reported settings. |
| 31 · Why block-wise verification is sound | A question about splitting the network. | “Each side quantifies over exactly the same box.” | Eq. 13 is valid with full row coverage, common format and fixed semantics. |
| 32 · Output-layer verification obligations | Interval ranges overlap, ties, cuts or marginals. | “Both logits have to use the same hidden vector.” | Eq. 16 is sufficient if its bounds/allowances are well defined. The tightened evaluation used explicit rival queries. |
| 33 · Benchmarks, formats and runtimes | Request for a model-specific width, denominator or quartile. | “Read the columns across one architecture; they aggregate its region-specific formats.” | Matches M Table 2, including single exploratory MNIST 100 outside 26. |
| 34 · Block-size controls | Request for β=0, β=10, memory definition or per-call limits. | “The first three rows share a 300-second limit; the two controls required different budgets.” | Matches M Table 4; max hidden query and hidden RSS differ from pipeline wall and all-stage peak. |
| 35 · Relational cut ablation | Are cuts useful and what cost dominates? | “With cuts disabled, the same 26 matched regions passed with identical formats.” | 82.3% refers to recorded ESBMC time in the completed matrix. Six pairs differ in revision. |
| 36 · Quadapter and CEG4N | What a native “verified” means for another tool. | “The three cells in a row answer three different formal questions.” | Corresponding case labels and radii; avoid asserting tensor identity or relative superiority. |
| 37 · The initial robustness evaluation | Why does the paper also give 1/10? | “That is the earlier deployed-transfer criterion on ten MNIST cases.” | Nine inconclusive. It is not the complement or a subset count to subtract from 26. |
| 38 · References | Asked about the closest synthesis or implementation work. | “Zhang et al. is the synthesis ancestor and Song et al. is direct prior art for checking C.” | Bibliography uses manuscript numbering; a citation does not transfer the cited tool's guarantees to this implementation. |
| 39 · References (continued) | Asked about fixed-point SMT or classical BMC. | “Reference 2 addresses a fixed-point theory; our implementation encodes concrete integer operations.” | Background references [1–5,9,10] support distinct methods. |
| 40 · References (continued) | Asked about quantization or SMT for ReLU networks. | “These papers give the arithmetic and neural-verification context.” | [11–16] cover distinct compression/training/verifier techniques; no claim of having used every technique. |
| 41 · References (continued) | Asked about CBC, repair or older verification work. | “Reference 25 is repair, which intervenes on a different object from our format search.” | [22] is a CBC binding reference, not evidence that the Python implementation called an R binding. Application citations on this page contribute no experimental evidence for PreQ-BMC. |

<a id="questions"></a>
## Ranked technical question bank

Rank is defense priority, considering relevance, likelihood and consequence of an imprecise answer. High risk means an overstatement could change the scientific claim. For a 15–25 second response use **Short answer**. For a 45–90 second response give that opening and continue with **Technical answer**. Each continuation supplies the argument or a concrete diagnostic a specialist can inspect. The timings are practice targets, not measured recordings.

<a id="q1"></a>
### Q01. What exactly passed in 26 out of 26 cases?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Experimental reviewer: the denominator is easy to inflate.

**Short answer.** Each of the 26 configured regions had a selected format with completed encoded-domain contracts and strict output checks. They represent five models and sixteen model/sample centers. The overall pipeline status was partial for every case.

**Technical answer.** Take one region, fix its weights, selected layer formats, assumed first integer box and target. Every encoded input admitted by that box is covered by the compositional argument. Now repeat that statement for the 26 saved configurations. It does not acquire a sampling distribution because some regions share a center, and it does not acquire a real-input domain because a run finished.

**Supporting evidence.** M Table 2; R per_run.csv, encoded_contract_evidence; S18.

**Likely follow-up.** Do the raw summaries actually say VERIFIED?

**What not to say.** “We certified 26 independently sampled real neighborhoods.”

<a id="q2"></a>
### Q02. How do two deterministic endpoints prove a result for all hidden inputs?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Formal methods: the quantifier is absent from the C loop.

**Short answer.** For each fixed row, the sign of each weight tells us which endpoint minimizes its contribution. Summing those choices gives an attained box extremum. The rest of the transition preserves order, so each checked pair bounds the row throughout the box.

**Technical answer.** For w=(3,−2), the minimum needs the low first coordinate and the high second. Using both lows misses it. A different row can select a different corner, so the resulting box need not be jointly reachable. ESBMC checks that those two computed C values satisfy the row assertions; mathematical monotonicity and representability extend the assertion to all inputs. Missing either argument would weaken the guarantee.

**Supporting evidence.** M §§4.4–4.5; C lines 157–185; S30.

**Likely follow-up.** What if addition wraps before clipping?

**What not to say.** “ESBMC made each hidden input symbolic.”

<a id="q3"></a>
### Q03. Can every real input in the advertised ball actually reach your proof domain?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Dependability: a domain conversion can delete a real execution.

**Short answer.** The needed result is that encoding every input in the requested region lands in the first assumed box. That inclusion was not independently certified for the 26 cases. An existing boundary diagnostic shows the general construction can omit a code.

**Technical answer.** At F=3 the real lower endpoint 0.06249999999900002 rounds to code zero. Converting the endpoint to float32 first yields exactly 0.0625, a half tie that rounds away to one. The proof starting at one can be sound while code zero changes the toy network's classification. The meaningful repair is to specify the deployed input type and normalization and to validate conservative encoded bounds under exactly those semantics.

**Supporting evidence.** A §3.5; H pipeline.py:1190; S23.

**Likely follow-up.** Did this refute any of the actual 26?

**What not to say.** “The encoder is monotone, so coverage follows automatically.”

<a id="q4"></a>
### Q04. What is original if Quadapter already synthesizes formats from preimages?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Quadapter specialist: attribution and overlap.

**Short answer.** We inherit the backward preimage idea and source-guided search. The contribution is a way of accepting a candidate using compositional obligations for explicit fixed-point C arithmetic and of reducing hidden-query size while preserving a shared layer format.

**Technical answer.** The hard interface is the passage from real bounds to integer codes. The generated operations specify where rounding, bias and saturation occur. Hidden endpoints, a separate composition step, and a shared-vector check at the logits together give the result its particular semantics. QNNVerifier is prior art for C checking too. The originality claim is the integrated methodology and its measured behavior, not a new MILP primitive or solver.

**Supporting evidence.** M Table 1, Fig. 1; P; S11–16.

**Likely follow-up.** Could a direct implementation verifier produce the same property?

**What not to say.** “We invented preimages or bit-precise neural verification.”

<a id="q5"></a>
### Q05. Why does the pipeline itself say PARTIAL_VERIFIED?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Experimental reviewer: raw status appears to contradict the headline.

**Short answer.** The contract component passed, while the campaign's separate formal no-saturation obligation was skipped with quality refinement disabled. We report the successful component explicitly and keep the partial top-level status visible.

**Technical answer.** Clamping has defined behavior in the verified transition. A program can clip an activation and still classify every point in its assumed box correctly. Thus the missing property does not logically negate the clamped margin theorem. Conversely, a successful clamped margin cannot establish that clipping never happened. The original matrix configuration required the extra check for its strongest label, which is precisely why counting top-level VERIFIED would answer another question.

**Supporting evidence.** R raw_final_status, contract_status, no_saturation_status; historical matrix defaults; S18.

**Likely follow-up.** Why do some raw fields say deployed-transfer?

**What not to say.** “Partial is just another spelling of fully verified.”

<a id="q6"></a>
### Q06. How is the next layer allowed to assume the smaller box?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Formal methods: tightening might discard a counterexample.

**Short answer.** Every actual pre-activation must lie in the original contract and in a separately checked affine enclosure. Their intersection still contains every actual value. Applying ReLU gives the hidden outputs the successor may safely assume.

**Technical answer.** On slide 14 ordinary propagation gives [0,8]. A second checked enclosure [−1,5] intersects the original [−3,8]. The propagated interval becomes [0,5]. Python stores integer endpoints with the fractional width and passes them forward. A record comparing the assigned box to itself is bookkeeping. Its force comes from the earlier C assertions and the argument that the generated successor consumes the same scales and values.

**Supporting evidence.** M Eqs. 7–8; H:2821–2989; S14.

**Likely follow-up.** Who checks Python did the wiring correctly?

**What not to say.** “The Python chaining flag independently proves the handoff.”

<a id="q7"></a>
### Q07. What does the implementation-error budget actually buy you?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Numerical analyst: deflation appears to cancel.

**Short answer.** It can reject a candidate whose scaled target is too narrow to accommodate a conservative numerical allowance. For a nonempty target, the endpoint assertion adds that allowance back, so it checks the outward integer interval selected for that candidate.

**Technical answer.** At scale eight a real proposal [0.1,1.2] becomes [0,10]. A budget of three produces [3,7], and the accepted endpoints return to [0,10]. That cancellation is exact in integer units. The budget affects selection, possible downstream choices and proposed relaxations. The C result follows from checking the resulting transitions and margins, not from a free-standing bound on numerical equivalence.

**Supporting evidence.** M Eqs. 9–12; H:2397,2490; S29.

**Likely follow-up.** Could you prove containment in the real interval instead?

**What not to say.** “The C assertion proves membership in the deflated target.”

<a id="q8"></a>
### Q08. Why can the __int128 accumulator be trusted?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Arithmetic specialist: signed overflow breaks monotonicity.

**Short answer.** It is a finite type. The core benchmark MACs have substantial range headroom from their reported widths and fan-in, and later revisions check intermediate ranges. The general argument still needs bounds on every operation, including in the rounding helper.

**Technical answer.** Check each product and each partial sum before cancellation, the magnitude of the most negative value, the addition of half the positive denominator, and bias before the clamp. The paper profiles are not full signed-overflow verification profiles. The clean hash named in two primary rows predates the explicit guards, while the frozen report fields indicate a later safety check. We need the executed worktree to resolve that discrepancy. Small dimensions support a numerical bound for selected core layers, but that is different from a universal safety proof of every emitted expression and every tested candidate.

**Supporting evidence.** H arith_kernel.py; invariants.py; e7b1aa86 vs 0e63f4e6; audit arithmetic bound.

**Likely follow-up.** What about products in a cut constraint?

**What not to say.** “Widening makes overflow impossible.”

<a id="q9"></a>
### Q09. Why not just run ESBMC on the entire quantized program?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** ESBMC developer: extra machinery might be unnecessary.

**Short answer.** For one fixed candidate, a direct full-network query is a reasonable alternative. Here we also search for formats, and compositional obligations let us reuse a verified interface and reduce the size of the hardest hidden queries.

**Technical answer.** A direct run must represent a complete prefix at once, but it can retain correlations that a Cartesian interface loses. In our path the hidden endpoint transformation is cheap structurally and the final query only needs the last hidden box and any validated relations. The β=0 baseline still checks a whole hidden layer. It is not a full-network baseline, so Table 4 cannot show superiority over direct end-to-end ESBMC.

**Supporting evidence.** M §§4.4–4.7, Table 4; S15,19.

**Likely follow-up.** Which comparison would isolate that trade-off?

**What not to say.** “We measured direct full-network verification and beat it.”

<a id="q10"></a>
### Q10. What exactly did ESBMC prove for the final layer?

**Likelihood** High · **Technical risk** High

**Why they might ask.** SMT researcher: independent extreme logits can be misleading.

**Short answer.** It checked strict target dominance against each rival on a common symbolic activation vector in the assumed last hidden box, restricted only by validated cuts. On the tightened evaluation path the analytic-only shortcut was disabled.

**Technical answer.** For scores h+1 and h on [0,3], comparing the minimum target with the maximum rival would fail, yet the difference at the same h is always one. The generated competitor query preserves that identity of inputs and models the fixed-point operations in both rows. Once the predecessor induction establishes inclusion in the queried domain, all rival proofs give one strictly winning target. A tie correctly prevents discharge.

**Supporting evidence.** M Eqs. 16–17; R output_margin_competitor; S32.

**Likely follow-up.** Can you turn a failing hidden vector into an original input?

**What not to say.** “All class intervals were disjoint.”

<a id="q11"></a>
### Q11. Why are both DeepPoly and MILP needed if ESBMC checks the candidate?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Neural verifier: distinguish search prerequisites from proof premises.

**Short answer.** They make this a source-guided synthesis procedure. DeepPoly supplies a source screen and forward bounds. The backward MILP uses them to construct intermediate proposals. ESBMC checks whether the selected integer candidate satisfies the required obligations.

**Technical answer.** A direct verifier could be handed fixed formats without either front-end component. Here removing the front end would remove the particular search strategy in Algorithm 1. An imprecise front end can stop a safe case early or suggest a poor target. With tightening and explicit final margins, the integer guarantee does not rely on accepting CBC's claims about the real suffix as proof of integer dominance.

**Supporting evidence.** M Algorithm 1, §§4.2–4.4; H:935,1295; S12.

**Likely follow-up.** Does source ineligibility mean a robustness violation?

**What not to say.** “The three tools independently prove the same property.”

<a id="q12"></a>
### Q12. Why use an outward-rounded preimage if some extra codes are unsafe in real units?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Formal methods: direction of set inclusion matters.

**Short answer.** Outward rounding yields an integer enclosure for generating a contract. It can include points whose decoded values are outside the real interval. That is acceptable only because the integer chain and its final output are verified separately.

**Technical answer.** Floor for the lower endpoint and ceil for the upper endpoint preserve coverage of the scaled real set. For membership in a safe set one would instead need an inner lattice approximation, or a proof that those extra points are safe. For example at scale one an outward image of [0.1,0.9] is [0,1], and neither decoded endpoint belongs to the original interval. This is a genuine logical distinction, even with an exact solver.

**Supporting evidence.** M Eqs. 11–12; H:2322; S29.

**Likely follow-up.** Does Eq. 11 need correction in the paper?

**What not to say.** “Outward rounding is conservative for every purpose.”

<a id="q13"></a>
### Q13. Did you verify the actual compiled executable?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Embedded specialist: deployment semantics can drift.

**Short answer.** The formal evidence is about generated C obligations and their composition. The exported C and the harnesses share arithmetic helpers. We compared compiled integer logits with a Python reference on the full test splits, which is finite evidence of agreement.

**Technical answer.** A template can still use the wrong row, predecessor scale or activation even when its rounding helper is identical. Moreover the comparison harness supplies both implementations with inputs encoded by the same Python preprocessing. A stronger executable claim would require a verified link from the harness transitions to the export, and a justified source-to-binary/compiler and hardware model. Separate these from the logit comparison actually performed.

**Supporting evidence.** H c_qnn_generator.py, c_templates.py; R python_c_exact; S9,21.

**Likely follow-up.** What exactly was compared on the test split?

**What not to say.** “The compiler and board were formally verified.”

<a id="q14"></a>
### Q14. Why was the earlier result one in ten, and the later result twenty-six in twenty-six?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Reviewer: apparent change of success criterion.

**Short answer.** Those are different campaigns, revisions and criteria. One of ten earlier MNIST cases met that campaign's deployed-transfer criterion. The later suite counts completed encoded-domain contract obligations and includes tabular models and repeated radii.

**Technical answer.** The nine historical inconclusive cases are not nine classification failures. The later numerator answers whether each selected region's hidden and output chain completed over its assumed box. It does not retrospectively discharge the earlier missing obligations or add an encoder-coverage proof. To measure improvement one would need the same cases, target criterion, budgets and reported fields on both revisions.

**Supporting evidence.** M §5.3; S18,37; R per_run.csv.

**Likely follow-up.** Did tightening alone account for the difference?

**What not to say.** “Our deployment certification rate improved by ninety percentage points.”

<a id="q15"></a>
### Q15. How informative is a quarter-pixel MNIST perturbation?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Experimental reviewer: a tiny box might contain only the center.

**Short answer.** It depends on the input model and selected first-layer scale. A uint8-only sensor cannot change an integer pixel by a quarter unit. The continuous raw box used in this analysis can cross the deployed quantizer's boundaries.

**Technical answer.** For the final MNIST 10 sample 3 candidate, F=8 and the reconstructed .25-radius box varies in 34 of 784 coordinates. The MNIST 25 cases vary in 19, 34 or 109. Other radii can span all coordinates. Those counts describe possible code changes, not semantic image diversity. One should disclose both raw epsilon and the actual integer variation, and specify the type of deployment input before interpreting either.

**Supporting evidence.** M §5.1; R per_run.csv, Q/F; reconstructed table under RQ1; S8,17.

**Likely follow-up.** Were these counts archived directly in the main table?

**What not to say.** “Fractional raw pixels always make the theorem trivial.”

<a id="q16"></a>
### Q16. How fair is the block-size comparison?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Performance reviewer: unequal budgets and revisions.

**Short answer.** The β=1,2,5 comparison on one fixed MNIST case shares a 300-second query budget. The full-layer and one-block controls came from separate runs with larger budgets. They provide descriptive context, not a controlled speedup estimate.

**Technical answer.** Look at the column being claimed. The maximum hidden query fell from 68.5 to 2.6 seconds for β=5 to β=1, and its sampled memory fell from 610 to 190 MiB. Calls rose from fourteen to twenty-two. A timeout escalation enables completion of controls, but a different revision or elapsed limit is a confound. Single measurements also leave runtime variance unknown.

**Supporting evidence.** M Table 4, Fig. 2; R figure_block_cost.csv; S19,34.

**Likely follow-up.** Did you repeat each point with the same binary?

**What not to say.** “The whole system has a measured fivefold general speedup.”

<a id="q17"></a>
### Q17. What does the storage percentage measure if weights are int64_t?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Embedded systems: logical packing may never be realized.

**Short answer.** It is the estimated reduction in parameter bits if each layer's weights and biases were packed at its selected width, relative to storing each in 32 bits. It does not measure the footprint of this executable or device RAM.

**Technical answer.** Weight the width by the number of parameters in each layer, sum, divide by 32 times total parameter count, and subtract from one. That gives 59.6–78.4 percent on the main models. Packed deployment also needs indexing, alignment, unpacking and scratch storage. The emitted backend instead uses wide containers and widened accumulators. Its storage, latency and power would have to be measured separately.

**Supporting evidence.** M §5.3; R table_main.tex; S21.

**Likely follow-up.** Did you measure flash savings or energy?

**What not to say.** “Inference used 78.4% less RAM.”

<a id="q18"></a>
### Q18. Why did validating cuts consume so much time without adding certificates?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** SMT researcher: overhead versus precision.

**Short answer.** On the 26 matched pairs, the cuts-off setting already verified the same regions with the same formats. Validation involved exact-prefix bit-vector queries and many hit the timeout. That explains the recorded work, though it does not identify every cause of elapsed-time variation.

**Technical answer.** There were 308 attempts in the completed matrix, with 208 timeouts and 100 successes. Summed validation time consumed 82.3 percent of recorded ESBMC time. This denominator excludes ordinary Python, preimage search and other pipeline work. A relation can be sound and still be unnecessary to discharge the final margin. Six pairs also differ in source revision, so treat differences in runtime as observations rather than isolated causal effects.

**Supporting evidence.** M §5.3; R query_stages.csv, paired_cuts.csv; S35.

**Likely follow-up.** Would a geometry-based cut policy help?

**What not to say.** “Cuts are always ineffective or caused exactly 82.3% of pipeline wall time.”

<a id="q19"></a>
### Q19. How do you validate a relation before assuming it?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Formal methods: an unproved lemma could hide a real error.

**Short answer.** A separate generated harness starts with a symbolic original integer input in the selected first box, executes the fixed prefix and checks the proposed inequality. Only a successful validation permits that relation in the downstream assumption.

**Technical answer.** For a relation L≤d·h≤U, the candidate constants must be expressed at the scale of the integer direction times the hidden activation. The prefix must use the same format sequence and weights as the output query. If validation times out, dropping the cut enlarges the downstream domain and preserves conservativeness. Assuming a guessed relation without this step would reverse the burden of proof.

**Supporting evidence.** M Eqs. 14–15; H:3246,3302,3520ff; S32,35.

**Likely follow-up.** Was every candidate relation verified?

**What not to say.** “CBC's numerical optimum is sufficient to add an assumption.”

<a id="q20"></a>
### Q20. How do you know the proof is not vacuous?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Formal methods: inconsistent assumptions imply everything.

**Short answer.** We need nonempty ordered bounds, successful required assertions and consistent wiring. The symbolic feasibility sentinels deliberately assert false under their assumptions. An expected failure shows that the instrumented query admits a path.

**Technical answer.** Across the matrix there were 777 expected-failure sentinels. Count them separately from property failures. A sentinel demonstrates existence of a valuation in its own assumed domain; it cannot prove that every real input is encoded inside that domain or that each abstract hidden vector is reachable. The mathematical induction, cut validation, range checks and correspondence to the selected network still do essential work.

**Supporting evidence.** R query_stages.csv; H _record_hidden_chaining_check; S14,16.

**Likely follow-up.** Could a nonempty but incorrect box still pass?

**What not to say.** “The sentinel independently proves the entire network.”

<a id="q21"></a>
### Q21. Is ReLU itself formally verified?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Program verifier: hidden contracts speak about pre-activations.

**Short answer.** The usual hidden endpoint contract is on the clamped pre-activation. Python applies the monotone ReLU interval transformer during composition. The theorem needs correspondence with the deployed ReLU, and the exact-prefix harnesses model ReLU when they execute it.

**Technical answer.** For any z between l and u, max(0,z) lies between max(0,l) and max(0,u). This is a direct scalar proof; there is no need to model every point to establish it. In the archived local harness activation kind zero expressly leaves pre-activation untouched. Confusing that assertion with a universal verification of all possible generated activation implementations would overstate what this path did.

**Supporting evidence.** M Eq. 8; C lines 9,180–182; H:2850ff; S14,30.

**Likely follow-up.** Does the same transformer work for an arbitrary activation?

**What not to say.** “Every ReLU instruction in the complete binary was separately verified.”

<a id="q22"></a>
### Q22. Do you establish float-to-fixed equivalence?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Neural verifier: preserve a class versus preserve two functions.

**Short answer.** We check strict dominance of a designated target on an integer box. With valid source robustness and encoder coverage this also preserves that local source decision. It does not establish equality of all output scores or agreement over the whole input space.

**Technical answer.** Two classifiers can give different scores yet choose the same winner. Conversely, top-one equivalence can hold throughout a region where both classifiers change their winner together. Those are different formal predicates. Accuracy is different again: two classifiers can misclassify different examples with the same percentage. State the target, quantifier, domain and output comparison before comparing our outcome to an equivalence tool.

**Supporting evidence.** M Eqs. 4,17; Table 3; S8,22.

**Likely follow-up.** Does local decision preservation imply ground-truth correctness?

**What not to say.** “The entire quantized network is equivalent to its floating-point source.”

<a id="q23"></a>
### Q23. Why does SAT sometimes mean only an inconclusive network result?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Solver expert: SAT has a precise witness semantics.

**Short answer.** SAT refutes the assertion for the supplied harness, assuming a genuine property failure rather than an unwind failure. A witness in the abstract hidden box need not correspond to any original network input. Reachability determines whether it refutes the network.

**Technical answer.** If two neurons always copy one another then (0,1) can still satisfy their separate interval bounds. An output tie there is a genuine violation of the abstract margin obligation. To claim a concrete network violation, find an original encoded input reaching a violating output and replay it in the same fixed candidate. A hidden corner alone is enough to reject that contract without making a network-level falsification claim.

**Supporting evidence.** M §4.8; A §4; S10,32.

**Likely follow-up.** Does a counterexample at a hidden endpoint always occur in some image?

**What not to say.** “A solver witness is automatically a misclassified image.”

<a id="q24"></a>
### Q24. What happens if a solver times out?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Solver researcher: unknown outcomes must not disappear.

**Short answer.** A required unresolved obligation cannot certify that candidate. Search may try another candidate, or the case can remain inconclusive. An optional cut is different: it can be omitted if the downstream property still passes without it.

**Technical answer.** This distinction explains how successful final runs can contain timed-out calls. A failed optional strengthening removes a possible aid; it does not leave an unproved assumption in the formula. A timed-out final rival margin, by contrast, cannot count as a proof for that candidate. None of these timeout cases is evidence that the solver found a true robustness violation.

**Supporting evidence.** M §§4.8–4.9; R per_query.csv; S10,28.

**Likely follow-up.** How many cut queries timed out?

**What not to say.** “Timeout means unsafe.”

<a id="q25"></a>
### Q25. Why does splitting into blocks preserve soundness?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Formal methods: per-block verification might solve an easier problem.

**Short answer.** We split a conjunction over output rows. Every block must pass for the same candidate and the same complete input assumption. Grouping all the row conclusions gives back the original hidden-layer contract.

**Technical answer.** Universality distributes over conjunction. If for every allowed input rows one through five satisfy their bounds and for every allowed input rows six through ten do likewise, all ten satisfy them for each allowed input. A block-specific smaller input domain would invalidate this argument. So would dropping the remainder when the width is not divisible by β or silently assigning formats per block.

**Supporting evidence.** M Eq. 13; H _hidden_block_ranges; S31.

**Likely follow-up.** What if a final block has only one neuron?

**What not to say.** “We prune neurons or partition the inputs.”

<a id="q26"></a>
### Q26. Why are there more calls at smaller β if it is easier?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Performance reviewer: aggregate and per-call costs may diverge.

**Short answer.** Smaller blocks repeat the solver front end for more row groups. They can reduce the largest formula and its memory demand while increasing invocation overhead. Which effect dominates depends on the network and on other stages.

**Technical answer.** For ten rows there are ten hidden blocks at β=1 but two at β=5 for a single pass. The recorded total counts are 22 and 14 because they include competitors, sentinels and other work, not just hidden blocks. The largest hidden query is the right metric for the decomposition mechanism. Pipeline wall time is the metric for overall cost, and neither dominates universally.

**Supporting evidence.** M Fig. 2, Table 4; R calls; S15,19.

**Likely follow-up.** Could a small tabular model become slower?

**What not to say.** “Fewer neurons per call means fewer total calls.”

<a id="q27"></a>
### Q27. Are the chosen bit-widths optimal?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Optimization reviewer: the word synthesis suggests minimization.

**Short answer.** The algorithm finds a feasible shared format per layer through an ordered, bounded search and verification. It does not give a proof of globally minimal storage or even minimal true safe precision at each layer.

**Technical answer.** Fractional widths are attempted from a configured lower bound, with backtracking and possible witness filters. Integer widths come from the layer's range logic. Rejection of a candidate can mean an empty sufficient target, an unreachable abstract witness or a timeout, none of which proves that no real implementation at that width can satisfy the network property. Minimality would require a cost objective and justified exclusion of all cheaper alternatives.

**Supporting evidence.** H:1643ff; historical matrix bit_lb,bit_ub; S13,33.

**Likely follow-up.** Does first verified at least imply locally minimal?

**What not to say.** “These are the minimum possible bit-widths.”

<a id="q28"></a>
### Q28. Where does the last term of the error budget come from?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Numerical analyst: units and cancellation determine validity.

**Short answer.** An inherited error measured in input codes must be divided by the input scale to become a real deviation. Multiply by absolute real weights, sum, then multiply by the output scale and round upward to bound output codes.

**Technical answer.** Using rounded integer weights alone can underestimate amplification when a small coefficient rounds toward zero. The implementation uses the stored real coefficient through an exact rational conversion for this term where available. For S_in=4, S_out=8, a coefficient of magnitude one half and one inherited input code, the contribution is exactly one output code. Summing signed weights could hide positive errors by cancellation.

**Supporting evidence.** M Eqs. 9–10; H _derived_error_budget_components_int; S29.

**Likely follow-up.** What if a weight saturates when it is quantized?

**What not to say.** “All weights round within half an ULP even when clipped.”

<a id="q29"></a>
### Q29. Is DeepPoly a proof of the original floating-point execution?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Numerical verification: real and IEEE semantics differ.

**Short answer.** The source screen analyzes affine/ReLU expressions with the stored coefficients and numerical bound propagation. It provides source eligibility for synthesis. We should not describe that as an independently certified bit-exact proof of every IEEE floating-point execution.

**Technical answer.** A mathematically sound abstract transformer still needs an implementation whose numerical rounding preserves enclosure. Here the inspected NumPy computations do not use a proof-producing directed-rounding discipline. The gate also admits equality between target lower and rival upper in code, while the public property is strict. The observed positive margins address the equality concern in these cases, independently of the integer final output obligations.

**Supporting evidence.** M §4.2; H:935; A §3.6; S12.

**Likely follow-up.** What were the observed source margins?

**What not to say.** “Floating-point execution was modeled bit for bit by DeepPoly.”

<a id="q30"></a>
### Q30. What does CBC actually minimize in the backward stage?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Quadapter specialist: a generic MILP explanation would conceal the formulation.

**Short answer.** It minimizes a common nonnegative expansion scale for which the relaxed source bounds admit a downstream violation. The constraints link each neuron's symbolic bounds, its ReLU phase and the next affine layer. That yields a candidate boundary.

**Technical answer.** Expansion slopes depend on distances between the nominal center and its forward bounds, with a small lower bound on each slope. A binary disjunction chooses a violated internal side; the output checks a tolerated competitor condition. A minimum violating boundary and its coordinate projections require care if interpreted as a closed safe set. The separate integer output proof is therefore particularly important.

**Supporting evidence.** H underPreImageMILP:1295–1480; P original method; S13.

**Likely follow-up.** Is every point in the stored Cartesian projection proved safe?

**What not to say.** “CBC exactly inverts the network.”

<a id="q31"></a>
### Q31. Why did Quadapter finish earlier on all four corresponding cases?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Prior-work specialist: comparison could look unfavorable or misleading.

**Short answer.** Its saved runs completed their native preimage certificate in 6.9–8.0 seconds. Our runs also synthesize and verify bit-precise generated C obligations, including optional cut checks. The table describes these distinct workloads.

**Technical answer.** Different proof properties and arithmetic models need not have comparable solver difficulty. Differences in precision search and budgets also matter, and the cross-framework export did not independently prove tensor parity. It is legitimate to state the measured times and native outcomes. A claim explaining the entire runtime gap would require matched stages and instrumentation; the observed comparison alone cannot identify a causal factor.

**Supporting evidence.** M Table 3; R corresponding_baseline_cases.csv; S22,36.

**Likely follow-up.** Is Quadapter incapable of checking implementation semantics in principle?

**What not to say.** “Our method is faster, or the other certificate is meaningless.”

<a id="q32"></a>
### Q32. Why did CEG4N time out?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Experimental reviewer: explain an external result without conjecture.

**Short answer.** The reports show four native equivalence queries reaching their time limits around twenty minutes. We did not isolate the internal cause or demonstrate a true inequivalence. Those are unresolved native results under the recorded budgets.

**Technical answer.** Its property compares the source and quantized models pointwise, while our selected output obligation asks for one strict integer target throughout an assumed region. Search, exported tensors and budgets are additional variables. To attribute a timeout to a specific encoding or stage would require examining matched traces, controlling those differences and ideally repeating the run. No such diagnosis follows from Table 3.

**Supporting evidence.** M §5.2; R external_baselines.csv; S36.

**Likely follow-up.** Would a longer budget give an answer?

**What not to say.** “The other tool refuted or cannot verify these models.”

<a id="q33"></a>
### Q33. Why was the no-saturation property skipped?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** ESBMC developer: nominal flags and runtime behavior differ.

**Short answer.** The matrix configuration requested formal no-saturation for the strongest status, but its quality-refinement path was disabled. The saved result for that separate check is SKIPPED. The clamped arithmetic remained present in the contract checks.

**Technical answer.** Look at require_formal_no_saturation and quality_refinement in the historical matrix, then at no_saturation_status and contract_status in the run ledger. It would be incorrect to read the requested flag alone as evidence of a completed check. A separate no-clipping obligation would bound preclamp results inside the logical range for that local domain. Observed saturation on a test split is another distinct measurement.

**Supporting evidence.** Historical matrix defaults; R per_run.csv; A §2; S18.

**Likely follow-up.** Does a measured clipping event falsify local dominance?

**What not to say.** “The skipped obligation was formally satisfied.”

<a id="q34"></a>
### Q34. How much does an empty deflated target tell you?

**Likelihood** Medium · **Technical risk** Medium

**Why they might ask.** Numerical methods: a failed sufficient construction may be misread.

**Short answer.** It tells us that this candidate and error allowance leave no nonempty target in at least one coordinate. The algorithm rejects it before chaining. It is not a witness that some input changes the final predicted class.

**Technical answer.** If an integer interval is [2,5] and δ=2, deflation gives [4,3]. Expanding that syntactically would be meaningless because the targeted set is empty. The implementation checks for this first. A different precision, a different sufficient proposal, or a direct network check could still succeed. Keeping the failure as inconclusive prevents a search limitation from becoming a spurious robustness refutation.

**Supporting evidence.** H:2397, _record_hidden_chaining_check; M §4.3; S29.

**Likely follow-up.** Can a safe network be missed this way?

**What not to say.** “An empty target proves the quantized classifier unsafe.”

<a id="q35"></a>
### Q35. Are relational cuts generated entirely by MILP?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Implementation reviewer: paper shorthand omits parts of the procedure.

**Short answer.** The inspected historical output path chooses directions algebraically from weight rows, optimizes their real-prefix bounds with the configured MILP backend, converts and widens them in integer units, and then requires an exact-prefix C check.

**Technical answer.** For a rival, take its real output weight row minus the target row. Bounding that projection on the real prefix yields endpoints at a different scale from the deployed integer direction. The code accounts for direction rounding and propagated hidden error before proposing integer endpoints. The certifying step quantifies over the actual encoded prefix. A numerical MILP optimum neither establishes the final cut nor guarantees it will be useful.

**Supporting evidence.** H _solve_margin_direction_milp, _margin_cut_bounds, _formally_validate_relational_cut; M §§4.6,5.1.

**Likely follow-up.** Did a hidden CEGAR loop discover the successful formats?

**What not to say.** “Each CBC inequality was directly assumed in C.”

<a id="q36"></a>
### Q36. What does exact Python/C agreement say about correctness?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Software verification: testing a reference can be confused with proof.

**Short answer.** On the evaluated full test splits the compared Python fixed-point and compiled C implementations returned identical integer logit vectors. That is stronger than label-only agreement on those samples, but it is still a finite comparison.

**Technical answer.** A wrong shared encoder or a common error in the intended scaling could affect both computations in the same way. Inputs outside the test split may also reveal differences. Formal C assertions and empirical differential testing answer complementary questions: one checks modeled obligations over a domain, the other exercises an actual compiled implementation at recorded points. Neither automatically validates all preprocessing or the target compiler.

**Supporting evidence.** R python_c_exact, table_gap.tex; A §8; S21.

**Likely follow-up.** Does it mean integer C agrees with Keras logits?

**What not to say.** “The test-split comparison is a universal equivalence certificate.”

<a id="q37"></a>
### Q37. What limits scalability beyond the demonstrated networks?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Neural verification researcher: width trends may hide other bottlenecks.

**Short answer.** Dense fan-in, depth, accumulated loss of correlation, repeated format candidates and expensive prefix validations all matter. The width-100 observation is one exploratory case. No general threshold or scaling law follows from this suite.

**Technical answer.** Smaller blocks reduce the size of a local conjunction, but they still read every input to a row. More layers also introduce more interfaces where boxes can lose dependence. A cut that restores precision may require an expensive exact-prefix check, as the measured time shares illustrate. Larger, representative suites would be needed to decide which bottleneck dominates in a new architecture.

**Supporting evidence.** M Fig. 2, Table 2, §6; R query_stages.csv; S20,24.

**Likely follow-up.** Did you show scaling with depth independently of width?

**What not to say.** “Width one hundred proves feasibility on arbitrary modern networks.”

<a id="q38"></a>
### Q38. Can this approach be used on convolutional networks?

**Likelihood** Medium · **Technical risk** Medium

**Why they might ask.** Architecture specialist: transfer beyond dense rows.

**Short answer.** The evidence here is for dense ReLU networks. One could investigate convolution as structured affine rows with shared weights, then derive and validate the corresponding integer kernel, assumptions and block obligations. We have no LADC result for that extension.

**Technical answer.** An algebraic representation as a sparse matrix does not establish that a deployed convolution implements exactly that matrix under its tiling, accumulation order, padding, channel scales and rounding. One would need a correspondence theorem or dedicated checked harnesses, plus experiments on the resulting workload. Block effects and precision loss could be different. Keep that answer as a proposed extension only.

**Supporting evidence.** M §§5.1,6; S17,24.

**Likely follow-up.** Would the same performance trend necessarily hold?

**What not to say.** “Convolutional performance was part of this evaluation.”

<a id="q39"></a>
### Q39. Could you handle another activation function?

**Likelihood** Medium · **Technical risk** Medium

**Why they might ask.** Numerical specialist: the endpoint argument uses monotonicity.

**Short answer.** A componentwise monotone activation admits endpoint propagation with the correct orientation. Extending the whole methodology also requires an implementation-faithful numeric kernel, a sound source abstraction and an appropriate error bound for that activation.

**Technical answer.** ReLU is monotone and 1-Lipschitz. A nonmonotone function can attain its largest value inside an interval; simply evaluating two endpoints would fail. Even a monotone approximation with tables, rounding or saturation must be checked against the intended deployed behavior. Template branches for other activations do not constitute evidence that the published experiments verified networks using them.

**Supporting evidence.** M §§4.1–4.5,5.1; S14,24.

**Likely follow-up.** Would smooth sigmoid require the same MILP encoding?

**What not to say.** “Any activation can be substituted unchanged.”

<a id="q40"></a>
### Q40. Why does the generated MAC divide by the previous scale?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Numerical arithmetic: confusing adjacent formats produces wrong logits.

**Short answer.** The integer weight carries the output scale and the incoming activation carries the predecessor scale. Their product therefore carries both. Dividing by the predecessor scale restores the output units so the quantized bias can be added directly.

**Technical answer.** For an incoming scale four and outgoing scale eight, product code 15 represents 15/32. Expressing it in eighths gives 15/4 codes before rounding. Dividing by eight would instead produce a quantity in quarters. Equal scales can mask this bug in a toy test, so a convincing test or argument should include differing consecutive fractional widths and half ties of both signs.

**Supporting evidence.** M Eq. 5; H arith_kernel.py; S6.

**Likely follow-up.** Do weights and biases use the same scale in this backend?

**What not to say.** “Always divide by the current layer scale.”

<a id="q41"></a>
### Q41. What prevents a score tie from passing?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Verification researcher: argmax conventions differ.

**Short answer.** The integer output assertion uses strict greater-than against every competitor. Equality is a counterexample to that assertion, even if a library breaks ties in favor of the target. The source gate needs a distinct qualification about equality.

**Technical answer.** At common output scale, strict dominance corresponds to at least one code of margin. If two real biases round to the same code, an originally positive small margin can disappear. That is one reason sampled argmax agreement is weaker evidence than a universal strict-margin obligation. The inspected source screen uses a non-strict bound comparison; the audit found positive recorded margins in this cohort.

**Supporting evidence.** M Eqs. 4,17; H:935; S8,32.

**Likely follow-up.** Would changing ties change the success count?

**What not to say.** “Equal scores preserve a unique class.”

<a id="q42"></a>
### Q42. Which solver did you use, and is this a native fixed-point theory?

**Likelihood** Medium · **Technical risk** Medium

**Why they might ask.** SMT researcher: actual backend affects semantics and replication.

**Short answer.** ESBMC 7.11.0 checked generated integer C in bit-vector mode. The recorded primary commands select Z3 for MNIST and Bitwuzla for Iris and Seeds. CBC is a separate MILP backend for numerical proposals.

**Technical answer.** The SMT arithmetic sees fixed-width encodings of C-level operations such as extensions, signed comparisons and widened multiplication. The fixed-point interpretation is expressed by explicit integer scaling and rounding in C. A theory of fixed-point arithmetic exists as prior work, but invoking it would be a different modeling choice. Report the executable flags per dataset, since the paper's all-Z3 sentence is not accurate for the frozen runs.

**Supporting evidence.** M §5.1; R per_query.csv command; S17,39.

**Likely follow-up.** How many primary calls used each SMT backend?

**What not to say.** “All experiments used Z3's fixed-point theory.”

<a id="q43"></a>
### Q43. Does UNSAT establish an unbounded program property?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** BMC developer: unwind limits can silently restrict the domain.

**Short answer.** UNSAT establishes the queried obligation for the modeled execution and bound. For finite loops, if the unwinding covers every possible iteration and unwinding checks hold, the bound can encompass the whole loop behavior for that harness.

**Technical answer.** Here array dimensions are constants and the wrapper infers a bound with room for loop exit. The recorded commands preserve the chosen --unwind and the paper reports unwinding assertions. A result-only ledger is not equivalent to independent inspection of each per-loop check. An unbounded input-dependent loop, an unsatisfiable assumption or a missing check would require a different argument.

**Supporting evidence.** H src/verification/esbmc.py:144–191; M §5.1; S10,17.

**Likely follow-up.** What would insufficient unwinding look like in a trace?

**What not to say.** “A bounded checker can automatically prove all unbounded executions.”

<a id="q44"></a>
### Q44. How do blocks with different successful precisions become one candidate?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Software verification: merging inconsistent witnesses is unsound.

**Short answer.** They cannot be merged that way. A layer candidate fixes one format and its quantized tensor before the row groups are generated. Every required group must be accepted for that same candidate before the search advances.

**Technical answer.** Imagine one block passed under F=5 and another under F=7. Combining their statuses would describe a different mixed-precision layer. The data scales of the next layer would also be ambiguous. The row partition equivalence assumes a single common transition and domain; conceptually index every result by model, layer, full candidate and row range. This identity condition should survive any caching or replay.

**Supporting evidence.** H:1643ff,4681ff; M Eq. 13; S15,31.

**Likely follow-up.** What if the last block is shorter?

**What not to say.** “Take the smallest verified width separately for each block.”

<a id="q45"></a>
### Q45. Does local robustness imply that the predicted class is correct?

**Likelihood** Medium · **Technical risk** Medium

**Why they might ask.** Dependability researcher: stability alone is not safe behavior.

**Short answer.** It means the designated class remains strictly dominant for every allowed input. If that class is wrong at the center, its stable prediction can still be wrong. Ground-truth correctness is a separate premise about the label and task.

**Technical answer.** A classifier returning the same incorrect label everywhere can be perfectly locally stable. In the studied pipeline the target is associated with the selected source prediction and experimental eligibility. Full-test accuracy provides complementary empirical information about labels. For a safety argument one would need a justified reference label and an input neighborhood that represents the intended physical disturbance.

**Supporting evidence.** M §2.3 and Eq. 4; S7–8,21.

**Likely follow-up.** Is the target always the test label by definition?

**What not to say.** “Certified means a real-world decision is correct.”

<a id="q46"></a>
### Q46. Which components are trusted rather than checked by the solver?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Independent reviewer: identify the trusted computing base.

**Short answer.** The argument depends on the generated transitions matching deployment, the sound endpoint lemma, representable arithmetic, correct Python transfer and complete row and rival coverage. It also trusts ESBMC and its solver under the chosen modeled C semantics.

**Technical answer.** Separate the trust needed for finding a candidate from the trust needed for its integer proof. An inaccurate preimage suggestion can waste search; an inaccurate unverified cut used as an assumption could invalidate the proof. Similarly a bug changing the successor scale would invalidate composition even with individually correct local results. A certificate checker could check instance identities, enclosures and coverage before accepting the combined conclusion.

**Supporting evidence.** M §§4.2–4.9; H invariant/renderer functions; S16,24.

**Likely follow-up.** Would adding a second SMT backend eliminate these assumptions?

**What not to say.** “Every trusted component has already been verified.”

<a id="q47"></a>
### Q47. What makes a counterexample an actual network refutation?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Formal methods: distinguish failed abstraction, true reachable failure and code bug.

**Short answer.** It needs a witness in the original allowed encoded input domain, the same frozen candidate and a concrete output that violates strict dominance. If the claim concerns real inputs it also needs a corresponding allowed real input.

**Technical answer.** An exact-prefix or full-network check can establish reachability that a local hidden-box witness lacks. Replaying the original integer vector through an independent reference and the compiled C tests the concrete numerical result. A recording of a failed candidate or a hidden activation without an original input cannot substitute. The layer-only matrix used no end-to-end fallback, so it is primarily evidence about successful sufficient proofs.

**Supporting evidence.** M §4.8; A §§3.5,4; S10,18.

**Likely follow-up.** Were the nine earlier inconclusive cases refutations?

**What not to say.** “Any failed assertion is a misclassified original sample.”

<a id="q48"></a>
### Q48. Is the full problem NP-complete because you use SAT or SMT?

**Likelihood** Medium · **Technical risk** Medium

**Why they might ask.** Complexity theorist: complexity depends on the decision problem and encoding.

**Short answer.** Using a SAT-based backend does not classify the entire pipeline. The per-row affine-extrema calculation is linear in fan-in. The full verification and synthesis workload adds bit-vector programs, ReLU phase choices, candidate search and resource bounds.

**Technical answer.** To state NP-completeness or PSPACE-completeness one must define the decision language, input encoding, word widths, allowed operations and quantifiers, and supply the corresponding reduction and upper bound. Giving the complexity of another network formalism does not give it for Algorithm 1. What the LADC experiment shows is a reduction in observed maximum query cost on selected cases, not a complexity-class change.

**Supporting evidence.** M §2 and Fig. 2; S10,20; prior work [1,10].

**Likely follow-up.** What exactly does the endpoint lemma simplify?

**What not to say.** “SMT or all neural verification is automatically PSPACE-complete.”

<a id="q49"></a>
### Q49. Can equal widths across runs be used as evidence the cuts were identical?

**Likelihood** Medium · **Technical risk** Medium

**Why they might ask.** Ablation reviewer: identical outcomes can hide different work.

**Short answer.** Equal final Q/I/F and contract outcomes say the two strategies reached the same selected formats on each matched case. They do not mean they executed identical solver calls or used identical assumptions and intermediate candidate paths.

**Technical answer.** The cuts-on matrix contains prefix validations that the cuts-off path omits. In the paired MNIST results the median run time and peak query memory were often much larger with cuts on. Six pairs differ in revision as well. The clean conclusion concerns the observed outcomes and formats; explaining the execution differences and causal performance effects needs more controlled comparisons.

**Supporting evidence.** M §5.3; R paired_cuts.csv and query_stages.csv; S35.

**Likely follow-up.** Does that ablation test the effectiveness of E2E invariants?

**What not to say.** “No change in final formats means nothing changed internally.”

<a id="q50"></a>
### Q50. What is the difference between 26 cases, 156 configurations and 4,869 calls?

**Likelihood** High · **Technical risk** Medium

**Why they might ask.** Experimental reviewer: three distinct units affect every percentage.

**Short answer.** Twenty-six counts model/sample/radius cases in the main suite. The 156 matrix configurations reuse these through block and ablation settings. The 4,869 count individual ESBMC invocations in the completed matrix, including optional checks and sentinels.

**Technical answer.** One case can cause multiple candidate attempts, multiple row groups per layer, a separate query for each rival, and optional exact-prefix validation. Repeating budget or β around the same image does not create another independently selected benchmark region. Decide first whether the question concerns regions, configured runs or solver calls. Then state the numerator, denominator and success definition together.

**Supporting evidence.** M §5.3; R run_ledger.csv, query_stages.csv; S17–19.

**Likely follow-up.** How many distinct model/sample centers were there?

**What not to say.** “4,869 verified regions.”

<a id="q51"></a>
### Q51. Why is external tensor parity a real issue if the models have the same shape?

**Likelihood** Medium · **Technical risk** Medium

**Why they might ask.** Cross-tool reviewer: matching architecture does not ensure identical instances.

**Short answer.** A shape and sample identifier do not establish that all weights, biases, precision conversions, preprocessing and output order are identical after export. The comparison matches case labels and reports native outcomes under its declared limitations.

**Technical answer.** For identical tensors one could compare canonical layer arrays or hashes after accounting for transposition, data layout, numerical conversion and input normalization. That would address one source of difference, but matched semantics, verification properties, budgets and search strategies would still matter. The four rows in Table 3 are useful to position the methods even without a universal speed ranking.

**Supporting evidence.** M §5.2; R corresponding_baseline_cases.csv; S22,36.

**Likely follow-up.** Would equal tensor hashes alone make runtimes controlled?

**What not to say.** “Identical architecture guarantees identical verification instances.”

<a id="q52"></a>
### Q52. Could the encoded proof survive a different rounding convention on the device?

**Likelihood** Medium · **Technical risk** High

**Why they might ask.** Embedded engineer: deployment may use tie-to-even or truncation.

**Short answer.** Only if equivalence to the modeled transition is established on the relevant domain, or fresh obligations for the new semantics are checked. The proof identifies rounding, scaling and saturation as parts of the program being verified.

**Technical answer.** At F=2, +0.125 maps to code one with half-away rounding. Ties-to-even can return zero; truncation can also differ for negative inputs. A one-code difference can introduce a tie between logits even when the logical widths match throughout. The backend and harnesses share explicit RHAZ helpers, while no evidence here transfers that result to arbitrary embedded DSP arithmetic.

**Supporting evidence.** M Eq. 5; H arith_kernel.py; S5–6.

**Likely follow-up.** Could all test samples still agree under both conventions?

**What not to say.** “Matching bit-widths guarantees identical embedded inference.”

<a id="q53"></a>
### Q53. What is the smallest change you would make before claiming a real deployment certificate?

**Likelihood** High · **Technical risk** High

**Why they might ask.** Senior reviewer: separate a scientifically necessary repair from useful engineering.

**Short answer.** Specify the real or sensor input set and actual preprocessing, construct a conservative integer image and independently check inclusion in the box bound to the final candidate. Preserve evidence linking that candidate to the generated implementation.

**Technical answer.** For a separable monotone encoder, sound endpoint evaluation with outward error control can suffice. If preprocessing couples coordinates or changes precision, prove a valid enclosure for that map. Record the scale, clip limits, rounding rule, actual tensor version and checked bounds. Closing that bridge upgrades the domain claim; it does not, on its own, certify a compiled device binary or prove absence of saturation.

**Supporting evidence.** M Eq. 4; A §3.5; H pipeline.py:1190; S23–24.

**Likely follow-up.** Would it require rerunning every integer proof?

**What not to say.** “Increasing epsilon slightly always fixes the problem.”

<a id="traps"></a>
## Potential Technical Traps and How to Address Them

| Dangerous answer | Why it fails and how a specialist can challenge it | Defensible answer | Remaining weakness |
|---|---|---|---|
| “The hidden harness tried every input.” | Open S30 or C: it declares fixed bounds and computes two sums, with no nondeterministic vector. | “For each row ESBMC checks the two sign-aware extremal executions. The endpoint lemma extends their bounds to every input in the box.” | Needs no overflow and correspondence with the deployed transition. |
| “We verified the complete executable.” | Ask for the entry point, E2E trace, compiler model and binary hash. The matrix uses layer scope and fallback off. | “We checked local generated C obligations and compose them mathematically.” | Harness generation, Python wiring, compiler and runtime remain outside a single formal proof. |
| “Saturation is verified, so it never happens.” | A clamp can be executed and a target can still win. The no-saturation stage is SKIPPED. | “Clipping is included in the decision semantics. Absence of clipping is a separate property.” | Its local absence was not formally established. |
| “The ball is covered because we encoded its corners.” | Which precision encodes the true endpoints? The float32 half-tie example deletes code zero. | “For a correctly enclosed monotone encoder, endpoints suffice. We need q(B)⊆A¹ for the deployed encoder.” | No independent certificate for every published case. |
| “We reduced memory on the board by 78.4%.” | Ask for an executable layout, RAM measurement or board trace. Parameters are int64 arrays. | “The reported percentages are parameter-weighted nominal packed savings against float32.” | Packing cost, alignment, scratch, energy and latency were unmeasured. |
| “SAT means the image changed class.” | Produce the original input for a hidden witness such as (0,1) when h₁=h₂. | “SAT identifies a failure in the queried domain. Confirm original-input reachability and replay before calling it a network counterexample.” | A layer-only inconclusive path need not resolve the witness. |
| “Timeout indicates a violation.” | A solver can time out on an unsatisfiable formula. | “The query was unresolved. A required query cannot count as passed; an unvalidated optional cut is discarded.” | A larger budget might still fail to decide it. |
| “We outperformed Quadapter or CEG4N.” | The formal predicates, search settings and reported time limits differ. Table 3 even has shorter Quadapter times. | “We demonstrate a different verification object and report each native outcome.” | Tensor parity and controlled comparative performance remain open. |
| “These are optimal bit-widths.” | A smaller candidate could be safe and still fail a sufficient screen or time out. | “The reported widths are feasible formats found by the configured search.” | Smallest safe widths and global packed cost were not proved. |
| “26/26 is our general certification rate.” | Count centers, repeated radii, trained models and source eligibility. | “All 26 configured cases in this suite have encoded evidence. There are 16 model/sample centers.” | Small, selected dense models give limited external validity. |
| “ReLU of [−3,8] is [0,5].” | Apply scalar ReLU to the endpoints: the ordinary maximum is 8. | “The separately checked enclosure [−1,5] justifies tightening the propagated interval to [0,5].” | The enclosure must match this instance and scale. |
| “DeepPoly, CBC or delta proves the C decision.” | Ask how an outward endpoint outside P could preserve a real suffix theorem. | “These stages guide eligibility and candidate generation. The integer output proof and contract chain establish the stated result.” | Source/real preimage claims retain numerical premises. |
| “β=0 is a whole-network baseline.” | Inspect Table 4's whole-hidden-layer row and the output-rival stages. | “It checks that layer without block decomposition. It is not an end-to-end comparator.” | No measured controlled comparison against a full-network proof. |
| “Every assertion failure is bad news.” | One of the 777 sentinels is intended to fail. An unwinding assertion is also different from a failed margin. | “Identify the property type, assumption, and expected outcome before interpreting its status.” | Nonvacuity of a sentinel alone says little about correspondence. |
| “Because a width is 64 bits, the accumulator is safe.” | Individually representable operands can overflow on multiply, accumulation or signed negation. | “Widen before multiplying and bound every intermediate for the actual candidate and domain.” | Earlier revisions and auxiliary cut arithmetic need separate evidence. |

<a id="defenses"></a>
## Three simulated technical defenses

### A. A formal-methods researcher probes soundness

**Researcher.** Your formula has a universal quantifier. I looked at the hidden C code and could not find a nondeterministic input. Where is the quantifier?

**Presenter.** The C code checks the extreme values for each neuron.

**Researcher.** Which extreme values? If a row is x₁−x₂, both the all-low and all-high corners can give zero.

**Presenter.** Yes. For that row choose low x₁ and high x₂ for the minimum; reverse both choices for the maximum. For every coordinate the sign of the fixed weight determines that choice. Sum the bounds, then apply the positive-scale rounding, fixed bias and signed clamp, all monotone. ESBMC checks the two resulting C values and their containments. The quantified conclusion uses that lemma.

**Researcher.** Signed C overflow would destroy that reasoning even if the final clamped value looks sensible. Did ESBMC check it?

**Presenter.** The paper profiles did not turn on general overflow checking. Later historical revisions included explicit intermediate range guards, and we can bound the selected dense core MAC sizes far below the 128-bit limit from their actual widths and fan-in. The clean hash named by two primary rows predates those guards, although their saved evidence predicate required a safety-status field added later. I cannot reconstruct the exact executed worktree from that hash alone. I would make representability a premise and distinguish that analytical bound from an overflow proof of every auxiliary expression.

**Researcher.** How then can a second layer assume a smaller interval than the first contract gives it?

**Presenter.** The tightened hidden harness also asserts a separate pre-activation enclosure for the same candidate. For the example on slide 14, intersect [−3,8] with [−1,5], apply ReLU and propagate [0,5] at the same fractional scale. Without that second checked enclosure the smaller assumption would be unjustified. Python's successful handoff flag alone cannot supply it.

**Researcher.** Suppose a real input never enters your first box. Does the guarantee survive?

**Presenter.** The integer theorem applies on its stated box; that input is outside the theorem's reach. There is a concrete toy example where converting a normalized endpoint to float32 changes its quantized lower bound from zero to one. At the missing zero the compiled integer classifier changes class. We have not shown that happened in the published 26. We need an encoder inclusion argument for each deployed region before asserting the real-domain extension.

**Improve the opening.** Name the sign-dependent corners, monotone operations, representability and the division of labor between C checking and mathematics in the first answer. That directly answers where the quantifier comes from.

### B. A Quadapter researcher challenges novelty

**Researcher.** We already use DeepPoly, backward preimages and forward quantization. Which of those do you claim?

**Presenter.** We add ESBMC to the quantization procedure.

**Researcher.** QNNVerifier already runs ESBMC on neural implementations. Putting two tools in a sequence does not tell me why this is a research contribution.

**Presenter.** The contribution is the contract interface between the two. We specify exactly which integer operations implement a candidate layer, turn source-guided bounds into integer assertions, verify clamped pre-activations, and compose post-ReLU bounds before checking shared-input output margins. The row partition changes the cost of those assertions without changing the candidate. The result is a particular checkable property on the generated C arithmetic, which differs from a real-model containment certificate.

**Researcher.** But your error budget cancels in the asserted interval. Where is the numerical theorem?

**Presenter.** It sets a conservative feasibility requirement and gives units to the candidate allowance. An empty deflated target is rejected. For a nonempty target the final expanded interval is the original outward integer interval. I would not use that check by itself to infer containment in the real preimage. The integer margin is checked separately.

**Researcher.** Why retain preimages at all if they do not certify the output?

**Presenter.** They guide the search toward local obligations for a property of interest. They are an algorithmic choice in the synthesis process. A direct solver on fixed formats is a legitimate alternative. Our experiment establishes feasibility and measures decomposition within our method; it does not isolate a causal gain from preimages against every direct-search alternative.

**Improve the opening.** Identify the input, output and property of the interface. Credit both predecessors by name, then give an example such as mixed-scale accumulation or a checked tightened handoff.

### C. A reviewer challenges the experimental evidence

**Researcher.** All 26 cases passed. How many independent digits did you test?

**Presenter.** Thirteen of the regions were MNIST.

**Researcher.** That doesn't answer how many images: five radii can all come from one digit.

**Presenter.** The primary MNIST suite uses three distinct test images, indices 3, 2228 and 9389. The model/sample combinations are five centers across three MNIST models. Across Iris, Seeds and MNIST together there are 16 centers and 26 configured radii/model/sample cases. I would give the result as a count on that suite.

**Researcher.** At one quarter of a pixel, what can vary?

**Presenter.** Under a strictly integer raw sensor model, no raw pixel changes by less than one step. Under the continuous box used for the question, some features cross internal encoding boundaries. The final-format reconstruction for sample 3 at F=8 has 34 varying encoded coordinates out of 784 at that radius. That gives an informative lattice property but does not make the neighborhood perceptually broad.

**Researcher.** Why didn't you impose 300 seconds on your full-layer baseline?

**Presenter.** The reported completed full-layer and single-block controls used timeout escalation; Table 4 shows 1200 and 900 seconds for those rows. The 300-second small-block comparison is the cleaner result. For β=5 to β=1, maximum hidden-query time fell from 68.5 to 2.6 seconds, and calls rose from 14 to 22. I would not claim a controlled speedup by dividing escalation times by matrix times.

**Researcher.** Then does width 100 or the external comparison establish better scalability than current tools?

**Presenter.** No. Width 100 contributes an exploratory case and single-run points, and all the LADC architectures are dense ReLU. The four external rows have different native properties and tensor parity was not independently established. The evidence supports smaller individual hidden queries in the measured settings and feasibility of the combined method. A stronger performance claim needs common conditions, wider coverage and repeated measurements.

**Improve the opening.** Answer the unit the questioner asked about first: three MNIST images, five MNIST model/sample centers, thirteen MNIST model/sample/radius cases. Then explain why all three numbers can be correct.

<a id="verdict"></a>
## Final scientific verdict

**The conditional integer methodology is defensible.** A sound and fairly short proof exists for the selected integer model: bound every row's exact box extrema, preserve reachability through each activation, validate extra relational assumptions on the encoded prefix, and exclude every rival on a common final hidden vector. Decomposition is a logical regrouping and the saved results give it a practical motivation. The evidence supports a methodology contribution at the interface between earlier synthesis and earlier C verification. It does not establish a new primitive or a blanket performance lead.

**The broader real-domain deployment claim requires correction.** There is a demonstrated flaw in the general encoder-coverage implication. There is also a direct mathematical counterexample to the implication from the outward integer interval into the real preimage. Neither is a known critical counterexample to the narrower theorem. A true false positive for that theorem would require, for example, an input **inside the accepted integer box** violating a stated strict margin for the selected candidate under the same modeled transition. The available evidence does not supply one. The inaccessible raw directories limit independent checking of every instance. In particular, the two e7b1aa86-labelled primary runs cannot be fully reproduced from that clean hash: it lacks a safety-report field used by the published evidence predicate. Recovering their exact source state is a high-priority reproducibility issue, distinct from refuting their measured outcome.

**V15 is broadly faithful and improves on several paper statements.** Slides 18 and 23 correctly distinguish the partial raw status and the input-domain gap. The primary corrections still needed in speech are to introduce slide 8 as the *desired* property, describe slide 13's real safe inclusion as the design objective, specify where universal reasoning happens on slides 14–16, and report the per-dataset SMT choice on slide 17. Treat full unwinding as a reported setup with corresponding finite-loop premises. The illustrative harness on slide 30 elides the second containment assertion used for tightening. A specialist could reasonably ask about all five details.

**Scientifically necessary for stronger claims.** correct the clamp and units in the mathematical exposition, state strictness and source numerical assumptions, establish deployment encoder coverage, validate generator/contract correspondence and intermediate arithmetic for the intended version, and preserve a per-case checkable link from box and tensors to all successful queries. The current matrix should retain both the full-status and encoded-component counts. Different metrics answer different questions.

**Ordinary limitations and optional improvements.** selected dense architectures, a small set of centers, different external proof objectives, unequal control budgets, single timing points and absence of packed-device measurements constrain generalization and performance comparisons. They do not invalidate the local endpoint lemma. Larger workloads, repeated timings, better cut selection and measurements on a real packed backend would strengthen the empirical paper. Publicly emphasize the exact fixed-point semantics, the two kinds of verification obligation, the 26 encoded outcomes and the specific reduction in hidden-query cost. Avoid universal deployment, optimal precision, no-clipping, binary-verification or comparative-superiority claims.

<a id="rapid"></a>
## Rapid study before the session

### The method in about one minute

A trained network can change its prediction when weights and activations are rounded to fixed point. We select one format per layer for one target and local region. DeepPoly first checks the source model and bounds its activations. A backward MILP inherited from Quadapter proposes intermediate regions. We then generate integer C obligations for candidate formats. At a hidden neuron the weight signs determine the two extremal inputs on its assumed box. Checking those endpoints bounds its clamped pre-activation. We propagate the checked ReLU bounds. At the output, both logits see the same symbolic hidden vector and the target must beat each rival. All 26 configured cases passed that encoded-domain claim. To extend it to every original real input, we still need to show the deployed encoder maps the requested region into the first assumed integer box.

### The method in about five minutes

Start with the object we deploy. A learned floating-point classifier gives a score to each class. A device may instead store each weight and activation as an integer interpreted at a fixed scale. That changes more than the spelling of the constants. A product carries the scales of both operands. The generated program accumulates products in a widened integer, divides by the incoming activation scale, rounds half away from zero, adds an output-scale bias and clips to the selected signed range. A hidden layer then applies ReLU. When the two best scores are close, changing a few rounded coefficients can move the decision boundary. Accuracy on a test split cannot tell us whether that happens anywhere in a particular neighborhood.

We choose a reference input, a target and a clipped infinity-norm box. The desired decision is strict: the target must beat every other logit. The first pass works on the source network. DeepPoly bounds its activations with intervals and affine expressions. We use the bounds to screen the source property and to construct backward optimization problems. The idea of deriving intermediate property preimages comes from Quadapter. In our pipeline they propose targets for a search over the amount of fractional precision in each layer. We convert a proposed interval to integer units and reserve an error allowance for weight rounding, bias and rescaling, and inherited error. A candidate can be rejected here. A nonempty target and its budget alone do not prove the eventual classification.

Now fix one candidate. At a hidden neuron, the sign of a weight tells us whether the smallest contribution comes from the low or the high end of that input coordinate. Repeating that decision across the row gives its exact minimum on the box; reversing the choices gives the maximum. Rounding and clipping preserve order under the stated arithmetic assumptions. ESBMC checks C assertions on the two endpoints. The mathematical argument extends the result across the box. All rows use the same layer format. We can put one, two or several rows in one verification query because the conjunction of all the resulting checks recovers the same layer obligation.

The next layer needs a sound input set. If a contract allows minus three through eight but a second checked enclosure allows only minus one through five, ReLU lets us pass zero through five. This forgets relationships between neurons. We can add an inequality only after an exact-prefix check shows all reachable encoded inputs satisfy it. At the output we choose a single symbolic activation vector, compute the target and rival logits on that vector, and rule out ties and reversals. Repeating this for every rival completes the integer proof.

The main evaluation had 26 configured regions around 16 model/sample centers across Iris, Seeds and MNIST. Every case passed the encoded-contract component; every overall status was partial because a separate formal no-saturation check was skipped. On the matched MNIST 10 control, changing the block size from five to one reduced the largest hidden query from 68.5 to 2.6 seconds and its sampled memory from 610 to 190 MiB, with more calls. Selected widths imply a nominal packing opportunity, not a measured board footprint. The question I would leave the audience with is precise: does the actual input encoder send every point in the real neighborhood into the checked integer box? That requires its own evidence.

### Ten equations to know

| # | Equation | What to say aloud |
|---:|---|---|
| 1 | B={x: maxₖ abs(xₖ−x₀ₖ)≤ε}∩valid inputs | Each feature varies independently within its clipped interval. |
| 2 | zˡ=Wˡaˡ⁻¹+bˡ, aˡ=ReLU(zˡ) | Affine, then activation; final logits have no hidden ReLU. |
| 3 | Q=1+I+F, S=2ᶠ, v=n/S | I excludes sign. Signed range is [−2ᴵ,2ᴵ−2⁻ᶠ]. |
| 4 | ẑᵢ=sat_Q(r(ΣŴᵢₖÂₖ,S_in)+b̂ᵢ) | Accumulate at product scale, rescale, add bias, clip. |
| 5 | P⊆f_suffix⁻¹(O) | Intended sufficient real region. A numerical proposal still needs justification. |
| 6 | δᵢ=ceil(ΣMₖ/(2S_in))+1+ceil((S_out/S_in)Σ abs(wᵢₖ)δprevₖ) | Weight error, rescale plus bias, inherited error, all in output codes. |
| 7 | P̂=[floor(Sp⁻),ceil(Sp⁺)], T=[P̂⁻+δ,P̂⁺−δ] | Reject empty T. Expanding a nonempty T by δ recovers P̂. |
| 8 | mᵢ=Σmin(ŴᵢₖLₖ,ŴᵢₖUₖ), Mᵢ=Σmax(ŴᵢₖLₖ,ŴᵢₖUₖ) | Exact scalar box extrema before the monotone post-MAC transformation. |
| 9 | ρ(Gpre∩E)⊆A_next | Checked pre-activation bounds justify the next assumption. Across blocks, universal quantification distributes over the row conjunction. |
| 10 | (∀u∈A¹,∀j≠t: ŷₜ(u)>ŷⱼ(u)) ∧ q(B)⊆A¹ ⇒ ∀x∈B,∀j≠t: ŷₜ(q(x))>ŷⱼ(q(x)) | Left conjunct is the encoded theorem; second conjunct is the additional transfer obligation. |

**Numbers to recall.** 26/26 encoded contract successes; 26 partial overall statuses; 16 model/sample centers; 10 Iris, 3 Seeds, 13 MNIST cases. Main β=2 and 300 s/query. Exploratory width 100 is outside the denominator. β=5→1 on MNIST 10: max hidden 68.5→2.6 s, 610→190 MiB, calls 14→22. Mean C accuracy spans 89.00–91.31%; nominal packed savings 59.6–78.4%. Cuts: 100 passed, 208 timeouts, 82.3% of recorded ESBMC time, no gain in count or selected formats. Older 1/10 is a different campaign and criterion.

### Fifteen questions most likely to come up

1. [What passed in all 26 cases?](#q1)
2. [How do deterministic endpoints cover a box?](#q2)
3. [What about real input coverage?](#q3)
4. [Where is the novelty over Quadapter?](#q4)
5. [Why is the status partial?](#q5)
6. [How does tightened composition work?](#q6)
7. [What does the budget contribute?](#q7)
8. [How do you exclude accumulator overflow?](#q8)
9. [Why not verify the complete network directly?](#q9)
10. [How do final logits share an input?](#q10)
11. [Was the compiled executable verified?](#q13)
12. [How does 1/10 relate to 26/26?](#q14)
13. [Can a quarter-pixel box vary?](#q15)
14. [Which block-size comparisons are controlled?](#q16)
15. [What exactly are the storage savings?](#q17)

**Ten dangerous shortcuts.** (1) Hidden symbolic enumeration. (2) Universal real coverage. (3) Complete binary verification. (4) Partial equals full success. (5) Saturation modeled equals proved absent. (6) Hidden SAT equals reachable misclassification. (7) Timeout equals failure of the property. (8) Outward preimage equals a safe real subset. (9) Packed estimate equals measured RAM. (10) A cross-budget, cross-property runtime ratio equals a controlled speedup.

**Proof and trust in one breath.** Given a fixed format vector and implementation, successful row and output obligations, representable intermediates, valid cuts, matching generated transitions, nonempty same-scale domains and correct Python composition, every integer input in the assumed first box gives strict target dominance. ESBMC and its selected solver are trusted for their modeled C semantics. Source selection and preimages guide discovery. Real transfer, universal backend equivalence, no-saturation, optimal widths and population-level success require additional evidence.

**Contribution and limits.** The contribution is the connection between source-guided format synthesis and fixed-point C verification, with a compositional certificate argument and a measured row-decomposition trade-off. The evaluation is local, small and dense; the times are single observations, the external comparisons ask different questions, and no packed embedded deployment was measured.

**Which backup?** Notation 27; entire algorithm 28; budget/rounding 29; actual hidden check 30; block proof 31; strict margins/cuts 32; models, bits and accuracy 33; budgets and controls 34; cut ablation 35; cross-tool objectives 36; historical 1/10 count 37; prior work 38–41.

### Short glossary for speaking in English

| Term | Meaning in this talk |
|---|---|
| Assumption / guarantee | What the layer may receive / what it promises for every admitted input. |
| Clamped pre-activation | The rounded, biased and saturated affine output immediately before hidden ReLU. |
| Post-activation | The value after ReLU that becomes an input to the next layer. |
| Preimage | Set of predecessors mapped into a chosen output set. A sufficient subset permits a safety implication. |
| Enclosure / overapproximation | A containing set that can include impossible joint states. |
| Reachable | Produced by some allowed original input through the actual prefix. |
| ULP / grid step | One code unit; its decoded value is 1/S. |
| RHAZ | Round to nearest, break exact half ties away from zero. |
| Saturate / overflow | Clip to logical endpoints / exceed a host arithmetic type's representable range. |
| Margin / rival | Difference between target and another logit / one competing output class. |
| Discharge an obligation | Establish the specific asserted property under its stated assumptions. |
| Unwind a loop | Expand iterations up to a bound and check that the bound covers all relevant iterations. |
| Vacuous proof | An implication true because no input satisfies its assumption. |
| Relational cut | A validated inequality tying coordinates together and excluding impossible combinations. |
| Sampled RSS | Resident memory observed during polling, here for a solver process tree. |
| Encoded domain / transfer | Integer inputs of the first harness / extending its result to inputs represented before encoding. |

# SSV advanced scientific defense

*Verified Edge AI for Android Automotive: Deployment-Aware Verification of Fixed-Point Neural Networks*  
SBESC 2026 · Safe and Secure Vehicles Workshop

Answer the question about the weakest link first. For a soundness challenge, name the exact proposition, show one checked instance and identify the inference that still relies on trusted code. For an experimental challenge, give the denominator, the stopping rule and the measured quantity.

**Reading the evidence.** “Paper” refers to the camera-ready manuscript, “v9” to the 48-slide deck including backups, and “HB” to the 76-page illustrated handbook. An archived VERIFIED label is a historical outcome for its C obligation. A whiteboard calculation illustrates a logical step. Proposed designs and causal hypotheses have a different evidential status. The source key after the teaching exercises provides the original paths. Priority reflects the likely consequence of a poor answer and the plausibility of the question. These rankings are judgments. At 125 words per minute, the microphone answers take about 16–26 seconds and the extended answers about 45–57 seconds. Allow more time if you also work the arithmetic aloud.

**Choose the opening that matches the examiner.**

- “What theorem do you have?” Start with A01, draw the dependency diagram in lesson 8, then meet the omitted-column objection in A05.
- “Why pay for SMT?” Use A02 and A03, identify a free variable using lesson 7, then explain the scope of the overflow sample in A11.
- “Where is the convolution?” Work A08 by hand, give the negative quotient in A07, and retrieve input coordinate 3,525 in HB p. 31.
- “Only two regions?” Start with A12 and A13. Use B17 for the failed box obligations and B23 if the question becomes statistical.
- “Why automotive?” Give the native measurements in A14; B25, B26 and C38 delimit the platform and safety claims.
- “What is actually new?” Answer A15 and use C35–C36 to distinguish quantization error bounds, proof production and source-level assurance.

## Priority A — Essential questions

### A01. Which exact statement about which program are you prepared to defend?

**Concern.** A claim about all inputs to an automotive system would be much stronger than the property in the paper.

**First principles.** Freeze a particular picture, express each resized color channel as a byte, and draw a short interval around each byte. Every complete choice inside those intervals gives another picture. For each such picture the correct class must beat every rival, including the one that comes closest.

**At the microphone.** We establish a conditional local result for the pinned fixed-point C classifier. For each certified center, every resized byte array within one code per channel keeps the true class strictly ahead of all 42 rivals. The board measurements address a separate question about actual executions.

**If pressed.** Pick any image in the clipped byte box. The encoder must place its 3,072 coordinates in the first admissible set. Each layer and arithmetic helper must use the weights, rounding, clamp and indexing described by the certificate. Verified box and chain facts then bound that same execution. At the output we need both a positive integer margin and evidence that clamping preserves strict order against every rival. For image 06267 the weakest raw lower bound was 584 against class 38. That number acquires its meaning from the source identity, image, rival, and bound direction. The theorem ends at the scores of the pinned C implementation.

**At the board.** At a byte value 0, radius one allows {0,1}. At 128 it allows {127,128,129}. The region is the Cartesian product. Define the margin for rival k as the clamped target score minus the clamped rival score. Requiring its minimum to be at least 1 excludes a tie.

**Evidence.** Paper III, Eqs. (2)–(6); v9 7, 29, 34, 37, 45; HB 6, 37–41. Original 005 complete summary records target 40 and 42 closures.

**Cross-examination.** “What if the center is already wrong?” The true-class property fails at that center. “What if a different camera frame resizes into this box?” The theorem covers the resulting bytes. Establishing which physical scenes map there requires a further argument.

**Avoid.** “Certified traffic-sign recognition on Android” leaves the image domain, program identity and compiler boundary unspecified.

**Scientific vulnerability.** Trusted assumption. The quantifiers are precise; their application to the source depends on correct encoding, translation and composition.

### A02. What additional assurance does ESBMC actually buy if CROWN already has a sound derivation?

**Concern.** Does the second tool check anything that could distinguish a correct candidate from an erroneous one?

**First principles.** A proof of the multiplication rule does not tell you whether a program copied 31 or 13 into an expression. Rechecking a calculation can catch a wrong result. If both programs copy the wrong row, they can still agree.

**At the microphone.** ESBMC checks concrete arithmetic and also asks whether symbolic values can violate shared rounding and activation rules written in C. That gives a check on an exported candidate. A sound, correctly implemented independent checker could serve the same purpose. Our evidence does not establish that SMT is necessary for every step.

**If pressed.** In test 06267 the affine chunk computes a signed weight sum, floors it and checks a remainder. A different harness admits any signed 64-bit numerator and checks the error of the rounding helper. In a third, the interval and coefficients are fixed but the pre-activation is symbolic. Here a successful result excludes a bad value anywhere in that interval. ESBMC supplies a second execution semantics for the emitted expressions and can expose an invalid assertion. It cannot discover a required assertion which was never emitted, establish that a label means what its expression says, or bind an integer literal to the intended source weight on its own. Those distinctions matter more than the tool name.

**At the board.** Ground: 31×65,536 + (−53)×(−65,536) = 5,505,024. Symbolic: for every signed 64-bit n, −128 ≤ 256R(n/256)−n ≤ 128. The latter has free input; both statements admit a meaningful failure.

**Evidence.** Paper III, V; v9 12–14, 28, 31, 39–40; HB 24, 29, 34–35. Original 005 L4 s0 affine chunk 0, s1 ReLU chunk 0, shared rounding C.

**Cross-examination.** “Could a bug survive two tools?” Yes, a wrongly translated but true formula can pass. “Then where is the benefit?” The record ties each success to concrete C expressions or scalar counterexample queries and lets an auditor inspect exactly which assurance was gained.

**Avoid.** “ESBMC independently proves the entire finder sound” ignores coverage, translation and provenance.

**Scientific vulnerability.** Trusted assumption. The local checks are substantive; independence is partial because Python selects and translates their subjects.

### A03. Many harnesses contain only constants. Why pay an SMT solver to multiply integers?

**Concern.** The committee is asking whether the experimental cost buys more assurance than a small independently written evaluator.

**First principles.** If a receipt says 3×4=12, a calculator can check it. A calculator cannot tell whether all purchased items are on the receipt. Arithmetic replay and coverage auditing answer different questions.

**At the microphone.** A ground affine chunk can be checked with exact arithmetic. We used ESBMC to apply one C-level checking workflow to ground and symbolic obligations. That choice is expensive. We did not benchmark it against a specialized checker, so I would defend its auditability and local semantics, not its efficiency.

**If pressed.** The original s0 chunk widens the two products, asserts their sum, calls floor division and asserts the quotient and remainder. Its verification condition has no free image coordinates. A small checker could parse the source independently, reconstruct every touched CSR column and compare arbitrary-precision results. It would still have to justify the finite-width semantics, the bounds used for residuals and the linkage to the next step. One attractive implementation would replay ground facts there and check symbolic scalar lemmas separately. That changes the trust base. We measured the historical workflow; no matched comparison tells us which design is cheaper at equal assurance.

**At the board.** In column 0, 5,505,024 = 256×21,504 + 0. If the candidate reports 21,503, a correctly generated check fails. If the renderer emits the tautology 21,504=21,504 without rebuilding the sum, the substantive check has disappeared.

**Evidence.** Paper III–V, Table IV; v9 14, 28, 39; HB 27–31. Historical `_render_affine` and test 06267 `s0_affine_0.c` lines 47–51, recorded VERIFIED in 1.388 s.

**Cross-examination.** “Did Z3 solve a hard formula on every invocation?” Some ground conditions can simplify before solver search. “Would checking with Python suffice?” A separately specified checker is plausible. Reusing the same emitter to define expected coverage would preserve a known common failure mode.

**Avoid.** “Each call explores all possible inputs” gives a ground calculation the quantifiers of the network theorem.

**Scientific vulnerability.** Known methodological limitation. The experiments give costs for one design and leave its advantage over specialized exact replay unmeasured.

### A04. Where does the universal network claim come from if each harness sees only a fragment?

**Concern.** Local proofs have hypotheses. The question is whether every hypothesis is established for the same execution.

**First principles.** Suppose a function guarantees a value between 2 and 5. A second function is safe on values between 0 and 6. You can connect them. A guarantee about a different variable, even with the same two numbers, does not authorize that connection.

**At the microphone.** Fix one allowed byte array. The encoder admits it. Earlier facts establish each bound used by a later step for the same layer, neuron and side. The chain preserves a lower bound all the way to the byte box. We then require all rivals and the saturation conditions. Trusted Python checks those connections.

**If pressed.** The paper states consecutive contracts as input coverage, layer validity, inclusion of guarantees in the next assumptions, and a final strict-margin implication. Relational chains add dependencies across those boundaries. Induct on their dependency order. A box side follows from endpoint evidence and monotonicity. A chain side can enter only after its own proof closes. Signed affine and activation substitutions preserve the inequality on the fixed execution. Minimization over admitted bytes bounds that execution too. Finally the collector must require each distinct rival of the true class. Repeating this argument for an arbitrary allowed array gives the universal statement. Solver counts alone carry none of the necessary information about variable identity.

**At the board.** 06267 has 3,304 internal chains + 42 raw margin chains + 2 target-logit chains = 3,348. For s1 coordinate 10, both L3 neuron-10 sides are prerequisites. A lower bound on neuron 11 cannot justify that substitution even at the same numeric value.

**Evidence.** Paper III, Eqs. (3)–(6); v9 16–17, 37, 39–40; HB 37–43. Test manifest fact table, `validate_chain`, `aggregate_shards` and P1 structural audit.

**Cross-examination.** “Who checks the graph?” Trusted Python checks it; P1 strengthened traversal and identity checks. “What if a required shard is absent?” A partial proof cannot authorize the image-level result. “Did you verify the Python checker?” The recorded structural tests and mutations are corroboration, not a proof of that program.

**Avoid.** “Every local result is green, therefore the network is safe” leaves the inductive step unjustified.

**Scientific vulnerability.** Potential soundness concern. An incorrect dependency connection could invalidate an otherwise successful derivation. The conditional theorem exposes that premise.

### A05. If necessary checks were missing, on what basis can you call these regions certified?

**Concern.** The scientific chronology matters. Retrospective evidence can close a concrete gap without changing what the original solver actually checked.

**First principles.** Two payments of +15 and −15 cancel. An empty invoice and a correctly balanced invoice have the same total. You still have to verify that the two entries have the right amounts and belong to the same account.

**At the microphone.** The original renderer skipped some touched columns whose signed products cancelled. That was a real defect in solver coverage. We disclose it. A later audit reconstructed what was required and ran the missing checks on the saved exports. Our current conditional evidence uses both records, and we keep their dates and costs separate.

**If pressed.** Python had reconstructed sparse arithmetic, but the original C generator selected columns in a way that skipped certain cancellations. An independent coverage pass rebuilt expected assertions from CSR support. For the two certified test images it found 448 and 535 affected columns, requiring three identities per column. Additional harnesses verified their signed sums, floor quotients and remainders. There were 241 and 264 successful supplementary harnesses for these images. P1 also strengthened traversal, correct-neuron and correct-side citations, clamp-edge typing and required roots. P2 found complete structural and assertion-label coverage on the seven saved exports with the supplements. This strengthens their evidence and leaves the generator’s semantic correspondence and Python linkage in the trust base.

**At the board.** Test 06267, root 40–38, step 0, column 302: (−15)×65,536 + (−15)×(−65,536) = 0. Thus g=0, q=0 and residual=0. The newly checked equality is true; its earlier absence could not establish that it was true.

**Evidence.** Paper Table IV for original calls; v9 40; HB 30, 55–57. P1, two original P2 JSON reports, `l4_supplement/harnesses/zero_00032.c` lines 47–51.

**Cross-examination.** “Was the original solver coverage complete?” No. “Did you find a false margin?” The audit identified missing obligations and those missing identities passed. “Did conference acceptance validate this repair?” We claim only the dated artifact evidence. “Would a wrong expression with the right label pass coverage?” It could; semantic translation remains trusted.

**Avoid.** “It was just an optimization” understates a demonstrated defect. “The audit proves the verifier sound” exceeds the scope of seven saved exports.

**Scientific vulnerability.** Demonstrated technical defect. The specific missing-column obligations have successful supplementary evidence for the saved exports. That does not retroactively add them to the primary run.

### A06. How do you know you certified the weights that the C loop really reads?

**Concern.** The property can be proved impeccably on the wrong matrix. A source checksum and a semantic correspondence check answer different questions.

**First principles.** Two lists can contain the same numbers in a different order. Applying [2,−1] to [3,1] gives 5. Swapping the weights gives −1. A multiset comparison misses the change.

**At the microphone.** We pin the reference C and compare each represented row, its ordered nonzero columns and bias against a reconstruction from that source. Convolution geometry is part of that comparison. The binder is trusted Python. Separate symbolic row slices corroborate selected cases, and the board supplies empirical evidence.

**If pressed.** The reference source files for the two certified images match the source in the native int64 bundle byte for byte. That establishes which file to inspect. In L2 the loop maps a coordinate to (iy×8+ix)×64+ic and indexes the kernel in height, width, input channel, output channel order. An incorrect padding offset or channel permutation would change the matrix even with identical stored weights. The binder compares that geometry and the ordered reconstructed rows. A separate dense L4 row-zero harness checks the loop numerator against an expanded expression for an arbitrary admissible input vector; its archived run succeeded. This is stronger corroboration for that row and leaves the general parser trusted.

**At the board.** For L2 predecessor (6,7,5), (6×8+7)×64+5=3,525. Two real spatial windows read this coordinate. A row binding that quietly indexed channel 6 instead would establish a different proposition.

**Evidence.** Paper III–IV; v9 17, 37–40, 45; HB 31, 42–43. Reference C lines 130–153; `bind_layers_to_deployment`; L4 symbolic row-zero slice, assertion line 810.

**Cross-examination.** “Would an identical digest catch a shared parser bug?” No. “Do the 7,830 matching board cases prove equivalence for all bytes?” They test many concrete executions. Neither establishes universal parser or binary equivalence.

**Avoid.** “ESBMC compared every weight read in deployed execution” overstates the independent slice evidence. “Only a handful of weights were compared” understates the Python comparison.

**Scientific vulnerability.** Trusted assumption. The exhaustive structural comparison and sampled independent correspondence have different evidential strength.

### A07. What did you make exact in integer CROWN, and where is precision lost?

**Concern.** The adjective “exact” can smuggle in an unsupported claim about exact reachable states.

**First principles.** A shop can calculate a conservative budget exactly to the cent. The arithmetic is exact even if it assumes two expenses both reach their worst case. The same distinction applies to a computed lower bound.

**At the microphone.** The proof uses signed integer coefficients and constants with scale 65,536. The inference code divides accumulators by 256. We compute the selected coefficients, floor quotients and remainders exactly under the range assumptions. The result is still a lower bound, because the proof allows combinations of rounding and activation errors that may never occur together.

**If pressed.** Start from D times the target-minus-rival raw score. Backward substitution through a row gives g equal to the transposed weight matrix times the signed coefficient vector. Split each g into 256q plus a nonnegative remainder. Propagate q as the new coefficient. The remainder times a valid lower input side can safely enter the constant. Add the weighted biases and subtract the worst signed rounding error, then floor the divided correction. At an activation, select an integer slope and recompute a safe intercept on its applicable domain. Every operation has a stated meaning. Underestimation enters through the choice of lower sides, worst-case rounding and linear supports. Exact bookkeeping never guarantees the tightest margin.

**At the board.** Actual s2 column 10: 157×(−6,515)=−1,022,855=256×(−3,996)+121. On column 25, remainder 163 and proved lower side 181 yield 29,503 in the residual dot. The s2 close records −30,124,416+105,768,124+floor((751,419−245,558,528)/256)=74,687,430.

**Evidence.** Paper III; v9 11, 14, 28, 38–39; HB 20–23, 29–35. Exporter `run_chain`; test 06267 s2 chunk 0 and s2 affine close lines 1582–1587.

**Cross-examination.** “Why floor a negative quotient?” It gives a nonnegative remainder, so a lower activation side has the correct direction. “Can an exact computation return a negative margin for a robust network?” Yes, if the computed conservative lower expression is loose.

**Avoid.** “The coefficients pass through division exactly” hides the residual. “Exact integer verification computes the exact minimum” confuses exact arithmetic with exact sets.

**Scientific vulnerability.** Known methodological limitation. One-sided relaxation can lose certificates while the accepted inequality remains valid.

### A08. Can you actually derive the backward convolution without pretending the layer is invertible?

**Concern.** Does the presenter understand why shared pixels matter, including their coefficient signs?

**First principles.** Two formulas use the same grocery price. If one adds it and the other subtracts it, cancel the shared price before taking a worst case. Pretending each formula can choose its own price creates a fictitious loss.

**At the microphone.** CROWN carries an inequality for one objective backward by substitution. A convolution is a sparse affine map with repeated kernel weights. Its transpose collects all contributions to a shared input coordinate. Nothing is inverted. After collection we choose endpoints for the remaining signed coefficients.

**If pressed.** Take three inputs from zero to one and a stride-one filter with taps one and two. The outputs are x₀+2x₁ and x₁+2x₂. Suppose the margin is four plus the first output minus twice the second. Propagating the coefficients one and minus two to the shared input gives two minus two, exactly zero. We can now minimize the remaining expression on the input box. This computation would work even if the two outputs lost information about the three inputs. Padding removes out-of-range terms, stride moves each window origin, and channels introduce more contributions to the same coordinate. In the deployed integer network the collected column then needs the floor, residual and rounding treatment.

**At the board.** W has rows [1,2,0] and [0,1,2]. Wᵀ[1,−2]=[1,2−2,−4]=[1,0,−4]. Independent outputs in [0,3] give 4+0−6=−2; the actual minimum is 4+0−4=0. A tie is possible here. In actual 06267 s4, 19+8 products from two windows at input 3,525 sum to 478,805−1,221,136=−742,331.

**Evidence.** Paper III; v9 9–11, 32–33, 38; HB 16–19, 31. Source L2 loop lines 130–153 and s4 affine chunk 8 lines 67–71. See exercise 4 for the full collected inequality.

**Cross-examination.** “Can the transpose reconstruct the image?” No, it acts on coefficients. “Do intervals always fail?” No. A wide margin can survive independent bounds; failure here comes from optimizing inconsistent copies of x₁.

**Avoid.** “Backward means reverse inference” would require an inverse that need not exist. “Convolution always improves the bound” ignores signs and later relaxations.

**Scientific vulnerability.** No material weakness. The transpose identity is exact for the affine map. Loss of precision enters through other operations or premature abstraction.

### A09. Why do you use an upper ReLU bound when proving a lower score margin?

**Concern.** One reversed inequality can invalidate a certificate even if every multiplication is correct.

**First principles.** If the bill is income minus a cost, an upper estimate of the cost gives a lower estimate of what remains. With a positive coefficient you want a guaranteed floor instead.

**At the microphone.** The direction is determined by the sign in the objective. For a positive coefficient, multiply a lower activation support. For a negative coefficient, multiply an upper support. We check the resulting signed inequality and the actual interval on which it applies.

**If pressed.** If the raw interval crosses zero, ReLU is convex. The chord from (l,0) to (u,u) lies above it; both zero and the line h=r lie below it. On a wholly active or inactive interval the rule simplifies. In the integer two-sided case we propose a slope a′, then compute the minimum of a·ReLU(r)−a′r at l, zero if included, and u. That produces a valid intercept despite rounding the slope. The actual rule also checks applicability to the clamped hidden transfer. For test 06267 the instance uses two proved raw sides for neuron 10. Its generated breakpoint implication admits an arbitrary signed-16 value in that interval, so it tests more than the endpoint numerals.

**At the board.** On [−1,2], h≤2(r+1)/3. Thus −3h≥−2(r+1). At r=−1 the two sides are 0; at r=0 they are 0 and −2; at r=2 both are −6. Substituting h≥0 into −3h to claim −3h≥0 fails at r=2.

**Evidence.** Paper III; v9 10, 14, 31–33, 39; HB 12–15, 32–35. `choose_relu`, `relu_const` and original test `s1_relu_0.c` lines 57–59.

**Cross-examination.** “What if the interval touches the upper saturation plateau?” Use a rule proved for saturation or establish no clipping before applying the two-sided chord. “Who proves the interval?” Its named box or chain sources must close separately.

**Avoid.** “ReLU is convex, so any chord is valid for deployed C” skips the clamp and the interval restrictions.

**Scientific vulnerability.** Potential soundness concern. A wrong sign or out-of-domain rule can invalidate the inequality. The recorded instance checks and correctly linked sides address the specified use.

### A10. Can a positive verified raw margin disappear before the classifier decides?

**Concern.** The deployed output is a signed clamped score. A proof about pre-clamp logits alone can allow a tie.

**First principles.** A scale that reads at most 100 shows 100 for both 103 and 101. You know which object was heavier, but the scale readings no longer tell you.

**At the microphone.** Yes. Clamping is monotone, but it can erase strict order at either rail. We require a positive raw margin and enough information to exclude an upper-rail tie and a lower-rail tie for each rival. The final guarantee concerns the clamped scores.

**If pressed.** In signed 16-bit codes the rails are −32,768 and 32,767. For the upper tie, a sufficient side is target at most 32,767 or rival at most 32,766. For the lower tie, target at least −32,767 or rival at least −32,768 suffices, given a positive integer raw gap. Test 06267 takes both sides from the target. Its independently closed raw target bounds are 2,137 and 4,298. The target lies inside the rails, so a lower rival still compares strictly below it after clamping. The weakest raw lower bound of 584 belongs to one rival. Python must check the referenced logit, side, rule and presence of all competitors.

**At the board.** Top tie: target 32,769, rival 32,768 → both 32,767. Bottom tie: target −32,769, rival −32,770 → both −32,768. The s9 lower value 38,259,089 divided by 65,536 lies strictly between 583 and 584; the actual integer raw gap is therefore at least 584.

**Evidence.** Paper III; v9 14, 34, 37, 39–40; HB 36–40. `chain_close.c` line 65 checks the ceiling; the 005 margin closure names the two target-logit chains.

**Cross-examination.** “Does ESBMC itself check the final Python wiring?” The local terminal C checks arithmetic; the collector checks wiring and rail citations. “Would an argmax tie policy be enough?” The stated theorem requires strict dominance regardless of tie behavior.

**Avoid.** “A positive pre-clamp margin proves the deployed winner” is false at either rail.

**Scientific vulnerability.** Potential soundness concern. The raw-to-clamped implication needs extra premises; the actual manifest supplies them for the reported regions.

### A11. How can you exclude overflow if the pinned run omits the general overflow check?

**Concern.** This probes a possible mismatch between mathematics over integers and actual C execution.

**First principles.** A proof that a thermometer is accurate below 100 degrees tells you nothing about an object at 200. First bound the temperature, then apply the instrument guarantee. Arithmetic lemmas also have domains.

**At the microphone.** We rely on static magnitude envelopes for the deployed accumulators and on separate checks for the certificate arithmetic. The largest reported MAC envelope is 33,948,696,576, below two to the thirty-fifth. Selected overflow-enabled checks corroborate parts of the argument. We do not have an exhaustive independent overflow proof of the entire inference and checker pipeline.

**If pressed.** The inference loop stores format codes in signed containers and widens multiplication and accumulation. For a row the sum of absolute product bounds also bounds any partial sum. That matters because cancellation at the end would hide a dangerous intermediate value. Test 06267's shared rounding lemma casts an arbitrary signed-64 accumulator into a wider type and checks the rounding error. The static bound brings deployed MACs inside that domain. Separate obligations use other coefficients, constants and intermediates and require their own headroom. The pinned solver profile did not enable exhaustive overflow checking. The sampled ablations and native sanitizer exercise provide extra evidence about selected harnesses. A 64-bit alternative also needs its rounding intermediates, casts, compiler and correspondence justified.

**At the board.** 2³⁵=34,359,738,368 > 33,948,696,576. In contrast 2³¹−1=2,147,483,647 is below that conservative envelope. This comparison supports wider headroom. An upper bound beyond 32-bit range alone does not prove a concrete overflowing execution.

**Evidence.** Paper III–IV, VI; v9 38, 47; HB 10, 35, 43. Box `accumulator_safety`, shared rounding C lines 47–49 and recorded flag/sanitizer samples.

**Cross-examination.** “Would a signed-64 MAC be enough?” Numerically the documented MAC envelopes fit. Changing source or compiler flags calls for a fresh correspondence and bounds analysis. “What if a signed C expression overflows before widening?” The subsequent cast cannot repair it; inspect operand casts and every intermediate.

**Avoid.** “Using int128 proves there is no overflow” omits both a range argument and the widths in which expressions are actually evaluated.

**Scientific vulnerability.** Incomplete verification evidence. Static all-row envelopes and sampled independent checks support the conditional argument; a global independent C proof remains open.

### A12. Why should we care about a method that certified only one or two of eighty regions?

**Concern.** The audience wants a scientific conclusion that survives low coverage and an honest account of what failed.

**First principles.** A test that can confirm a condition can have many undecided cases. Counting confirmations tells you how often you obtained evidence with that procedure. It does not reveal the truth in the undecided cases.

**At the microphone.** The primary yield was one of eighty, rising to two after a disclosed rerun. That is low coverage. Its value is showing a complete source-linked proof for specific regions and measuring where this implementation stops. It gives little support for using this checker as a broad certification service today.

**If pressed.** Keep the 80 drawn regions as the denominator. Eight centers already had the wrong true-class decision. Among the 72 initially correct centers, 54 failed the margin screen and 18 had positive candidates. Of those 18, one completed in the primary campaign and two in the final ledger. The two barriers call for different remedies: a tighter bound can help a negative screen; cheaper checks can help an unfinished positive candidate. Neither remedy was shown to resolve the rest. An unknown region may be robust or contain a true violating input. There was no dedicated falsification campaign. This experiment measures end-to-end proof yield and identifies costs; it cannot estimate the prevalence of actual robustness from successful proofs alone.

**At the board.** Final ledger: 8+54+16+2=80. Primary: 8+54+17+1=80. Even if every existing positive screen completed successfully, the present screen would admit at most 18/80=22.5% of this draw.

**Evidence.** Paper Table III, V-A; v9 19, 23, 35, 41–42; HB 50–53, 58. Both original campaign outcome ledgers.

**Cross-examination.** “How do you know the 54 are robust?” We do not. “Can a negative lower bound coexist with true robustness?” HB's three-byte example has independent lower bound −1 and a tight relational bound +1. That demonstrates a mechanism, not the ground truth on 54 images.

**Avoid.** “Two out of two candidates passed” suppresses 16 unfinished positive candidates and 62 additional drawn cases.

**Scientific vulnerability.** Experimental limitation. Low proof yield is established. Generalizing practical coverage or true robustness requires different evidence.

### A13. Did the rerun turn a preregistered failure into a post-hoc success?

**Concern.** This is a question about selection, stopping and reproducibility. A correct proof on a retried image does not make the retry part of the original experiment.

**First principles.** Giving an interrupted exam a second sitting can change the completion rate even if every question stays the same. Report what happened on each sitting and who was offered the second one.

**At the microphone.** The primary result stays one of eighty. The later report uses the same 80 images, candidates and per-call limits. All 17 primary checker aborts have updated attempt records. One completed after a resource change; the other 16 remained inconclusive. Both rates belong in the answer.

**If pressed.** The original protocol records amendments to job concurrency under host memory pressure. Changing parallelism can determine whether a job finishes under a free-memory guard even when its mathematical question is unchanged. Image 04083 reused completed L0–L3 shards. Its L4 shard had two saved aborts and subsequently completed 2,720 checks at four jobs. The aggregate rechecked the hashes for 50,851 harnesses. The final ledger and the corrected November audit supersede an earlier partial checkpoint suggesting eleven retries were pending. This reduces concern about cherry-picking one convenient image for a second try. It does not erase the additional resource opportunity, produce a clean randomized scheduling experiment, or justify replacing the original rate.

**At the board.** Compare drawn ordinal 015 in the two ledgers; its state goes from checker-inconclusive to verified. For the other 16 primary aborts the final status is still checker-inconclusive. The number of nominally wrong or finder-inconclusive cases does not move.

**Evidence.** Paper Table III; v9 19, 42; HB 50, 53. Protocol amendments, 005/015 aggregates, two ledgers and `camera_ready_review_evidence.md` `2 reconciled against the drive.

**Cross-examination.** “Why didn't you finish the other 16?” Their resource-limited reattempts also stopped. “Is the 2/80 biased?” It describes the disclosed procedure with retries. It would overstate the original completion rate if presented as the preregistered result.

**Avoid.** “Eleven were never retried” repeats an interim note. “Changing jobs cannot affect results” confuses formula truth with resource-limited completion.

**Scientific vulnerability.** Experimental limitation. The historical stopping conditions vary. The archived attempt history and dual reporting make the distinction inspectable.

### A14. Why did fixed point lose to floating point on the Cortex-A73? What did you actually measure?

**Concern.** The skeptical engineer wants a measured observation separated from an explanation of its cause.

**First principles.** Carrying a smaller parcel saves weight. If the handler must perform extra operations on each parcel, the route may still take longer. That analogy suggests a mechanism; it does not measure time spent on any individual operation.

**At the microphone.** On this board the three-pass median was 21.99 ms for float, 31.67 for the reference integer build and 27.75 for compact integer. The integer loop implements a wide product and carry chain. That makes the ordering plausible. We did not measure cycles per instruction or compare optimized inference runtimes.

**If pressed.** All three executables ran natively on the same AAOS board with one thread restricted to the Cortex-A73 cluster. The inspected inner loops were scalar. The floating MAC loop has six instructions per weight; the integer loops have ten, including low- and high-half multiply plus carry. Compact storage improved board latency relative to the int64 reference, yet its median remained above float. On the x86 host the ranking reversed for compact versus float, 1.99 versus 2.38 ms. Cache behavior, instruction throughput, frequency and scheduling can influence latency. Static instruction counts alone do not distinguish these effects. The measured claim therefore describes these builds, workloads and platform.

**At the board.** Compact/reference board speed ratio in time units is 27.75/31.67≈0.88. Against float, 27.75/21.99≈1.26. The six-to-ten instruction ratio is 1.67; treating that as a time prediction would conflict with the measurement.

**Evidence.** Paper V-C/D; v9 21–22, 30, 44–45; HB 54. Board JSONL three-pass rows; `loops.txt` and binary disassembly, supplementary inspection.

**Cross-examination.** “Can SIMD reverse this result?” Possibly. We measured scalar loops. “Can you blame int128 alone?” It is visible in the code and assembly. Estimating its causal share needs matched variants and measurements at controlled settings.

**Avoid.** “Integer inference is intrinsically slower” ignores the host reversal and optimized implementations. “The ten instructions explain all of the slowdown” claims an unmeasured attribution.

**Scientific vulnerability.** Experimental limitation. Native measurements establish the ordering here; an optimized-runtime comparison and causal ablation are open.

### A15. All these techniques already exist. What exactly is your scientific contribution?

**Concern.** The committee is inviting you to separate a research contribution from a priority claim or an unmeasured performance claim.

**First principles.** A new measuring instrument can be worth reporting even when every component is familiar. Its contribution depends on the question it lets you answer, the calibration you can show and the limits revealed by using it.

**At the microphone.** Our contribution is a deployment-linked verification method and its characterization on one fixed CNN. We export integer margin derivations, turn them into inspectable C obligations, bind them to a reference source and measure native executions. We report both successful regions and substantial limits in proof yield and cost.

**If pressed.** CROWN already propagates objective bounds. DeepPoly preserves symbolic relationships. QNNVerifier already reasons about finite-word-length implementations, and proof-producing neural verifiers already exist. Our specific work is the signed integer treatment of the chosen rounded and saturated CNN, packaging the needed facts and checks, and connecting that source-level argument to a measured native deployment. The experimental contribution includes a fixed 80-region denominator, separate finder and checker failures, disclosed reruns and host-to-board output parity. This is a methodological and implementation contribution with empirical findings. The results do not isolate the effect of any single idea or rank us against tools that were never run under matched semantics and limits.

**At the board.** Ask three different questions about one classifier: Does its label stay fixed in this byte box? How far are quantized scores from float scores? Which bit widths should be chosen? A demonstration that answers one does not automatically answer the others. The prior-work guide below gives the exact objectives.

**Evidence.** Paper I–II, Table I, V–VI; v9 6, 24, 36, 46; HB 55. Primary method references in the comparison section, including QNNVerifier and proof production for Marabou.

**Cross-examination.** “Is this proof-carrying code?” We share the producer/checker idea. We do not ship a binary proof checked against a consumer's formal machine-code policy. “Did your integration outperform an alternative?” The study provides no controlled inter-tool comparison.

**Avoid.** “First certified QNN,” “first independent checker,” and “faster than MILP” each require evidence outside this study.

**Scientific vulnerability.** No material weakness in the narrow contribution. Claims of algorithmic priority or competitive superiority would be unsupported.

## Priority B — Advanced questions

### B16. Is a one-byte perturbation an automotive threat model?

**Concern.** An exact mathematical property can have limited physical relevance.

**First principles.** Change each channel by a single tick on the resized digital image. Moving a sign one pixel could change many ticks at once.

**At the microphone.** It is a well-defined digital sensitivity test. It lets us reason about every simultaneous one-code variation after resizing. We did not characterize physical lighting, distance, occlusion or camera processing as movements inside that region.

**If pressed.** The post-resize interface matters twice. First, the input space is an array of 32×32×3 bytes. Second, normalization by 256 followed by Q7.8 encoding makes each byte equal to its input code. The box is clipped at zero and 255 and has up to three choices per coordinate. Quantifying over that large finite set has mathematical content even though its amplitude is small. For a physical interpretation one would need a model taking sensor changes through optics, acquisition and preprocessing to the resized array. The presentation's physical sign example motivates sensitivity; it does not demonstrate that those changes fall in the verified box.

**At the board.** For a channel at 254 the set is {253,254,255}; for 255 it is {254,255}. Moving a black edge to a white pixel can change 0 to 255, far outside radius one.

**Evidence.** Paper III-A, IV-A, VI; v9 4, 7, 29, 34, 45; HB 5–6, 41. Test byte encoder and nonvacuity records.

**Cross-examination.** “Does every combination represent a realizable camera frame?” Physical realizability is unnecessary for the byte theorem. It would matter for estimating operational frequency or physical coverage.

**Avoid.** “Robust to real-world sign attacks” extends beyond the specified interface.

**Scientific vulnerability.** Known methodological limitation. The digital domain is precise; its physical applicability is uncharacterized.

### B17. How can an image be certified after ESBMC has already returned FAILED?

**Concern.** A contradiction would exist if a failed obligation and a successful theorem asserted the same proposition on the same domain.

**First principles.** Knowing that a rectangle contains a bad point tells you little about a diagonal line inside it. The network can reach the line while interval arithmetic admits the entire rectangle.

**At the microphone.** A failed box margin check can have a witness in a relaxed intermediate box. For each successful image there were 42 optional margin failures and 42 associated abstract-witness failures. The required block checks passed and the relational proof closed all 42 margins. No concrete violating byte image was reported.

**If pressed.** Read the assertion before interpreting its verdict. The box block checks transfer endpoints and phase tags. A later optional test compares target and rival using independent ranges. Choosing their worst endpoints independently can create a pair that no input realizes. A counterexample to that optional assertion explains why this proof route stops. The relational calculation uses a common input and can recover dependencies discarded by the box. Conversely, if an admissible resized image evaluated on the actual source violates strict true-class order, that is a real refutation and cannot coexist with a valid certificate for the same assumptions. Resource exhaustion provides neither kind of witness.

**At the board.** Let scores be x+1 and x with x∈{0,1}. Separate ranges meet at 1, suggesting a tie. At x=0 the scores are (1,0); at x=1 they are (2,1). The true gap is always one.

**Evidence.** Paper V-A unrestricted FAILED wording and Table IV footnote; v9 16, 35, 39–41; HB 25–26, 56–57. `box/proof/proof_summary.json` required flags.

**Cross-examination.** “Why say zero counterexamples?” Specify zero concrete solver-generated byte counterexamples and acknowledge the recorded optional failures and eight incorrect centers.

**Avoid.** “No ESBMC obligation failed” conflicts with the original per-obligation ledger.

**Scientific vulnerability.** Demonstrated technical defect in the unqualified reporting sentence. The optional failures themselves do not contradict the relational certificates.

### B18. How can bounded model checking support a universal statement?

**Concern.** A finite unwind can miss executions. A vacuous assumption can make an assertion pass trivially.

**First principles.** To prove every allowed value passes, ask whether any allowed value fails. This succeeds only if your search formula actually includes all behaviors you meant to discuss.

**At the microphone.** ESBMC seeks an execution satisfying the harness assumptions and violating its assertion. If the finite harness is fully represented and the violation is unsatisfiable, the assertion holds for all admitted values. The network-level quantifier then follows by composing the local propositions.

**If pressed.** Start with assumptions A, bounded C semantics T and assertion G. The violation query is A and T and the negation of G. For a deterministic product this can simplify to a ground contradiction. For a signed symbolic accumulator there are many possible assignments. Fixed loops need sufficient unrolling or a justified bound; the property also needs the right nondeterministic inputs, ranges and semantics. Check that the region is nonempty and that the actual preceding computation implies its assumptions. A sound verdict on an unrelated or vacuous domain establishes only that restricted formula. It cannot repair a missing input case.

**At the board.** If x is an integer in [0,2] and a loop adds x twice, violating 2x≤4 requires x>2. The assumptions exclude it. Unwinding only once would omit part of the intended computation.

**Evidence.** Paper III-B/C; v9 12, 31, 33, 39; HB 24, 26, 35. Shared rounding, box encoder and nonvacuity harnesses.

**Cross-examination.** “Is an UNKNOWN a weak proof?” No. It authorizes no local fact. A verified shard that depends on an unclosed shard likewise cannot authorize an image.

**Avoid.** “UNSAT for the harness proves all program executions” omits the translation, domain and unwinding conditions.

**Scientific vulnerability.** Trusted assumption. Solver and front-end semantics, sufficient unwinding and appropriate assumptions are necessary.

### B19. Why approximately fifty thousand calls? Why not put an entire certificate in one harness?

**Concern.** The critic wants to know whether batching is principled, and how much cost is an engineering choice.

**First principles.** A class proof asks 42 final questions. Each answer uses lemmas and facts with proofs of their own. One question at the output can require many earlier computations.

**At the microphone.** In 06267 there are 3,348 chains, each potentially spanning several layers and containing large coefficient vectors. The checker splits affine and activation work, then checks closure. This controls per-call size and enables reuse and restart. It also incurs considerable startup and repeated processing cost.

**If pressed.** The unit in Table IV is a harness invocation, not a neuron, margin or input point. A shared rounding lemma can serve many steps, whereas each new signed objective induces distinct products and coefficients. A wide affine step becomes several C chunks and a separate check for its intercept. Multiple roots can depend on the same proved internal side. A larger harness might save process overhead but enlarge the symbolic or unwound program and increase peak memory. The experiment does not identify an optimal granularity or separately time solver startup. A fair batching study would hold the certificate, semantics and coverage constant and measure elapsed, aggregate memory and failures.

**At the board.** There are 60 records for the illustrated 40–38 root, 2,647 checks in L4 and 48,871 across its image. Treating 42×60 as the total drops other objectives and their supporting internal chains.

**Evidence.** Paper Table IV; v9 20, 35, 39, 43; HB 37, 51–53. `check_l4/check_summary.json` and complete summaries.

**Cross-examination.** “Would one big ground checker work?” It could stream the arithmetic without building one large SMT formula. That is an alternative to benchmark; see A03.

**Avoid.** “Every call is fundamentally necessary” confuses the obligations' logic with their packaging.

**Scientific vulnerability.** Known methodological limitation. The cost of this partitioning is measured, while its position on a throughput–memory tradeoff remains unknown.

### B20. Can you claim a speedup over direct ESBMC when even the builds and properties differ?

**Concern.** An uncontrolled comparator can support a feasibility observation but cannot isolate causal performance.

**First principles.** Two road trips with different routes, vehicles and cargo do not yield a clean estimate of one engine's advantage.

**At the microphone.** No quantified speedup follows from this comparison. The direct compact full-network interval query timed out on a concrete validation input. The decomposed reference-C method closed two test-region margin certificates. These are informative feasibility results under their own configurations.

**If pressed.** The direct case used validation image 3652. The full query with Z3 timed out at 600 seconds. With Bitwuzla, 24 L0 outputs and 12 free bytes completed in 186 seconds, but a larger subquery ran out of memory. The composed test cases use the int64 reference, integer chains, ESBMC/Z3 and a strict margin on full digital neighborhoods. Solver, image, program variant, property, resource aggregation and input freedom can all matter. An apples-to-apples study would start with the same pinned reference, identity of inputs, properties, resource limits and reporting of censored outcomes. Division by a timeout would still be invalid as a measured runtime ratio.

**At the board.** A recorded timeout at 600 s means completion time was unobserved by that cutoff. It does not mean the direct method completed in 600 s. Likewise 42,541 summed call-seconds is not campaign wall time.

**Evidence.** Paper IV-B, Table IV; v9 20, 35, 43; HB 51–53. Direct baseline records summarized in the camera-ready review.

**Cross-examination.** “Does the full timeout mean monolithic BMC can never work?” It describes this encoding, program and budget. It supplies no impossibility theorem.

**Avoid.** “Decomposition was N times faster” lacks a matched denominator and two observed completion times.

**Scientific vulnerability.** Experimental limitation. Confounding limits comparative inference while the individual outcomes remain reportable.

### B21. What evidence points to finder imprecision rather than genuinely fragile images?

**Concern.** An unsuccessful proof is compatible with two very different realities.

**First principles.** A lower estimate of −5 for an account balance could mean debt, or just that your estimate is five dollars too pessimistic. You need a witness or a tighter valid bound.

**At the microphone.** We cannot label the 54 test regions robust from negative screens. We do have direct evidence that relaxation loses precision in validation diagnostics. A tighter candidate can raise a bound on the same network without changing any concrete output.

**If pressed.** A lower bound is a one-sided statement. When it stays below the strict threshold it permits either outcome. Unstable activations, independent intermediate sides and the signed rounding budget can produce slack. Later diagnostics evaluated controls where the input was fixed and compared loss under fresh versus inherited bounds. Validation image 016's competitor-5 lower bound improved from −876 to −647 under slope and intermediate-bound changes. That is evidence that the earlier surrogate was loose for that objective. It is still negative, pertains to validation, and supplies no positive margin certificate for that image or any of the 54 test regions. A concrete violating input could settle a particular negative case the other way.

**At the board.** If the true minimum is +2, bounds −5 and −1 are both valid. Improving from −5 to −1 shows the old lower estimate had slack, while the new estimate still cannot certify strict positivity.

**Evidence.** Paper V-A and VI; v9 23, 41; HB 50, 58. Separate P3b/P3c validation reports and original test screen outcomes.

**Cross-examination.** “Did a matched attack search find nothing?” No dedicated falsification campaign was reported. Zero solver-generated concrete counterexamples is a distinct observation.

**Avoid.** “The 54 are just false negatives” asserts ground truth that the data never establish.

**Scientific vulnerability.** Unresolved question requiring further investigation. The method's possible slack is established, the true status of each unresolved test region is open.

### B22. Why not use α-CROWN, β-CROWN or branch-and-bound?

**Concern.** A more effective search might improve yield, but only if its output still fits the deployed integer proof rules.

**First principles.** If one straight line sits too far under a curve, adjust the line or cut the domain into pieces. Each new piece now needs its own valid guarantee.

**At the microphone.** Optimizing slopes or splitting domains is a credible way to improve precision. Our campaign used a fixed integer certificate language. To transfer a stronger search we would need certified supports for the rounded and clamped computation, plus proof that any split children cover the original region.

**If pressed.** Optimized backward methods tune relaxation parameters for an objective. Beta-CROWN can carry constraints introduced by neuron splits into bound propagation. A branch-and-bound procedure can revisit unstable phases or partition the input. Its completeness depends on the semantics, split rules and termination conditions. A result on a real-valued reference cannot simply be reused for our scaled integer rows. The search itself could remain untrusted if a separate checker verified every exported integer inequality and branch coverage. More branches can raise checking cost, which already stopped positive candidates. The present study offers neither a matched accuracy comparison nor a demonstrated speed advantage against these methods.

**At the board.** A byte coordinate in {14,15,16} can split into {14,15} and {16}. With bounds −644 and −646 the parent accepts only the minimum, −646. One successful child would never suffice.

**Evidence.** Paper II, VI; v9 23, 33, 41, 43; HB 58. Validation partition pilot; original optimized-bound and β-CROWN papers in the comparison guide.

**Cross-examination.** “Would a better real-valued bound be useless?” It could guide search. It would still need a justified transfer or a checked integer candidate to support the source claim.

**Avoid.** “Branch-and-bound would certify all cases in practice” ignores finite resources and arithmetic mismatch.

**Scientific vulnerability.** Known methodological limitation. The original search is incomplete and performance against stronger matched search remains unmeasured.

### B23. How should I interpret a confidence interval computed from one success in eighty?

**Concern.** What population and what success mechanism does this estimate describe?

**First principles.** Draw another 80 signs and the number your procedure finishes can change. The interval reflects uncertainty about that frequency. The proof for one particular sign has no corresponding percentage of truth.

**At the microphone.** The reported Wilson interval describes sampling uncertainty for certification yield on this seeded test draw under the stated procedure. It is wide: 0.2–6.7% for 1/80 and 0.7–8.7% for 2/80. It does not estimate the confidence of an individual proof.

**If pressed.** The 80 were drawn after a seeded shuffle of the official test index without replacement. The protocol fixes the budget and outcome categories; this is a resource-bounded study rather than a demonstrated power calculation for small rate differences. Use all 80 because wrong centers and interrupted checks were part of that design. A Wilson score interval is a binomial-style descriptive approximation here; it does not account for host scheduling changes, correlation across similar signs or shift to a new vehicle camera. The primary and amended proportions are paired outcomes on the same sample. Treating their intervals as independent evidence of an algorithmic improvement would overinterpret the design.

**At the board.** 1/80=0.0125 and 2/80=0.025. Conditioning on the 72 initially correct centers gives 1/72 and 2/72, a different descriptive question. Neither is an estimate of the fraction of robust regions without a complete decision procedure.

**Evidence.** Paper IV, Table III; v9 18–19, 41–42; HB 50. Seed 20260925 and draw order appear in the frozen protocol.

**Cross-examination.** “Was 80 enough for a stable general claim?” No precise general rate or class-by-class effect follows. Report uncertainty and the study's limited sample and setting.

**Avoid.** “With 95% probability this certificate is correct” confuses sampling uncertainty with a logical implication.

**Scientific vulnerability.** Experimental limitation. Limited sample size, incomplete checking and a resource-dependent procedure constrain inference.

### B24. Why choose Q7.8 yet store parameters in int64 and accumulate in int128?

**Concern.** The mathematical format, storage and evaluation width can be mistaken for one choice.

**First principles.** A value limited to 16 bits can sit in a larger box. Multiplying two such values and adding many products can require a larger box still.

**At the microphone.** Q7.8 was the fixed global format that met our validation gate. It defines 16-bit signed codes with eight fractional bits. The reference source stores codes in int64 containers and accumulates wide products. Storage width and the numerical precision of the deployed classifier are different decisions.

**If pressed.** The represented real value is an integer code divided by 256. Its smallest step is 1/256 and its endpoints are −128 and 127.99609375. Intermediate dot products live at a different scale until the single rescale and bias addition. A wider container makes the chosen C implementation straightforward to inspect but carries a memory and potentially a performance cost. The compact int16 implementation changes storage and was benchmarked separately. Validation accuracies of Q3.4 and Q7.8 were 80.75% and 90.24% against a 90% threshold. This justifies the reported choice within the candidates considered; it does not prove a minimum necessary width or explore optimized mixed precision.

**At the board.** 307,211 stored parameter values × 2 bytes = 614,422 bytes of compact parameter values alone. A program's peak RSS also includes code, buffers, stack and other mapped pages.

**Evidence.** Paper III–IV, V-C; v9 8, 18, 34, 38, 44; HB 8–10, 50, 54. Generated reference and compact sources, validation selection record.

**Cross-examination.** “Could int64 accumulation be sufficient?” The documented static MAC bound fits; inspect rounding, casts, bias and all intermediates and bind any new implementation as in A11.

**Avoid.** “Q7.8 means all C temporaries are int16” confuses stored values with arithmetic intermediates.

**Scientific vulnerability.** Known methodological limitation. A single selected format and reference implementation limit conclusions about the design space.

### B25. Does Android Automotive OS play any formal role here?

**Concern.** Does the automotive setting advance the research or merely decorate a generic example?

**First principles.** A calculator can be tested inside a vehicle without proving the brakes. The setting answers whether the tested implementation ran and what it cost there.

**At the microphone.** AAOS supplied the target environment on a Khadas VIM3. We ran native AArch64 executables and measured outputs, latency and resident memory. The formal property concerns the reference classifier source. No vehicle API, HAL, scheduling property or control function was part of that proof.

**If pressed.** The program starts with a resized image and ends with class scores. The board experiment shows that the tested source workflow could be built and exercised natively in an automotive Android environment. Host-to-board output agreement and measured costs are useful integration facts. They provide no model of image capture, vehicle services, deadlines, driver action or hazard mitigation. A functional-safety claim would require system requirements, hazards, allocation, timing and assurance evidence at several interfaces. Even a universal classifier source proof on these byte boxes would be only one premise in that argument. Saying so explains precisely what the deployment evaluation contributes.

**At the board.** A delay that exceeds a vehicle's deadline can be hazardous while every computed logit is numerically correct. No deadline or worst-case schedule appears in the local robustness theorem.

**Evidence.** Paper IV-C, V-C/D, VI; v9 15, 21, 44–45; HB 41–43, 54. Original board properties and benchmark logs.

**Cross-examination.** “Did it exercise Android's automotive HAL?” The native benchmark used no automotive-specific API or HAL. The OS and hardware make the measurement specific, but are outside the proof.

**Avoid.** “Formally verified automotive perception pipeline” adds unmodeled components and properties.

**Scientific vulnerability.** Known methodological limitation. Native execution is directly observed; whole-system automotive safety lies outside the specified research question.

### B26. If every logit matched on the board, why withhold certification from the compact executable?

**Concern.** The audience is testing the difference between a finite comparison and a universal equivalence result.

**First principles.** Two functions can match on every item in a test file and differ on one value the file never contains.

**At the microphone.** Both integer builds matched all 43 host-reference logits for each of 7,830 validation images. That is strong empirical fidelity. The certified artifact is the pinned reference C. Applying its theorem to another source or executable would require a correspondence argument covering every admitted input.

**If pressed.** Exact numerical comparison is more informative than agreeing on a winning class because it can reveal changes hidden by argmax. It remains finite. The compact C uses a different storage representation and a different file digest. The build introduces compiler, runtime and hardware semantics below the source theorem. The validation corpus is also a different population from the many byte arrays in a certified neighborhood. A way to transfer the result would be to prove that each corresponding step preserves the output codes for all reachable states under the target implementation. Source-to-source equivalence would strengthen the compact-source claim; source-to-binary correctness is a further boundary.

**At the board.** 7,830×43=336,690 compared integer logit values per fixed-point build in the one-pass corpus check. This number counts comparisons, not distinct certified regions.

**Evidence.** Paper V-D, VI; v9 17, 44–45, 48; HB 42–43, 54. Board JSONL comparison fields and the reference/compact source digests.

**Cross-examination.** “Why wasn't the compact build independently certified?” The reported campaign and binding targeted the reference source. The compact build supplied the deployment comparison. The records do not establish an independent compact proof or that one was infeasible.

**Avoid.** “Zero mismatches proves binary equivalence” changes a finite sample into a universal claim.

**Scientific vulnerability.** Incomplete verification evidence for transfer. The original reference-source result does not require such a transfer.

### B27. Why not use an optimized runtime or SIMD and measure the integer speedup people actually want?

**Concern.** Is the performance baseline representative of modern inference software?

**First principles.** Making two numerical implementations easy to compare on the board and finding the fastest implementation on the board are different experiments.

**At the microphone.** We compared the generated native implementations under the documented workload. The compiled MAC loops were scalar. That answers how these artifacts performed. It leaves open how a tuned integer kernel or optimized inference runtime would perform with equivalent arithmetic.

**If pressed.** An optimized runtime might fuse operations, change accumulation width, alter rounding placement or introduce a different quantization scheme. Any of those changes can break direct transfer of the source result; optimization itself is compatible with verification if a correspondence proof is supplied. The current experiment did not control for vectorization across alternative libraries or measure an ablation of wide arithmetic. There is also meaningful information in the compact improvement over the reference: narrowing storage reduced memory and improved latency on the board, but float was still faster there. On the host the compact build beat float. This bounds how widely one can generalize the observed ranking.

**At the board.** R(0.5)+R(0.5)=2, while R(0.5+0.5)=1 for round-half-away. A fused or rearranged kernel must preserve the actual rounding points before inheriting a proof about integer logits.

**Evidence.** Paper IV-C, V-C, VI; v9 22, 30, 44–45; HB 20, 54. Archived scalar disassembly and native timings.

**Cross-examination.** “Does this make the board measurements useless?” They characterize reproducible particular artifacts and expose costs the next design must confront. They do not rank inference libraries.

**Avoid.** “No optimized runtime can preserve the semantics” would require an impossibility proof.

**Scientific vulnerability.** Experimental limitation. No optimized-backend comparison or controlled causal ablation was reported.

### B28. Do the interval-analysis flags make ESBMC's verdicts circular?

**Concern.** A solver-side abstract interpreter can be confused with the paper's neural interval boxes, or its correctness silently assumed.

**First principles.** A compiler simplifying an expression and your program using an approximate range are different operations. Both have to respect the values they claim to cover.

**At the microphone.** The neural boxes are explicit facts in the certificate. ESBMC's interval analysis and simplification are part of the pinned checking profile. We trust their soundness. Later sampled runs without those flags reached the same verdicts on 66 pilot obligations, which is corroboration for that sample.

**If pressed.** A sound solver simplification may eliminate an impossible case while preserving the truth of the verification condition. It does not repair a false network assumption or create the internal source fact needed by a candidate. The ablation included 29 shared lemmas, activation and affine chunks, and symbolic box obligations. A separate 32-check selection used overflow checking as well; other recorded trials include a ground chunk hitting its memory limit under the stronger configuration. Those observations illustrate both local agreement and resource sensitivity. There was no complete replay of both test certificates without the flags. One must name the pinned tool profile when stating the result.

**At the board.** Consider x∈[0,2] and an assertion x≤3. Interval simplification might discharge it immediately. If a translator incorrectly constrained an actual x=5 to the smaller domain, any correct solver could then report success on the wrong formula.

**Evidence.** Paper IV-B, VI; v9 31, 40, 47; HB 24, 43, 57. Roundtable ablation logs and original paper-Z3 command records.

**Cross-examination.** “Would dropping the flags remove all trust?” No. The C front end, translation and proof composition would remain. A changed profile can also change whether a bounded run finishes.

**Avoid.** “All test obligations were independently rechecked without interval analysis” confuses a pilot sample with the full test ledger.

**Scientific vulnerability.** Trusted assumption. The recorded configuration is part of the evidence; the available ablation covers a subset.

## Priority C — Specialist follow-ups

### C29. How do two endpoint calculations establish a bound on an entire input box?

**Concern.** Replaying concrete corners is insufficient for an arbitrary nonlinear function.

**First principles.** If every added kilogram makes a sum increase, its extreme occurs at an endpoint. A negative coefficient reverses which endpoint to choose for that term.

**At the microphone.** Each affine row has known weight signs. We construct its minimizing and maximizing corner term by term and check the rounded, biased endpoints. Scalar monotonicity and valid input intervals extend the endpoint results to every admissible vector for that row.

**If pressed.** For a nonnegative weight use the lower coordinate at the minimum; for a negative weight use the upper coordinate. Sum these signed termwise bounds. The row then rounds once, adds bias, clamps and applies hidden ReLU. These transfers are nondecreasing on their justified arithmetic domains. The resulting interval encloses the row even though different rows can reach their endpoints at incompatible input points. Block 0 for test 06267 records hidden side 454 for L0 neuron 3. A strictly positive post-ReLU lower side below the upper rail implies a raw lower side of at least that value. A lower side of zero would not justify the same inference.

**At the board.** For 2x−3y with x∈[1,2], y∈[0,4], the minimum is 2×1−3×4=−10 and the maximum 2×2−3×0=4.

**Evidence.** Paper III; v9 16, 37–39; HB 25–26. `layer_0_block_0_2dd1edda3a463819.c`, rounding/clamp monotonicity and bridge files.

**Cross-examination.** “Does one image simultaneously achieve all lower endpoints?” It need not. That is exactly where a multi-row independent box loses information.

**Avoid.** “Two test inputs establish robustness” would require a proof of coordinate monotonicity and coverage for the function in question.

**Scientific vulnerability.** No material weakness in the row theorem under its hypotheses. Its combination across rows can lose precision.

### C30. Could the source chain be correct while an assertion saying ‘coefficient link’ proves nothing?

**Concern.** The question targets a specific kind of common-mode error in proof translation.

**First principles.** Writing “same person” on two envelopes does not check their addresses. Someone must compare the addresses before the label is trusted.

**At the microphone.** Yes. In the terminal C harness some coefficient links appear as assert(1), because Python already compared the arrays. ESBMC verifies the emitted Boolean; the meaningful comparison happened in Python. The later audit improved structural checks, but semantic linkage remains trusted.

**If pressed.** The distinction is visible in the same file. The final line compares 584 with a ceiling computed from the terminal scaled bound; that is a genuine ground arithmetic check. Earlier lines restate precomputed coefficient-link results. Equality of constants also does not entail identity of a neuron or side. P1 tests included a fact citing a different neuron's chain, a missing competitor, a skipped traversal step and a mismatched clamp reference. Those mutations are informative about the corrected implementation. They do not establish a theorem that every possible translation preserves its intended meaning or that all old results automatically inherit the new checker.

**At the board.** If facts “L3[10]≥4” and “L3[11]≥4” share the literal 4, a bound-value equality can hold even if the wrong neuron is cited. A typed reference check must reject the substitution.

**Evidence.** Paper III, VI; v9 17, 39–40; HB 37–43. Original `chain_close.c` lines 47–65; P1 mutations and trust list.

**Cross-examination.** “What would supply stronger assurance?” An independently specified checker could reparse both signed vectors and source identities, recompute each inference, and reject missing or extraneous steps.

**Avoid.** “Every interstep link was independently checked in C” conflicts with the generated literal.

**Scientific vulnerability.** Potential soundness concern. A wrong graph or translation can make local arithmetic irrelevant; structural audit is evidence for the saved artifacts.

### C31. Why put a rounding penalty in the constant if the coefficient division has zero remainder?

**Concern.** Two different rounding operations are being conflated.

**First principles.** Splitting an accounting total exactly does not reverse an earlier rounding of each purchase. The two errors enter at different times.

**At the microphone.** The remainder belongs to dividing the transposed coefficient by 256. The rounding penalty belongs to inference, where each output row rounds its dot product separately. Either can vanish while the other is present.

**If pressed.** Let n be an integer accumulator. Round-half-away gives an error e=256R(n/256)−n with absolute value at most 128. Multiplication by a signed coefficient a contributes ae, which is bounded below by −128|a|. Add such estimates before dividing by 256. Separately, g=256q+ρ gives a nonnegative residual times the predecessor activation. At step zero of the real margin, both signed coefficients are multiples of 65,536, so every g is divisible by 256. But two independently rounded logits still enter the difference, so the rounding charge survives. The choice is conservative because opposite worst errors may not co-occur.

**At the board.** For 06267 s0, ρ=0, ||a||₁=131,072 and 128||a||₁=16,777,216. Bias contribution 393,216 minus 16,777,216/256=65,536 gives new constant 327,680.

**Evidence.** Paper III; v9 8, 14, 28, 38; HB 29–30, 35. `run_chain` and original s0 affine close.

**Cross-examination.** “Could we tighten the penalty?” A checked correlation between individual rounding errors could do so. Without that extra fact, independent signed worst-case bounds are safe.

**Avoid.** “Zero remainder means no rounding occurred during inference” confuses two distinct quantities.

**Scientific vulnerability.** No material weakness. The conservative charge is mathematically justified and may lower yield.

### C32. Which ‘second convolution’ is expensive, and does that tell you how the method scales?

**Concern.** Layer numbering can obscure what the timing instrument actually measures.

**First principles.** A file labelled “third floor repairs” can include work on pipes coming from lower floors. An owning shard can include backwards steps through earlier layers.

**At the microphone.** Our zero-based L2 is the third convolution. It owns the dominant shard on these two certified images. Its checks include backward dependencies on earlier layers. Those timings describe proof work owned by that shard, not the forward latency of one convolution.

**If pressed.** For 06267 L2 owns 26,701 calls and 23,959.36 summed seconds, about 56.3% of the reported total. For 04083 it owns 27,994 calls and 43,102.91 summed seconds, about 58.5%. L1 is the second convolution under one-based counting and has far smaller totals. Large active coefficient supports, unstable activations and many internal side objectives are plausible contributors; the logs do not isolate their individual effects. A larger network could change support patterns, facts, candidate success and memory pressure in different directions. There is no controlled depth, resolution or width sweep supporting a general scaling law.

**At the board.** For 06267, 23,959.36/42,540.58≈0.563. The 4,735 L1 calls on the same image are a different row. Label the layer index and the measured unit aloud.

**Evidence.** Paper Table IV; v9 35, 43; HB 51–53; original 005/015 `check_l2/check_summary.json` and complete summaries. Slide 43 cost-per-term diagnostics have their own scope.

**Cross-examination.** “What if I double only the input resolution?” Receptive fields, tensor sizes, supports and memory can change. We cannot predict a multiplier from two fixed-image measurements.

**Avoid.** “The second layer takes half the inference time” misidentifies both the layer and the experiment.

**Scientific vulnerability.** Experimental limitation. The cost distribution is measured; extrapolating a complexity curve is unsupported.

### C33. Why keep wrong centers in the denominator, and what does the 18/80 ceiling mean?

**Concern.** Filtering on a favorable intermediate outcome can change a cohort study into a selection-conditioned claim.

**First principles.** If you measure successful deliveries on a preselected route, you cannot quietly discard addresses that were already wrong or packages that never left the depot.

**At the microphone.** The protocol sampled 80 labeled image–radius pairs. Wrong centers already violate the true-class property and remain in that denominator. Eighteen positive screens describe the largest number the fixed screening stage could have advanced on this draw. That ceiling is not a certification result.

**If pressed.** Define a second estimand explicitly if needed: yield conditional on a correct nominal center uses 72 cases. A different question asks how often a positive candidate completed under the observed schedule; that denominator is 18. These fractions answer different scientific questions. The 54 inconclusive screens might include actual violations or robust regions whose bounds are too loose; extra checker time by itself does not change their candidate status. Equally, completing all 18 positive screens is a counterfactual. Unfinished candidates may fail some required check. Only the original and amended end-to-end fractions belong in the primary results comparison.

**At the board.** End-to-end 2/80=2.5%; correct-center conditional 2/72≈2.78%; completion among positive screens 2/18≈11.1%. These are three denominators applied to the same final two results.

**Evidence.** Paper Table III; v9 19, 41–42; HB 50, 53. Original outcome ledgers and finder statuses.

**Cross-examination.** “Was a wrong center an adversarial example the solver found?” The unperturbed image itself falsifies true-class robustness. It was recorded through nominal inference under MISCLASSIFIED.

**Avoid.** “18 robust images” turns a favorable candidate screen into a verified property.

**Scientific vulnerability.** No material weakness when the denominator and outcome are named. Selective reporting would compromise interpretation.

### C34. A partition improved one bound. Why didn't it yield another certificate?

**Concern.** An improved child bound is easy to confuse with a proof for the parent region.

**First principles.** If either path across a bridge might collapse, certifying only the stronger half leaves the crossing unresolved.

**At the microphone.** A split succeeds only when every child covers its share and closes every required rival, with valid links to the original region. In a later validation diagnostic the worst child improved by one code and still had a negative bound. It added no test-region certificate.

**If pressed.** On validation 016, altered slopes and tighter side facts improved a competitor-specific lower bound from −876 to −647. One subsequent input-coordinate split gave child lower bounds −644 and −646. Since an input can lie in either child, the parent can use their minimum. Both still permit a nonpositive margin. Even a positive minimum for that rival would leave the other competitors, integer translation and complete checker closure to establish. These were later screens and experiments on validation, separate from the preregistered test campaign. A useful scientific question is how much gain is obtained per additional, independently checkable child proof under a fixed resource budget.

**At the board.** Parent = child A ∪ child B. If m≥−644 on A and m≥−646 on B, then m≥min(−644,−646)=−646. Improvement relative to −647 is one.

**Evidence.** Paper VI; v9 23, 41; HB 58. P3b, P3c and `IP_partition_016.md`; the additional shared-relation queries remained inconclusive.

**Cross-examination.** “Could the true minimum be positive in both children?” Yes. A negative lower bound describes the proof's reach, not an observed counterexample.

**Avoid.** “Splitting certified another region” conflates a diagnostic on one rival with complete source-level certification.

**Scientific vulnerability.** Known methodological limitation. The specific partition offers a small measured gain without closure.

### C35. Couldn't an error bound against the float model give you the same classification result?

**Concern.** Several legitimate proof routes exist. Their premises and artifacts must be compared explicitly.

**First principles.** If a runner leads by ten seconds and each stopwatch is accurate within two, the order is stable. If you only know stopwatch accuracy and have no lead, there is no conclusion.

**At the microphone.** A verified float margin and a verified bound on quantization error could imply a quantized class margin. QEBVerif addresses the discrepancy question. Our study instead targets the strict integer decision directly. Either route still needs a justified link to the actual deployed arithmetic.

**If pressed.** Suppose every quantized logit differs from its floating counterpart by at most δ on the entire input region, in the same decoded units. Subtract the rival inequality from the target inequality. The quantized margin is at least the float margin minus 2δ. Hence a strictly larger float lead suffices. A small error alone is insufficient near a tie. If errors are class-specific, replace 2δ by the two corresponding error bounds. These premises might be easier or harder to obtain on a given network. They were not benchmarked against our source-linked direct margin construction, and any alternative must specify preprocessing, rounding and output saturation.

**At the board.** If the float margin is ≥0.08 and δ≤0.03 for both scores, the quantized margin is ≥0.08−0.03−0.03=0.02. A float margin of 0.04 with the same δ would be inconclusive.

**Evidence.** Paper II, Table I; v9 36, 46; HB 55. QEBVerif authors' CAV paper linked in the comparison guide.

**Cross-examination.** “Does measured agreement on validation give δ over a box?” No. The premise must be proved throughout the region. Observed pointwise errors establish a finite-sample result.

**Avoid.** “All quantization error methods certify the same deployed property” omits the float-margin and semantic-transfer premises.

**Scientific vulnerability.** No material weakness. This is a valid alternative conditional argument; comparative performance remains open.

### C36. In what sense is this a certificate if a consumer must still trust so much code?

**Concern.** The term can suggest either inspectable evidence or a small independently verified checker with stronger guarantees.

**First principles.** A calculation with all its intermediate steps is easier to audit than a final number. Its reliability still depends on who checks that the steps address the right problem.

**At the microphone.** Our certificate is a serialized derivation with integer coefficients, constants, named sides and roots. A consumer can inspect the obligations and replay checks. Unlike a minimal verified proof kernel for a fully specified policy, our trust base includes Python translation, source parsing and closure.

**If pressed.** Proof-producing neural verifiers already separate proof generation from checking. Marabou work, for example, produces checkable explanations for infeasibility involving linear and piecewise-linear reasoning. Classical proof-carrying code connects a supplied program and proof to a consumer-defined safety policy. Both are useful comparisons for the architecture of trust. Neither comparison licenses importing their checker guarantees into our study. Our paper provides a concrete source-linked certificate plus measured deployment, with disclosed weaknesses and subsequent coverage evidence. A stronger consumer checker would parse the certificate against a separately specified semantics and verify coverage, graph identity, arithmetic and deployment binding independently.

**At the board.** A proof producer can attach “L3, unit 10, upper” to a numeral. A consumer that accepts every well-formed label trusts the producer; one that checks the derivation and its source removes a specific assumption.

**Evidence.** Paper III, VI; v9 17, 36, 39–40; HB 38–43. Primary Marabou proof-production and Necula papers in the comparison guide.

**Cross-examination.** “Does a portable export imply independent rechecking?” Portability enables it. The strength depends on which code, premises and dependency checks the consumer actually trusts.

**Avoid.** “We deliver proof-carrying AAOS binaries” would imply an unreported policy and binary-level proof checker.

**Scientific vulnerability.** Trusted assumption. Evidence portability and a formally verified independent checking kernel are separate accomplishments.

### C37. Your small CNN proves a better bound by cancellation. Does your historical finder really perform that cancellation?

**Concern.** A teaching proof can accidentally attribute a stronger rule to the implemented algorithm.

**First principles.** Two thermometers with exactly opposite signed readings cancel if their rounding is known to be odd. Giving each thermometer an independent error budget forgets that connection.

**At the microphone.** The worked CNN is an analytical teaching proof. It uses an explicit paired-rounding identity for opposite kernels. The historical generic affine rule charges signed rounding uncertainty independently. The toy demonstrates the principle of relational reasoning and deliberately identifies the additional lemma it needs.

**If pressed.** At one position the inputs to rounding are 128δ and −128δ, with δ between −2 and 2. Round-half-away is odd on this domain, giving raw values r and −r in {−1,0,1}. The two activation chords imply their hidden sum is at most one. Applying that to each of two windows bounds the rival by two while the target is three. The example has an actual achieving input. However, simply summing the real-valued kernels and deleting both rounding operations would be invalid in general. An exporter must explicitly encode and check the paired identity or keep its ordinary error penalty. Historical outcomes are attributed only to the saved test certificates.

**At the board.** At δ=1, R(128/256)=1 and R(−128/256)=−1; their sum is zero. For input (2,0,2), the two windows each contribute one hidden unit, so 3−2=1. The independent hidden box gave 3−4=−1.

**Evidence.** HB 44–49; v9 28 and 39 for the actual checker; original exporter `run_chain`. The toy is analytical and has no recorded campaign ESBMC verdict.

**Cross-examination.** “Would changing the rounding convention matter?” Yes. Prove the identity for the exact helper and the permitted domain before applying it.

**Avoid.** “The published pipeline certified the toy at margin one” assigns a historical outcome to an illustration.

**Scientific vulnerability.** No material weakness in the teaching proof with its explicit premise. It tests whether the speaker distinguishes derivability from implemented automation.

### C38. Can your RSS and latency numbers justify a memory budget, an energy claim or a hard real-time deadline?

**Concern.** A median and process RSS can be misread as system-wide resource guarantees.

**First principles.** The midpoint of a commute tells you what a typical trip took. It cannot establish the latest arrival on every possible day.

**At the microphone.** We measured latency distributions under one workload and peak process RSS in a separate one-image repeated run. The compact build used less RSS than float. We did not instrument energy, establish thermal behavior or derive a worst-case execution-time bound under AAOS.

**If pressed.** The three-pass timings use the validation corpus with one worker on the A73 cluster. The headline RSS values come from repeating one image 1,000 times; corpus buffers and other process mappings can produce different memory figures. Static parameter size, executable size, peak process RSS and total physical board RAM have different meanings. Table II lists 2 GB LPDDR4, while the captured operating-system memory report shows about 3,744 MiB visible. The exact physical SKU is unresolved from those two descriptions. Use the measured process RSS with its protocol and avoid relying on the unconfirmed board capacity. The observed maxima also do not bound unseen scheduling or thermal conditions.

**At the board.** 3,132−1,260=1,872 KiB lower peak RSS for compact versus the reference in the specific repeated-image runs. The measurement says nothing directly about joules per inference.

**Evidence.** Paper Table II, V-C/D and VI; v9 21–22, 30, 44–45; HB 54. Original board JSONL and `board_vim3.txt` memory report.

**Cross-examination.** “If p95 is close to median, can we promise a deadline?” No. Tail sampling, interference and a timing model are different evidence. “Did you tie the thread to one CPU?” Affinity mask 0x3c permits CPUs 2–5.

**Avoid.** “A compact network uses only 1,260 KiB in a complete vehicle process” transfers one process/workload measurement into another setting.

**Scientific vulnerability.** Experimental limitation. Process-level measurements are well scoped; board configuration discrepancy and operational resource bounds remain open.

## Ten whiteboard lessons

Cover each check-yourself answer until you have tried the question aloud. Examples marked **teaching** are hand calculations. Values marked **archived** come from the historical test certificate.

### 1. Can two uncertain quantities have a certain difference?

**Teaching.** A runner starts one meter ahead of another on the same moving walkway. Their absolute positions are uncertain; their separation is fixed. Let x∈[0,2], target=x+1, rival=x. Their individual intervals are [1,3] and [0,2]. Independent subtraction gives a lower bound of 1−2=−1. But the assignment producing target=1 needs x=0, while rival=2 needs x=2. Substitute once and the actual difference is (x+1)−x=1 everywhere. The analogy stops when two neurons merely look similar: equality of their inputs or a proved relation is essential.

**Connection.** Independent box records are still useful for bounding raw activations. The backward margin uses the same execution to combine contributions. This explains how optional box margin failures can coexist with positive relational roots. **Check yourself:** If target=x+1 and rival=y with x,y independent, can you cancel them? Answer: no; x=0 and y=2 are now simultaneously admissible. HB 11–15, 25–26; v9 32.

### 2. Why can a straight line bound a bent activation?

**Teaching.** Stretch a string between two points on the convex ReLU graph. The string forms an upper support on that span. At l=−2 and u=2 its endpoints are (−2,0) and (2,2), hence slope 2/4=1/2 and intercept 1. For negative z, h=0≤1+z/2 since z≥−2. For positive z, h=z≤1+z/2 since z≤2. The lower supports 0 and z satisfy max(0,z)≥each separately. At z=0 the upper line gives 1 although the real activation is 0; this is visible slack.

**Connection.** For two-sided integer instances the checker recalculates a signed intercept and checks the bounded symbolic gap. The string only represents the affine support *on its stated interval*. A clipped activation has an additional bend at the upper rail. **Check yourself:** Is the same line an upper bound at z=3? Answer: 2.5<3 for unclipped ReLU; extending the interval invalidates this line. HB 12–13, 32–35; v9 10, 31.

### 3. Why does subtracting a neuron change the supporting line?

**Teaching.** For a lower bound on income minus expenses, overestimating expenses is safe. Let h=ReLU(z), z∈[−2,2], and m=5−2h. From h≤1+z/2 derive −2h≥−2−z, hence m≥3−z≥1. At z=2 the true margin is 1. Replacing h by its lower bound zero would incorrectly claim m≥5. For m=5+2h, however, h≥0 gives a valid lower bound of 5. The budget analogy only tracks the sign; the validity of each candidate support still needs proof.

**Archived connection.** In 06267 s1 the incoming coefficient at L3 neuron 10 is −10,496. The outgoing slope is −6,515. On [−311,509], the signed gaps at the endpoints and zero are −2,026,165, 0 and −2,026,329. Their minimum gives the intercept that the symbolic assertion verifies. **Check yourself:** Why reject a constant intercept zero? At z=509 the required gap is negative. HB 34; v9 31, 39.

### 4. Where does a shared convolution coefficient go?

**Teaching.** Two windows charge different amounts to one account. Sum entries with the same account number before estimating the balance. With filter [1,2] at stride one, y₀=x₀+2x₁ and y₁=x₁+2x₂. For m=4+y₀−2y₁, send +1 to row 0 and −2 to row 1. Row contributions are [1,2,0] and [0,−2,−4]. Adding gives [1,0,−4]. On [0,1]³ the resulting minimum is 4+0−4=0. For independent y intervals the minimum was −2. The transpose moves sensitivities to predecessor variables. No image was reconstructed.

**Archived connection.** HWC index 3,525 in L2 receives 27 nonzero products from two windows. Their signed subtotals give 478,805−1,221,136=−742,331. This is the same collection operation on a deployed convolution column, followed by integer coefficient division. **Check yourself:** If stride or padding changes, what must be recomputed? Which input index each tap reaches, including skipped padding, before any sum. HB 16–19, 31; v9 32, 38–39.

### 5. What is an integer affine certificate actually carrying?

**Teaching.** Think of the objective as a balance kept in 65,536 finer units per output code. These proof units do not change how an inference value is encoded. Start with D(r₄₀−r₃₈), D=65,536. In the output affine layer, weights 31 and −53 at predecessor 0 yield g = 31D − (−53)D = 84D = 5,505,024. The row preceding the logits is in inference units, so divide by 256: q=21,504, ρ=0. One term in the new lower expression is 21,504h₀. At predecessor 1 the weights are 2 and 11, so g=−9D, q=−2,304.

**Archived connection.** The s0 chunk checks both columns against literal operands. Its separate close program verifies the bias dot and revised constant 327,680. These calculations define a relation on hidden inputs; the actual classifier does not execute this backward pass. **Check yourself:** If D were called the inference denominator, what numerical mistake would follow? You would divide g by 65,536 and propagate 84 instead of 21,504. HB 20–23, 29; v9 28, 38.

### 6. Why do a remainder and a rounding error both enter the same constant?

**Teaching.** A division with remainder leaves a known fraction. A measuring instrument rounded to the nearest unit introduces a separate signed uncertainty. For g=−257, floor division by 256 yields q=−2 and ρ=255. Taking q=−1 would leave ρ=−1 and invalidate a lower-side argument. For h≥2 the residual contribution ρh is at least 510 numerator units. Independently, with accumulator n=128 the helper returns 1, giving e=256−128=128; at −128 the error is −128. Multiplying by a and summing yields a lower error bound of −128Σ|a|.

**Connection.** The exporter adds aᵀb and floor((ρᵀl−128Σ|a|)/256) to the intercept. The actual positive lower side 181 in s2 contributes 163×181=29,503. Unlike a textbook remainder, l is itself a certificate dependency. **Check yourself:** Can a positive residual use an unproved guessed lower side of 182? No. That would raise the lower expression and could make it false. HB 29–30, 35; v9 28, 39.

### 7. Which variable could actually make this C assertion fail?

**Teaching.** Checking a receipt checks one transaction. Checking a tax rule with a symbolic price asks whether *any* permitted transaction breaks the rule. For the actual affine chunk the operands are fixed; asserting 256×21,504=5,505,024 leaves no input to choose. The rounding lemma instead chooses arbitrary signed-64 n and seeks e outside [−128,128]. A third category is applicability: check known coefficients and interval rails for a chosen activation class. A fourth is the instance-specific symbolic breakpoint: seek a z in [−311,509] with signed gap below −2,026,329.

**Connection.** The final raw integer conversion is again ground; Python assembles the network guarantee. An UNSAT violation query only ranges over variables and assumptions in that particular program. **Check yourself:** For `assert(1)` after Python compared coefficient arrays, can the solver discover a wrong array index? No. The index is absent from the emitted expression. HB 24, 29, 34–37; v9 28, 31, 39.

### 8. When are you allowed to use somebody else's proved bound?

**Teaching.** A connecting train ticket is useful only at the correct station and time. The analogue of “station and time” is the program, image region, layer, neuron, side and stage of arithmetic. Suppose a first contract guarantees 2≤h≤5 and the next requires 0≤h≤6. Both inequalities 0≤2 and 5≤6 hold. If the next requires h≤4, the handoff fails. Replacing a fact about h by one about g with the same bounds also fails until h=g is proved.

**Connection.** For any admitted image, verified endpoints and signed chains feed typed dependencies. This gives a short dependency diagram:

```text
byte coverage + bound source rows + applicable scalar lemmas
                          |
                 box and internal sides
                          |
          signed affine and activation chains
                     /              \
          all 42 raw gaps       top and bottom rail facts
                     \              /
               strict clamped class decision
```

Trusted translation and Python linkage apply throughout this diagram. **Check yourself:** Can 41 positive margins and both rail facts prove a 43-class winner? No; the missing rival remains unrestricted. HB 38–43; v9 37, 40.

### 9. What does a matching source digest leave to check?

**Teaching.** A checksum identifies an edition of a music score. It cannot tell whether the performer reads the bass line as the melody. For W=[2,−1] and x=[3,1], Wx=5; with columns reversed the result is −1. Common input order is part of the proposition. A convolution extends this to spatial coordinates, channels, padding and skip conditions. Operations must also occur in the same order; rounding each product can differ from rounding a sum.

**Archived connection.** The two successful test directories and the board's reference source share digest prefix dd535f54. Ordered binding checks reconstruct deployed CSR rows. A separate symbolic L4 slice asserts that a loop numerator equals its 768-term expansion for row zero. That corroborates one slice. **Check yourself:** Does matching the multiset of weights and their sum prove source correspondence? No. Both remain equal in the two-element counterexample. HB 31, 42–43; v9 38–40.

### 10. Can a worse finder still support a sound result?

**Teaching.** A strict admissions rule can reject many qualified applicants while never admitting an unqualified one. It is conservative. A gatekeeper who checks the wrong applicant's paperwork threatens validity instead. Let the true minimum be 2. Lower bounds −3 and 1 are both sound, but only 1 proves strict positivity. Conversely, if the true minimum is −1 and the checker accepts +1, the certificate is unsound.

**Archived connection.** The 54 failed screens illustrate incomplete yield without revealing true minima. The zero-column omission is different: it weakened evidence that every required arithmetic calculation had actually been checked. The supplement discharged those specific identities on saved exports. It does not convert the 54 into known robust regions. **Check yourself:** Would raising every negative bound by one improve a sound checker? Only if each raised bound has its own proof. Blindly raising a lower estimate can make it false. HB 50, 56–58; v9 40–41.

## Prior work an examiner may bring up

**CROWN and DeepPoly.** CROWN derives objective-specific valid bounds using activation surrogates. DeepPoly combines interval information with symbolic linear constraints and tailored abstract transformers. Both explain how a verifier can preserve useful dependencies without enumerating images. The SSV problem adds a frozen program with specific integer rounding, storage, indexing and clamp behavior. A real-network bound needs a justified numerical transfer to speak for it. [Original CROWN paper](https://proceedings.neurips.cc/paper/2018/hash/d04863f100d59b3eb688a11f95b0ae60-Abstract.html) · [Original DeepPoly paper](https://files.sri.inf.ethz.ch/website/papers/DeepPoly.pdf)

**Stronger backward search.** Optimized relaxation parameters can improve an objective bound; per-neuron split constraints can refine it under branch-and-bound. A fair proposed comparison would give each method the same digital region, fixed arithmetic and property, measure success under matched budgets, and independently check integer transfer. [Optimized bound propagation](https://arxiv.org/abs/2011.13824) · [β-CROWN](https://arxiv.org/abs/2103.06624)

**QNNVerifier and quantized MILP.** QNNVerifier analyzes implementations with finite-word-length operands using SMT-based model checking. Calling it purely a real-valued model verifier would misstate the closest overlap. Mistry, Saha and Biswas give an MILP encoding for quantized-network verification. For either comparison, ask which rounding, nonlinear operators, accumulator and inputs are encoded, what is bound to source, and whether proof cost counts are matched. No SSV experiment ranks these approaches. [QNNVerifier](https://arxiv.org/abs/2111.13110) · [Quantized-network MILP](https://www.cse.iitk.ac.in/users/swarnendu/files/papers/milp-emsoft22.pdf)

**QEBVerif, CEG4N and Quadapter.** QEBVerif bounds differences between a quantized network and its real-valued counterpart, combining differential reachability with MILP when needed. CEG4N uses checking to guide quantization refinement toward an equivalence criterion. Quadapter synthesizes layer-wise quantization strategies subject to verification objectives. The SSV test campaign fixed one global format *before* regional verification. C35 explains the extra premise needed to turn an error bound into a strict class guarantee. [QEBVerif](https://arxiv.org/abs/2212.02781) · [CEG4N](https://arxiv.org/abs/2207.04231) · [Quadapter](https://link.springer.com/chapter/10.1007/978-3-031-71162-6_18)

**Proof production and proof-carrying code.** Neural verification with proof production already gives checkable evidence, including linear infeasibility explanations and piecewise-linear cases. Work on an Imandra checker makes the independent-checker distinction particularly relevant. Necula's proof-carrying code centers a consumer that checks a program against a safety policy. The SSV export has reusable evidence and an explicitly larger trust base; AAOS does not check a proof for each loaded binary. [Neural network verification with proof production](https://arxiv.org/abs/2206.00512) · [Certified proof checking in Imandra](https://drops.dagstuhl.de/storage/00lipics/lipics-vol352-itp2025/html/LIPIcs.ITP.2025.1/LIPIcs.ITP.2025.1.html) · [Proof-carrying code](https://doi.org/10.1145/263699.263712)

**Defensible novelty statement for v9 slide 6.** Retain its workflow-level contribution. The algorithmic work is adapting signed substitutions and applicability rules to the chosen integer semantics. The implementation contribution is the exporter, harness generation and source-bound closure. The assurance contribution is inspectable conditional evidence. The experimental contribution is measuring end-to-end yield and cost, then native performance and fidelity, on the named artifacts. There is no controlled result assigning superiority to the integration or any one ingredient. Paper II, Table I, V–VI; HB 55; v9 6, 24, 36, 46.

## Evidence key for verification during rehearsal

- **Manuscript and talk.** Citations to “Paper” use the local camera-ready copy (10). The submitted version and earlier review notes use some different wording. References to slides count the v9 backups as numbered. [Camera-ready manuscript](</mnt/c/Users/victo/Downloads/SBESC___SSV_2026___AAOS_with_PreQ_BMC (10).pdf>) · [v9 slides](../presentation_sbesc2026/SBESC2026_SSV_PreQ-BMC_v9.pdf) · [Illustrated handbook v2](../technical_handbook_ssv/PreQ-BMC_SSV_Illustrated_Technical_Handbook_v2_ssv.pdf)
- **Frozen implementation.** Use Git snapshot `049764a4` for the protocol-pinned source, plus the exporter digest recorded in the saved certificate. The post-submission P1/P2 files have later provenance. [Protocol and amendments](../../../experiments/ssv2026_test_protocol.json) · [Finder](../../../src/scripts/crown_finder/crown_chain_export_v2.py) · [Checker](../../../src/verification/crown_chain_v2.py) · [Collector](../../../src/scripts/aggregate_crown_chain_v2.py)
- **Test margin.** Image 06267 is ordinal 005, target 40; rival 38 has the minimum raw lower bound. The root is record 39 (one-based) in `certificate/chains_L4.jsonl.gz`. Source functions, hashes and exact local evidence are indexed in HB. [Certificate manifest](../../../output/crown_chain_v2_test_20260925/005/certificate/certificate.json) · [Stored trace and digests](../technical_handbook_ssv/v2/evidence/test_06267_trace.json) · [Root C harnesses](../../../output/crown_chain_v2_test_20260925/005/check_l4/harnesses/chain_00038/) · [L4 shared lemmas](../../../output/crown_chain_v2_test_20260925/005/check_l4/harnesses/shared_lemmas/)
- **C correspondence and local verdicts.** Check L2 lines 130–153 and compare the actual signed inputs of the s4 column against the ordered lowered rows. In the box ledger distinguish required block records and optional failures by property type. [Pinned inference C](../../../output/crown_chain_v2_test_20260925/005/box/proof/qnn_conv_native.c) · [L4 solver records](../../../output/crown_chain_v2_test_20260925/005/check_l4/check_summary.json) · [Box ledger](../../../output/crown_chain_v2_test_20260925/005/box/proof/proof_summary.json) · [Sampled correspondence slice](../../../scratchpad/roundtable_pilots/opus/slice_L4_r0_read.c)
- **Run history.** Compare records by ordinal for all 80 draws. Use separate complete summaries for each successful image. [Primary ledger](../../../output/crown_chain_v2_test_20260925/results_preregistered_primary.json) · [Rerun ledger](../../../output/crown_chain_v2_test_20260925/results.json) · [06267 aggregate](../../../output/crown_chain_v2_test_20260925/005/complete/complete_check_summary.json) · [04083 aggregate](../../../output/crown_chain_v2_test_20260925/015/complete/complete_check_summary.json)
- **Post-submission assurance.** Use these documents and records to answer the question about missing obligations. The word “accepted” in the local audit status names the checker's artifact verdict. [P1 structural checks](/home/joao/code/preqbmc-qformat/docs/ssv2026/P1_checker_closure.md) · [P2 report](/home/joao/code/preqbmc-qformat/docs/ssv2026/P2_reaudit.md) · [Original P2 example C](../../../output/p2_reaudit_20261030/test_06267/l4_supplement/harnesses/zero_00032.c) · [Recorded outcomes](../../../output/p2_reaudit_20261030/test_06267/l4_supplement/records.json) · [Flag and overflow ablations](../roundtable/SYNTHESIS.md)
- **Deployment.** Distinguish one-pass corpus fidelity, three-pass corpus latency and repeated single-image RSS. The six- and ten-instruction observation concerns inspected scalar inner loops. [Native records](../../../output/vim3_runs_20260928/results_vim3.jsonl) · [Board report](../../../output/vim3_runs_20260928/board_vim3.txt) · [Assembly excerpts](../../../output/ssv_camera_ready_20261104/loops.txt) · [Original source and evidence index](../technical_handbook_ssv/v2/EVIDENCE.md)

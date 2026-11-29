# 05 — Mock Q&A sessions

> **Slide numbering:** numbers in this file refer to v4. For the current **v6** deck, use the slide map in `07_quick_reference.md`.

> **v4 errata (2026-11-22, after the Codex review; checked against the raw records).** These corrections override any older statement in this file:
> 1. **"No obligation failed" is false as a universal claim.** Each certified image's box stage has **84 FAILED** abstract checks (42 interval margins + 42 witnesses; `required_for_certificate: false`); the CROWN chains then proved all 42 margins. Say instead: "every *required* obligation VERIFIED; no concrete counterexample; no falsification search."
> 2. **Direct (monolithic) baseline** = **compact int16 C, validation image 3652**, interval property. It is not "the same file", and it is not a controlled comparison. Do not call it an "easier property" or "better solver" as an ordering.
> 3. **Overflow envelope**: largest static layer bound **33,948,696,576 (< 2^35)**, which replaces the "< 2^39" derivation.
> 4. **Board**: one thread, affinity to CPUs 2–5 (A73 cluster), not "one pinned core". Build: AOSP Baklava (Android 16 pre-release, SDK 35, preview 1). `free` shows 3,744 MiB, whereas the paper's "2 GB" is not confirmed.
> 5. **072 resolved**: it aborted at 13:19:45 and at 16:18:09 on 2026-09-27, so the first abort came before amendment 3 (14:30), which simply omitted it from its list.
> 6. **Validation pilot**: hardened run = **58,695** harnesses, 13.92 h; the older run = 58,690, 12.03 h.
> 7. **int16 parameter values**: 307,211 × 2 B = **614,422 B**, not 0.32 MB.
> 8. **Rerun**: the job count does not change a formula, but it does change whether a check finishes before the memory guard aborts it.
> 9. **Slowdown**: the longer scalar MAC sequence is a *plausible contributor*, not a measured cause; 1.27× is single-pass int16; the three-pass value is 1.26×.

The questioners are composites. **P** = presenter. Markers in the answers:

- ⚑ = acknowledge a limitation plainly here.
- ↪ = follow-up challenge.

---

## Session 1 — Embedded-systems audience, non-specialists in formal methods

**Q1.** "Thanks. I'm surprised the fixed-point version is slower. Isn't the whole point of quantization to be faster on embedded hardware?"

**P.** "That surprised us too, so we looked at the machine code. None of our builds uses NEON, not even float32. The float loop is six scalar instructions per weight. Our generated fixed-point loop is ten, because it accumulates in 128 bits for verification safety, and on the A73 that costs two multiplies and a carry chain. On the x86 host the same int16 code is actually faster than float. ⚑ So this is our generated code on this core, not a verdict on fixed-point. We didn't benchmark an optimized integer runtime."

↪ **Q1b.** "Then why not just generate faster code?"

**P.** "We could. A 64-bit accumulator would fit our measured ranges. But that's a new C file with a new hash, so it needs its own certificate. The certificate is tied to the exact file. That's the trade-off we wanted to make visible."

---

**Q2.** "What's the role of Android Automotive here? Did you verify anything in Android?"

**P.** "No, nothing in Android is verified. AAOS is where the program runs. We built an AAOS image for the VIM3, ran the certified C as a native executable through adb shell on an A73 core, and checked that it produces exactly the same integer outputs as on the host. The formal guarantee ends at the C source. ⚑ No AAOS service, HAL or API is involved; that integration is future work."

---

**Q3.** "Two out of eighty sounds very low. Would you recommend this to an engineer today?"

**P.** "Not as a push-button tool, no. ⚑ What we show is that you *can* get a bit-precise proof for the complete deployed C of a 14-thousand-neuron CNN, which direct model checking can't do: it stops at 24 to 48 neurons. And we show what it costs. The low rate comes from two things: bounds that aren't tight enough, 54 pairs, and host memory, 16 pairs. No chain obligation failed; the interval boxes alone could not close the margins, which the chains then did. So the next step is better bounds, not a different checker."

---

**Q4.** "How long does one image take?"

**P.** "Summed over all ESBMC calls, 12 to 20 hours per certified image, roughly 49 to 51 thousand calls. That's summed call time, not wall-clock. We run four calls in parallel, so on our validation runs a check took about three to five hours of real time. The finder screening itself is under a minute."

---

**Q5.** "Does the guarantee mean the car will recognize a sign with a sticker on it?"

**P.** "No. ⚑ The guarantee is about the 32-by-32 crop after resizing: every pixel value may change by one unit, and the classification stays the same. That's still up to three to the 3,072 images, but it doesn't cover stickers, lighting, blur or the camera itself."

---

## Session 2 — Formal-methods specialist

**Q1.** "You say ESBMC certified the network, but your own baseline shows ESBMC can't handle the network. Which component establishes the global property?"

**P.** "Composition does, and it's a trusted Python step. ESBMC proves the local obligations: about 49 to 51 thousand per image. Those are box facts, each step of the CROWN chains with exact integer coefficients and rounding residuals, ReLU and clamp lemmas, and the margin closure. Python then checks the link conditions between layers and that every fact has exactly one verified source. ⚑ So the network theorem is conditional on that checker, and on the binding of the certificate to the C arrays."

↪ **Q1b.** "And you're confident in that checker?"

**P.** "More confident now than at submission. ⚑ After submission we hardened it and found real gaps. A chain could skip a layer, a fact could cite another neuron's chain with an equal value, and zero-product columns weren't asserted. We re-audited both certified test certificates under the closed checker: they pass the structural checks, and the missing columns were checked in supplementary harnesses, all VERIFIED. That's post-submission evidence, and we label it as such. What remains trusted is listed explicitly: step linkage, closure arithmetic, binding, and the overflow envelope."

---

**Q2.** "How do you handle overflow? Did you run with `--overflow-check`?"

**P.** "The pinned profile didn't include `--overflow-check`. Overflow of the accumulators is excluded by a static envelope: terms times maximum input times maximum weight, below 2 to the 127 per layer. The largest layer envelope is about 3.4 times 10 to the 10, below 2 to the 35. That's a Python computation and in our trust base. After the campaign, on a validation image, `--overflow-check` verified the sampled lemmas and ReLU chunks, and UBSan was clean on the ground affine chunks. ⚑ That's reassurance, not a re-proof of the test certificates."

---

**Q3.** "Your box facts — are those symbolic over the input box?"

**P.** "The box harnesses themselves are ground: they recompute the proposed endpoints with the concrete C arithmetic. The symbolic parts are lemmas: monotonicity of the encoder, of rounding, and of clamp with ReLU. ⚑ The step from 'endpoints are right' to 'every point in the box is inside' is the standard interval-arithmetic argument, and that's not itself an ESBMC obligation. So it sits on the trusted side with the composition."

↪ **Q3b.** "And the ESBMC options — interval analysis is on?"

**P.** "Yes, pinned before the run, so ESBMC's abstract interpreter is trusted. On one validation image we re-ran 66 sampled obligations without those flags, and all stayed verified. ⚑ Sampled, not the test certificates."

---

**Q4.** "Your Table III reports zero solver counterexamples. How could your pipeline produce one?"

**P.** "It couldn't, in the decomposed path. A failed obligation means the certificate is wrong, not that the network is wrong; the protocol calls that CHECK_FAILED, and it never happened in the chain checks. ⚑ We didn't run a falsification search on the test pairs. So the zero means no concrete counterexample was produced (the box stage even recorded FAILED abstract margin checks), and the 70 inconclusive pairs carry no information about robustness either way. The only known violations are the eight images misclassified at the centre."

---

**Q5.** "Does composing per-block proofs need a disjointness or independence assumption?"

**P.** "No independence assumption. Each block is the same layer computation, same parameters, same Q-format and same input contract, restricted to a subset of outputs. The blocks together cover all outputs, so the conjunction of the block contracts is the layer contract. Correlations between neurons are lost: each block's output is a box. That's sound but loose, and it's part of why our bounds lose margin."

---

## Session 3 — Skeptical reviewer

**Q1.** "Let me be blunt: CROWN exists, ESBMC exists, compositional verification exists. What is the scientific contribution?"

**P.** "Fair. ⚑ None of those components is new, and we don't claim them. The contribution is showing that you can bind them to the deployed artifact. The finder is untrusted. Every number it proposes, rounding residuals and clamp cases included, is re-checked in C against the exact integer semantics. The result composes into a complete-network certificate for a 14-thousand-neuron CNN, where direct BMC on the same file stops at 24 to 48 neurons. Plus the measured cost, and a pre-registered evaluation that keeps every outcome in the denominator. It's an integration-and-evidence paper, not a new algorithm."

↪ **Q1b.** "Then why not compare against QNNVerifier directly?"

**P.** "⚑ We didn't run it; that's a stated limitation. Our separate baseline ran ESBMC directly on our compact C file, for a validation image and an interval property. It verified 24 first-layer outputs and ran out of memory beyond that. It's not a controlled comparison, but it shows where that approach stopped for us."

---

**Q2.** "Your primary result is one image. You then reran and got two. How is that not p-hacking?"

**P.** "Because the rerun couldn't change what is provable. The protocol fixed images, limits, sources and outcome rules before the run. The rerun changed only the number of parallel jobs, which affects memory pressure, not per-call verdicts. It resumed the aborted layer with the same harness files, and aggregation re-checked all 50,851 harness hashes. We report both rows, and the primary result, 1 of 80, is in the table and the text. ⚑ The amendments are documented with reasons and commits; they're in the protocol file."

↪ **Q2b.** "Why did you choose 80 images?"

**P.** "Budget. ⚑ The first protocol draft said 100. The same day, before any test verification, we cut it to the first 80 of the same seeded permutation to fit the deadline. It wasn't a power calculation, and the interval, 0.7 to 8.7%, is correspondingly wide."

---

**Q3.** "Most of your negatives are 'inconclusive'. Isn't the honest summary that you can't tell us anything about 70 of 80 images?"

**P.** "Yes, for robustness that's exactly right. ⚑ For those 70 we make no robustness claim either way. What they do tell us is about the method: for 54 the bound is far too loose, with a median shortfall around 6,000 integer units, and 16 were stopped by memory. That's useful for deciding what to improve, but not about the network."

---

**Q4.** "You emphasize deployment, but the certified binary uses more memory than float and is slower. What is the deployment message?"

**P.** "⚑ That the certified artifact, as generated, is not the efficient one. It runs bit-exactly on the AAOS board, which is the fidelity part, but it's 1.44 times slower than float and uses more memory. The compact int16 build is smaller but uncertified. The message is that the verification-friendly code choices — 128-bit accumulators, int64 storage — have a measurable cost on target. Closing that gap means certifying a leaner file."

---

**Q5.** "Would your conclusions hold for any other network?"

**P.** "We can't claim that. ⚑ One architecture, one radius, one board. What we measured that should transfer is the cost model, linear in exported terms. And there's a negative signal: on a deeper model during model selection, sound interval bounds became vacuous by block 4. So for deeper networks, bound precision fails before the solver does."

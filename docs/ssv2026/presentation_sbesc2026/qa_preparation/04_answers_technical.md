# 04 — Technical answers (60–90 s) and deeper explanations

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

Each entry has the same parts:

- **T**: the technical answer, written to be spoken.
- **D**: depth for a longer discussion.
- **Src**: sources.
- **Conf**: confidence.
- **Open**: unresolved issues.
- **Slide**: where to point.

Part B at the end is the challenge pass on every HIGH or CRITICAL answer.

**Path abbreviations**

- *paper* = camera-ready (10).
- *proto* = `experiments/ssv2026_test_protocol.json`.
- *CRE* = `docs/ssv2026/camera_ready_review_evidence.md`.
- *P1* / *P2* = `preqbmc-qformat/docs/ssv2026/P1_checker_closure.md` / `P2_reaudit.md`.
- *SC* = `docs/scientific_conflicts.md`.

---

## Part A — Answers

### 1. Does ESBMC verify the whole deployed network? (CRITICAL)

**T.** "No single ESBMC run sees the whole network. We tried that: it's the monolithic baseline. ESBMC cannot even finish building its internal program for the full file, and the whole-network query times out.

What ESBMC does prove, per image, are about 49 to 51 thousand local obligations, on the same integer arithmetic as the deployed C. These include interval facts for blocks of 24 neurons; each step of the CROWN back-substitution chains, with their exact integer coefficients and rounding residuals; ReLU and clamp lemmas that use the deployed helper functions; and finally the clamp-closure of every output margin.

A Python checker then composes these. It checks that every fact used has exactly one verified source, that the chains link layer by layer, and that the certificate's layers are the deployed C arrays. Only if every obligation is VERIFIED and the closure is complete do we call the pair certified. So the network-level statement is a theorem about the C semantics, conditional on that composition step."

**D.**
- **Composition rule.** Equations (3)–(6) of the paper: Qin(Bε) ⊆ A1; ∀a ∈ Al: flC(a) ∈ Gl; Gl ⊆ Al+1; GL ⊆ {z: zc > zk}. Each harness discharges an instance of (4), or a lemma used inside one; Python checks (5) and the closure.
- **Harness kinds** (`src/verification/crown_chain_v2.py` L779–1060): affine chunks (assert g, floor, residual and output constant per column); five ReLU lemma classes; multiplication-monotonicity lemmas; breakpoint instances; margin closure.
- **Box stage** (`src/verification/conv_proof.py` L630–732): encoder monotonicity, rounding and clamp/ReLU monotonicity lemmas, and ground endpoint recomputation (see Q36).
- **Whole file.** ESBMC 7.11 runs out of memory in "Generating GOTO Program" on the whole deployed file at 2 GB (memory note `esbmc-binding-lemma-slices`). The monolithic baseline at 600 s / 5 GB timed out during symbolic execution, with about 230 of 6,144 layer-0 outputs unrolled.

**Src:** paper §III-C, §V-B, Table IV; P1 "What remains trusted"; SC C-03.
**Conf:** HIGH.
**Open:** none.
**Slide:** 10; backup 20 and 21.

### 2. Could the pipeline have found a counterexample? (CRITICAL)

**T.** "Strictly, no — and that matters for how to read our table. The decomposed pipeline is a certifier. If an ESBMC obligation fails, the protocol classifies that as CHECK_FAILED, defined as 'the certificate is wrong', not as a counterexample to robustness. That's because a failed lemma only says that a bound proposed by the finder was too optimistic.

A real refutation would need a concrete input in the ball that changes the C program's decision, replayed through the C. We did not run an attack or a falsification search on the 80 test pairs. So the zero means no solver produced a concrete counterexample; the box stage even recorded FAILED abstract margin checks, which concern the abstraction, not the network. It doesn't mean we searched and found nothing.

The only pairs we know violate the property are the eight misclassified at the centre. For the 70 inconclusive pairs we make no claim either way. That is also in the protocol's reporting rule: nothing other than VERIFIED is reported as robust, and nothing is reported as non-robust."

**D.**
- **Outcome classes** in *proto* `outcomes`: VERIFIED, MISCLASSIFIED, FINDER_INCONCLUSIVE, BOX_LEDGER_INCOMPLETE, EXPORT_INCONCLUSIVE, CHECK_FAILED, CHECK_INCONCLUSIVE, NOT_RUN_BUDGET. There is **no REFUTED class**.
- **Reporting rule:** "No outcome other than VERIFIED is reported as robust, and none is reported as non-robust."
- **Paper wording.** Paper §III-C says "a solver-found counterexample is reported as refuted". That sentence is generic: the monolithic path, or a concrete replay, could produce one. The test campaign had no such path.
- **Related evidence (validation only).** Post-submission diagnostics ran a fixed concrete search on the two near-miss validation images (013, 016) and found no violation (*CRE* §4). That is validation data and a heuristic search; it is not evidence about the test pairs.

**Src:** *proto*; paper §III-C, Table III; *CRE* §4.
**Conf:** HIGH.
**Open:** the paper's "Solver CEX" column wording invites misreading; see Part B.
**Slide:** 12 and 17 need care; backup 22.

### 3. What is in the trusted base? (CRITICAL)

**T.** "Four groups.

- **The tools:** ESBMC 7.11 and Z3 under our pinned profile. That profile includes ESBMC's interval-analysis options, so ESBMC's abstract interpreter is trusted too.
- **The Python checker logic:**
  - the dependency closure, meaning every fact has exactly one verified source;
  - step linkage, meaning the coefficients passed from one chain step to the next;
  - the margin clamp rules;
  - and the claim that each generated C expression encodes the obligation its label names.
- **Correspondence to the artifact:**
  - the binding of certificate layers to the deployed arrays, which is a Python parser with ESBMC checks on sampled rows;
  - the input-encoder correspondence;
  - the static accumulator bound.
- **Everything below the C source:** the compiler, libc, the OS and the hardware.

We list these in the paper, and the slide separates proved, trusted and outside."

**D.**
- **Full list.** P1 "What remains trusted", items 1–8: harness translation, step linkage, closure arithmetic, deployment binding, box ledger and encoder correspondence, MAC overflow envelope, ESBMC + Z3 with flags, compiler/libc/hardware.
- **Soundness argument.** The interval-arithmetic step behind box facts (Q36) is a mathematical argument, not an ESBMC obligation.
- **Mitigations (MEASURED):**
  - P1 negative mutation tests: 25 tests reject a skipped layer, a wrong-neuron fact, a missing chunk, an edited harness, and so on;
  - existing corruption-regression scripts (`regress_crown_chain_v2_corruption.py`, `…_data_corruption.py`);
  - `test_dense_binding_rejects_weight_permutation`;
  - sampled ESBMC binding checks.

**Src:** paper §V-B, §VI; P1; SC C-03.
**Conf:** HIGH.
**Open:** step linkage is restated in C but not independently checked (P1 item 2).
**Slide:** 10, 21.

### 4. 2.5% is low — what does it mean, and is the method useful? (HIGH)

**T.** "2 of 80 is the certification rate of this pipeline at radius one on a random test sample: 2.5%, with a 95% Wilson interval of 0.7 to 8.7. Among correctly classified images it's 2 of 72. It's a lower bound on how many drawn pairs are robust under the C semantics. It's not an estimate of the model's robustness.

The breakdown tells you why it's low:

- 54 pairs never reached ESBMC, because the CROWN relaxation could not prove the margin;
- 16 reached ESBMC but were stopped by host memory;
- no chain obligation failed.

The finder removed most candidates; of the 18 that passed it, memory stopped 16. If every finder-positive pair verified, the ceiling would be 18 of 80, 22.5%.

The contribution we claim is that complete-network, bit-precise certification of the deployed C is possible at all, where monolithic BMC stops at layer 0, together with what it costs. Whether that's useful in practice depends on getting the finder tighter, and we say that openly."

**D.**
- Primary 1/80 = 1.25% [0.2, 6.7]; conditional 1/72 = 1.39% [0.2, 7.5]; with rerun 2/72 = 2.78% [0.8, 9.6]. All Wilson intervals (`RESULTS_SO_FAR.md` Table 2).
- The paper reports the intervals without naming the method.
- Finder ceiling 18/80 = 22.5% [14.7, 32.8] (paper §V-A).

**Src:** paper Table III, §V-A; `RESULTS_SO_FAR.md` §3.
**Conf:** HIGH.
**Open:** none.
**Slide:** 12, 17.

### 5. Isn't the rerun a second chance? (HIGH)

**T.** "We were careful here. The protocol fixed the images, the radius, the per-call limits of 60 seconds and 4 GiB, the solver profile, the source hashes and the outcome rules before any run. During the campaign the workstation froze three times, because the Linux page cache starved host memory, and the checker's free-memory guard aborted shards.

We amended only the number of parallel ESBMC jobs, three times, each committed with its reason. A single obligation's verdict does not depend on how many other jobs run beside it.

The rerun resumed each aborted image at the layer shard where it stopped, with the same certificate and harness files; completed shards were kept. For image 04083, layer 4 then completed at four jobs, and aggregation re-checked the hashes of all 50,851 harnesses. The other 16 aborted again. We report the pre-registered primary result, 1 of 80, next to the rerun result, 2 of 80, and the abstract says 'after a disclosed rerun'."

**D.**
- **Amendments** (*proto* `amendments`): `7aa4a929` (2026-09-26, jobs 4→12), `b390496e` (2026-09-27 06:50, 12→6), `23e4fcf3` (14:30, 6→4).
- **Ledgers.** `results_preregistered_primary.json` (14:31) and `results.json` (16:18). Only the records of the 17 aborted images differ.
- **04083 details:** L0–L3 finished at 12 jobs; L4 aborted at 12 and at 6 jobs; L4 then ran at 4 jobs, 2,720 harnesses VERIFIED. Summed time 73,714 s; aggregate peak 8,635 MiB; minimum host free memory 6.38 GiB.
- **Timing.** The rerun ended before the protocol's launch cutoff (2026-09-28 04:00). The protocol's outcome classes, however, made the aborted state final, hence two rows.
- **Not the rerun's doing.** The rerun cannot produce a VERIFIED that the primary configuration could not: same obligations, same limits.

**Src:** *proto*; *CRE* §2; paper §V-A.
**Conf:** HIGH.
**Open:** amendment 3 names 16 aborted images while the primary ledger has 17; the 17th is 072 (`06851.ppm`). The timing of 072's abort is not recorded in the amendment. Verify on the external disk.
**Slide:** 12; backup 23.

### 6. Why is fixed-point slower? NEON? (HIGH)

**T.** "We disassembled the exact binaries from the board bundle; the hashes match the manifest.

- **No NEON anywhere.** None of the three builds uses NEON in the multiply-accumulate loops. Float32 isn't vectorized either, because GCC doesn't vectorize a floating-point reduction without fast-math, and we compiled the float build with `-ffp-contract=off`, which also rules out fused multiply-add.
- **Instruction counts.** The float inner loop is six scalar instructions per weight: two loads, `fmul`, `fadd`, compare, branch. The QNN loop is ten. Our generated C accumulates in a signed 128-bit integer. On AArch64 a 64-by-64 to 128-bit product takes two instructions, `mul` for the low half and `smulh` for the high half, plus `adds` and `adc` for the 128-bit add.
- **On the x86 host,** one `imul` does that product, and there the compact int16 build is faster than float32: 1.99 against 2.38 ms.

So the slowdown comes from our generated code on this core. It isn't intrinsic to Q7.8. A 64-bit accumulator or an optimized integer runtime would likely change the picture, but that's not measured, and it would be a different, uncertified artifact."

**D.**
- **Listings:** `output/ssv_camera_ready_20261104/` (`float.s`, `int16.s`, `int64.s`, `host_*.s`, `loops.txt`).
- **int16 vs int64.** Same loop apart from load width (`ldrsh` vs `ldr`). int16 is faster on the A73 (27.75 vs 31.67 ms, three-pass), plausibly because of memory traffic. That explanation is ASSUMED; no cache counters were measured.
- **Accumulator width.** Measured accumulators stay below 2^35, so a 64-bit accumulator with `smaddl` (32×32+64→64) would fit. *CRE* says "32-bit accumulator", which is wrong for 2^35.

**Src:** paper §V-C; *CRE* §3.
**Conf:** HIGH for the disassembly facts; MEDIUM for the causal attribution (instruction counts only, no cycle profiling).
**Open:** no cycle-level profile; the 64-bit-accumulator speed-up is not measured.
**Slide:** 15; backup 25.

### 7. What is new compared with QNNVerifier, CEG4N, Quadapter? (HIGH)

**T.** "Let me separate the questions they answer.

- **CEG4N and Quadapter** are synthesis methods. They choose quantization formats with verification in the loop, CEG4N for classification equivalence and Quadapter through preimages and MILP. We do the opposite: the format is fixed before verification, and we take a given generated C file.
- **QNNVerifier** is closest. It turns a quantized network implementation into an SMT-based software verification problem and solves it as one query. We built that style of baseline on our own file: ESBMC directly on the deployed C. It verifies 24 first-layer neurons with 12 free bytes and runs out of memory beyond that. We did not run QNNVerifier itself.
- **What we add** is the integration. An untrusted exact-integer CROWN finder proposes bounds. Every step, rounding residuals included, is re-checked by ESBMC against the deployed arithmetic, and the steps are composed into a complete-network certificate for a 14-thousand-neuron CNN. It's evaluated in a pre-registered campaign, and the same C is run on an AAOS board.

The individual techniques aren't ours. The combination and the measured cost are the contribution."

**D.**
- **Novelty is not in:** CROWN back-substitution (Zhang et al. 2018), BMC/SMT, Q-formats, or assume–guarantee composition.
- **Specific to this work:** exact-integer relaxation constants and explicit rounding terms written into a certificate format (`crown_chain_certificate_v2`); constants recomputed in C rather than trusted from Python; clamp-closure of margins; the cost characterization (linear in exported terms).
- **Earlier PreQ-BMC (LADC 2026)** synthesized per-layer formats for small dense networks; this study does not.

**Src:** paper §II, Table I, §VI; *CRE* §6.
**Conf:** HIGH.
**Open:** no quantitative tool comparison (stated in paper §VI).
**Slide:** 4, 5; backup 27.

### 8. Why ε = 1 byte? Physical attacks? (HIGH)

**T.** "In our domain the input is a 32-by-32 RGB byte image, so one byte, 1/256 after normalization, is the smallest nonzero L-infinity radius. Even at that radius the bottleneck is bound precision: 54 of 72 correctly classified pairs fail at the relaxation. So larger radii would be strictly harder for this finder.

It's not a toy set, though: each of the 3,072 bytes can move by up to one, so a region holds up to 3 to the 3,072 images, and ESBMC covers all of them.

What it is not: it's a perturbation of the resized crop. Stickers, lighting changes, blur, rotation and the camera pipeline are outside it, and we say so in the threats to validity."

**D.**
- The region is clipped to [0, 255], so a byte at a boundary has 2 admissible values, not 3.
- The encoder maps byte b to the Q7.8 integer b. A one-byte change is one LSB at the input.
- Only ε = 1 was attempted on test. A radius sweep is NOT MEASURED (*CRE* §5).

**Src:** paper §III-A, §IV-B, §VI.
**Conf:** HIGH.
**Open:** none.
**Slide:** 7, 16.

### 9. Will it scale? (HIGH)

**T.** "Honestly, our evidence doesn't support a scaling claim.

**What we measured.**
- Checking cost is linear in the number of exported multiply terms: above about four thousand terms per harness, it's flat at 177 to 188 microseconds per term. So cost follows certificate size, and layer 2 carries 57 to 69 percent of it.
- Splitting harnesses finer doesn't help; it adds calls.

**What limits depth is bound precision.** During model selection we tried a deeper, more accurate model, at 91.5% test accuracy. There, sound interval boxes at one byte saturated to the full 16-bit range by the fourth block, and a solver call on block 5 didn't finish in 22 minutes at 20 GB.

So scaling to bigger networks needs tighter intermediate bounds first, then cheaper encodings. We verified one architecture at one radius."

**D.**
- **Per-layer cost** (validation pilot 3652, development data): L0 0.06 h, L1 0.54 h, L2 7.97 h, L3 3.81 h, L4 1.54 h; 58,695 harnesses, 13.92 h in total.
- **Wall time per image** (validation): screening 35–45 s, box 650–800 s, check 3–5 h at 4 jobs.
- **Deeper model:** `conv24_48_96_128_dense384` (*CRE* §5; memory note `deep-model-two-walls`).

**Src:** paper §V-B; *CRE* §5; `RESULTS_SO_FAR.md` §4.
**Conf:** HIGH for the measurements; the generalization is explicitly not claimed.
**Open:** no controlled size or radius sweep.
**Slide:** 13; backup 24.

### 10. Was the checker correct at submission? (CRITICAL)

**T.** "This is something we examined after submission, and I'd rather be precise about it.

We hardened the checker and found three gaps in the version used for the paper:

- a chain could skip a layer and still be accepted;
- a fact could cite a chain belonging to another neuron if the value matched;
- the affine harnesses didn't assert columns whose products cancel to zero, so ESBMC never checked those products.

We then re-audited the saved certificates under the closed checker, without touching the old results:

- both certified test certificates pass the new structural checks, so the first two gaps didn't occur in them;
- for the zero-product columns we generated supplementary harnesses with the original settings, 241 for 06267 and 264 for 04083, and all were VERIFIED;
- coverage is now complete in every shard.

So the two certifications stand. But their justification now includes this post-submission audit, and we present it as supplementary evidence, not as part of the original result."

**D.**
- **P1** (commit `08b682be`): traversal check (M1 accepted by a mocked old loader, so this was a real false-acceptance path), own-chain fact citation, shard placement, a single clamp-closure function, zero-product assertions, and an independent coverage module derived from CSR rows, not from the renderer. 25 closure tests.
- **P2** (commit `d4d8a752`): 7 exports, all structural PASS; 1,510 supplementary harnesses, all VERIFIED, 241.2 s summed; coverage COMPLETE in 35 shards; 0 unexplained or duplicated labels.
- **Rule.** Old shard summaries were never edited; the new aggregator refuses old summaries, so old results cannot silently inherit the new checker.

**Src:** P1, P2; SC C-11.
**Conf:** HIGH.
**Open:** a residual trusted base remains (Q3).
**Slide:** 21.

### 11. Why did 54 pairs fail at the finder? (MODERATE)

**T.** "For those pairs the integer CROWN bound on the margin, true class minus some competitor, stayed below one, so no certificate was exported and ESBMC never ran. The median of the worst margin across the 54 pairs is about minus 6,000 integer units, so these aren't near misses.

**Diagnostics (validation only, after submission, on the two closest misses).**
- With the input fixed at a single image, the bound loses only 184 to 333 units.
- When it inherits the intermediate bounds computed at radius one, it loses 2,600 to 4,500.
- So the loss is mostly in loose hidden-layer bounds, not the final layer.

**What we tried.** Slope optimization, a one-byte input split, and a two-neuron relational fact. Each tightened something; one margin went from minus 876 to minus 647. None certified an extra image.

This tells us where to work, not that those pairs are non-robust."

**D.**
- Docs in the worktree: `finder_diagnostic_spec_013_016.md`, `P3_*`, `P3b_*`, `P3c_*`, `IP_partition_016.md`, `IR_upstream_016.md`, `IR_encoding_016.md`.
- I-R ended INCONCLUSIVE: ESBMC was undecided within 60 s in both encodings.

**Src:** paper §V-A; *CRE* §4.
**Conf:** HIGH.
**Open:** none.
**Slide:** 22.

### 12. Would more memory have certified the 16? (MODERATE)

**T.** "Possibly, but it's not shown. Those pairs passed the finder, and their checks were killed when host free memory fell below the 6 GiB guard. The in-flight obligations ended as UNKNOWN or MEMOUT, never FAILED. Each single call has a 4 GiB limit, and no single call needed more; the problem was many concurrent jobs plus other processes on the host.

**Indirect evidence.** A later validation campaign on a stable machine, 20 images at four jobs, had ESBMC close 5 of 6 finder-positive images. That suggests the aborts were mostly environmental. But it's a different sample, and we never add it to the test result."

**D.**
- Validation campaign 2026-10-14: n = 20, seed 20261014; 5/20 VERIFIED (Wilson 11.2–46.9%); 13 finder-inconclusive; 1 misclassified; 1 low-memory abort; 45,836–76,383 obligations; 13–23 h summed per image (*CRE* §4).
- Paper §V-A shows the ceiling of 22.5%.

**Src:** *proto* amendments; *CRE* §2, §4.
**Conf:** HIGH.
**Open:** whether a given aborted test pair would certify is unknown.
**Slide:** 22, 23.

### 13. What does AAOS contribute? Is AAOS verified? (MODERATE)

**T.** "AAOS is the target deployment environment, and the board results are measurements in that environment.

**What we did.** We built the AOSP car target for the VIM3, Android 16, userdebug. We pushed a statically linked AArch64 executable of the certified C with adb, pinned it to the A73 cluster with taskset, and ran it from adb shell. We compared its integer outputs with the host: bit-exact on 7,830 images. We measured latency and memory.

**What we did not do.** We use no AAOS service, API, HAL or app framework, and we verify nothing about AAOS. The formal result ends at the C source and doesn't depend on AAOS at all.

On the same SoC, plain embedded Linux would likely behave similarly, but we didn't measure it. The value is showing that the certified artifact runs unmodified and bit-exactly in an AAOS build on automotive-class hardware."

**D.**
- **Build:** `aosp_yukawa_car`, BP1A.250505.005.B1, kernel 7.1.0 mainline, 4 KiB pages.
- **Procedure:** binary and data hashes checked against the bundle manifest (paper §IV-C, Table II; `tools/ssv2026/VIM3_README.md`).

**Src:** paper §I, §IV-C; *CRE* §7.
**Conf:** HIGH.
**Open:** the title may suggest more AAOS integration than exists (presentation risk, not a scientific error).
**Slide:** 6, 16; backup 26.

### 14. What's next? (MODERATE)

**T.** "Three directions follow from where the margin is lost:

1. **Tighter intermediate bounds.** For example, optimized relaxations inside the bound chains, or MILP- or ESBMC-tightened box facts as a new fact source. Each needs its own checker rule.
2. **Input-domain splitting,** with a composition rule that is itself proved.
3. **Cheaper harness encodings.** Our cost is linear in exported terms, so fewer or narrower terms reduce both time and memory.

On the engineering side: a certified build with a narrower accumulator and int16 storage, so the certified file is also the fast and small one."

**Src:** paper §VII; *CRE* §4.
**Conf:** HIGH (these are directions, not results).
**Slide:** 17.

### 15. Is the monolithic baseline fair? (HIGH)

**T.** "The comparison favours the monolithic side.

- **Easier property.** The monolithic rows check an interval property, that outputs stay within bounds. They do not check robustness.
- **Smaller scope.** Except for one whole-network run, they cover only layer 0, 24 or 48 of the 6,144 first-layer neurons.
- **Better solver.** We used Bitwuzla there, because Z3 ran out of memory even on the smallest layer-0 case.

Even so, it verifies 24 neurons with 12 free input bytes and fails at 18 free bytes or 48 neurons, and the whole-network run times out in symbolic execution.

The decomposed rows prove the harder property, a positive margin over the full ball, for all 14,123 neurons. So the comparison isn't 'same property, faster'. It's that the monolithic encoding doesn't reach the network at all on this file."

**D.**
- **Table IV:** whole network, Z3: 600 s TIMEOUT, 2.8 GiB. L0 12 free bytes: 186 s, VERIFIED, 4.4 GiB. 18 free bytes: 270 s, OUT_OF_MEMORY, 4.6 GiB. 48 neurons, concrete input: 122 s, OUT_OF_MEMORY, 5.0 GiB.
- **Limits:** 600 s / 5g.
- **Z3 vs Bitwuzla** at layer 0: memory note `monolithic-esbmc-wall-layer0`.
- **Caveat:** the baseline was measured on validation image 3652 (`output/ssv_scalability_20260928/`), not on a test image. Inference: the paper's Table IV does not name the image for the monolithic rows; per the memory note, they come from 3652.

**Src:** paper Table IV, §V-B.
**Conf:** HIGH for the numbers; MEDIUM that the monolithic rows used image 3652 (from the memory note; verify in `output/ssv_scalability_20260928/TABLES.md`).
**Open:** which image the monolithic rows used.
**Slide:** 13.

### 16. How do local proofs compose? (HIGH)

**T.** "Every layer has an admissible input region A and a proved output region G. ESBMC proves, for every input in A, that the C layer's output lands in G. That's equation 4, discharged per block or per chain step.

**The two composition conditions.**
- Python checks that G of each layer lies inside A of the next; that's equation 5.
- It also checks that the first A contains the encoded input ball, and that the last G implies a positive margin.

Then, by induction over layers, every input in the ball yields a correctly classified output.

**Splitting a layer into blocks of output neurons** is sound because each block is the same computation with the same parameters, format and input contract, restricted to its outputs, and the blocks cover every output. That's the block rule in our methodology. The chains work similarly: each fact has exactly one verified source, and the dependency graph must be closed."

**D.**
- **Block rule** (`docs/ssv2026/methodology.md`): (∀b, {Al} Cl|Jb {Gl|Jb}) ⇒ {Al} Cl {Gl}, only with the same quantized parameters and Q/I/F in every block.
- **Chain soundness:** a CROWN chain is a linear lower bound of a margin or neuron in terms of earlier-layer variables. Each back-substitution step replaces layer-l variables by affine expressions plus ReLU relaxation constants proven by lemmas, and the final concretization uses box facts. The integer residual of the rounding is bounded per column (affine harness asserts).

**Src:** paper §III-C; `methodology.md`.
**Conf:** HIGH.
**Open:** the step-linkage check in Python (Q3).
**Slide:** 9.

### 17. How does the certificate refer to the deployed weights? (HIGH)

**T.** "Through a binding step.

- **Python check.** Python parses the deployed C file, which is identified by its SHA-256. It reconstructs each layer's sparse matrix from the arrays and loop geometry and checks an exact ordered match with the certificate's layers. A test confirms that permuting a single weight is rejected.
- **ESBMC corroboration.** Separately, ESBMC runs verbatim slices of the deployed file on sampled rows. It can't do all rows, because the whole file is too big for it to load.

So binding is trusted Python with sampled ESBMC corroboration, and it's listed in our trust base. Making it fully ESBMC-checked would need per-layer functions in the generated C, which changes the file hash."

**D.**
- **Binding function:** `bind_layers_to_deployment`.
- **Sampled ESBMC slices:** row 0 of every layer, plus layer-0 rows 24 and 96. A +1 weight mutant is detected by Bitwuzla in 2.4 s but TIMEOUT on Z3 (memory note `esbmc-binding-lemma-slices`).
- **Real-data control:** P1 loader result `EXACT_ORDERED_MATCH` on 06267.

**Src:** paper §III-B ("A trusted Python binding step … with sampled ESBMC corroboration"); P1 item 4.
**Conf:** HIGH.
**Open:** binding is not fully machine-checked by ESBMC.
**Slide:** 10, 21.

### 18. How are overflow, rounding, saturation and order modelled? (HIGH)

**T.** "The harnesses use the same integer code as the deployed C. Per neuron:

1. multiply-accumulate into a signed 128-bit value, in a fixed loop order;
2. divide by 256 with round-half-away-from-zero;
3. add the quantized bias;
4. clamp to the 16-bit range;
5. on hidden layers, apply ReLU and clamp again.

The lemmas call the deployed helper functions, for example `clamp_to_signed_range_i128`, so clamping is modelled exactly, not idealized.

**Order.** Integer addition is associative when nothing overflows, so order only matters through overflow.

**Overflow** is ruled out by a static envelope: number of terms times maximum input times maximum weight, checked per layer to be below 2 to the 127. The largest layer envelope is 33,948,696,576, below 2 to the 35. That check is Python, not ESBMC, and it's in the trust base."

**D.**
- **Generator:** `src/backends/c_qnn_generator.py` L60–83.
- **Envelope:** `src/backends/conv_fixed_point.py` L100–129 (`accumulator_envelopes`).
- **Derivation of the bound** (ASSUMED, derived): fan-in ≤ 6,144, |input| ≤ 2^15, |w| ≤ 1,349 (memory note `certified-c-int64-storage`), giving < 2^39 by hand; the recorded envelopes (proof_summary.json) give a maximum of 33,948,696,576 < 2^35.
- **Measured accumulators** < 2^35 (*CRE* §3).
- **Rounding:** (n + 128)/256 for n ≥ 0, mirrored for n < 0, using C truncating division.
- **Post-hoc overflow checks** (validation 3652): `--overflow-check` VERIFIED 29 lemmas and 3 ReLU chunks; UBSan clean on 15 ground affine chunks.

**Src:** paper §III-B; code as above.
**Conf:** HIGH.
**Open:** none of substance.
**Slide:** 7; backup 19.

### 19. Does the verified C correspond to the binary? (HIGH)

**T.** "The proof is about the C source with hash `dd535f54…`. The board runs a GCC 13.3 static build of that same file, and the bundle manifest checks the binary and data hashes.

The link from source to binary is then measured: identical 43-logit outputs, host versus board, on all 7,830 validation images, for both QNN builds. The host outputs in turn match the Python integer reference on all 12,630 test images.

That's strong testing evidence, but it's not translation validation or a verified compiler. It also doesn't exercise the 3 to the 3,072 inputs of a certified region. We say explicitly that we don't prove compiler correctness or binary equivalence."

**Src:** paper §III-B, §V-D, §VI; *CRE* §8.
**Conf:** HIGH.
**Open:** no CompCert or translation validation (future work).
**Slide:** 6, 14.

### 20. Is the int16 build certified? (HIGH)

**T.** "No. The certified file stores everything as `int64_t`. The compact build uses `int16_t` with identical arithmetic, but it's a different file with a different hash. Its correspondence is measured: zero logit mismatches on 7,830 validation images, on host and board.

And to be clear about memory: the certified build uses more memory than float32, 3,132 against 1,856 KiB resident. Only the uncertified compact build is smaller, at 1,260 KiB.

Certifying the int16 file would need a new certificate. The proof structure should carry over because the arithmetic is the same, but that's not done."

**D.**
- **Static text+data:** int64 3.01 MB, int16 1.17 MB, float32 1.79 MB.
- **Parameter values:** int64 2.46 MB; int16 614,422 B (307,211 × 2 B).
- **Layer storage:** the depthwise layer is stored dense in all builds, 767 of 147,456 entries non-zero (*CRE* §3).

**Src:** paper §V-C, §VI; *CRE* §3.
**Conf:** HIGH.
**Open:** none.
**Slide:** 14; backup 25.

### 21. The slide-3 example is quantization, not implementation (MODERATE)

**T.** "That's right. The tie example comes from rounding the weights, so a verifier for the quantized model, for instance a MILP encoding, would also capture it. I use it because it's the simplest way to show that a real-valued guarantee doesn't transfer.

The implementation adds more on top: the specific rounding mode, where rescaling happens, saturation, accumulator width and storage types. A model-level analysis might idealize any of these. Because we check the C semantics, our guarantee covers all of them for the file that runs."

**Conf:** HIGH.
**Slide:** 3; see `06_slide_improvements.md` item S3.

### 22. Do you verify the float network? (MODERATE)

**T.** "No. The float32 model is the training source and an accuracy reference: 91.32% against 91.35% for the deployed C on test. All formal results are about the integer C program. We don't claim anything about the float model's robustness, and we don't bound the float-to-integer error the way QEBVerif does."

**Conf:** HIGH.
**Slide:** 6.

### 23. Why integer CROWN and not α/β-CROWN or MILP? (MODERATE)

**T.** "Two reasons.

1. **Exact checkability.** Every coefficient, relaxation constant and rounding term in the certificate has to be checkable exactly in C. A floating-point bound from a standard tool doesn't account for our rounding and clamps, and its constants aren't exact integers. So we adapted CROWN's back-substitution to work over exact integers, with explicit rounding residuals.
2. **Untrusted finder.** Since the finder is untrusted, the choice affects completeness, not soundness. Any method that produces a checkable certificate could plug in.

We did not benchmark α/β-CROWN or a MILP finder in this study. Optimized slopes, which is α-CROWN's idea, were tried afterwards in our diagnostics, with partial gains. MILP- or ESBMC-tightened facts are a direction we plan."

**Src:** paper §II-C; *CRE* §4.
**Conf:** HIGH.
**Open:** no comparison with α/β-CROWN.
**Slide:** 8.

### 24. Is 12–20 h CPU time? (MODERATE)

**T.** "It's the sum of per-call ESBMC elapsed time: 42,541 seconds for 06267 and 73,714 for 04083, that is 11.8 and 20.5 hours. It isn't CPU time, and it isn't wall-clock. Jobs ran in parallel, mostly four at a time. On validation images a check took about three to five hours of wall-clock at four jobs.

The submitted draft said 'CPU-hours'. The camera-ready corrects it."

**D.** 04083 is inflated because part of it ran at 12 concurrent jobs under memory contention (paper §V-B).
**Conf:** HIGH.
**Open:** test-image wall-clock not reported.
**Slide:** 13.

### 25. 8.4 GiB vs 4 GiB? (MODERATE)

**T.** "4 GiB is the ESBMC memory limit per call, and every call stayed within it. 8.4 GiB is the peak resident memory summed across all concurrent ESBMC jobs for 04083, which partly ran at 12 jobs. The monolithic numbers in the same table are per single run."

**Conf:** HIGH.
**Slide:** 13.

### 26. Why 80 images, how chosen, pre-registered where? (MODERATE)

**T.** "The images are a uniformly random draw without replacement from the 12,630 test images: a numpy permutation with seed 20260925, first n.

The protocol file was committed to our repository before any verification run on test data. It pins the image list, the radius, all verifier source hashes, the deployment hash, the limits and the outcome rules.

On n: the first draft of the protocol said 100. The same day, before any test verification, we reduced it to the first 80 of the same permutation and moved the launch cutoff earlier, to fit the time we had. So n was set by budget, not by a power analysis.

'Pre-registered' here means fixed in a versioned protocol before outcomes. It's not a public registry."

**D.**
- **Git:** `92f17ea2` (2026-09-25 05:50; n = 100, cutoff 2026-10-02); `049764a4` (2026-09-25 22:04; n = 80, cutoff 2026-09-28 04:00).
- **Ordering:** SC C-11 states the reduction preceded any test output; amendment 1 records that screening finished on 2026-09-26.
- **Not disclosed:** neither paper version mentions the n reduction.

**Src:** *proto*; git log; SC C-11.
**Conf:** HIGH on the facts. MEDIUM that no test-split output of any kind existed at 22:04 on 2026-09-25 (based on SC C-11 and the amendment timeline, not re-checked against file timestamps).
**Open:** verify against output timestamps on the external disk if this becomes contentious.
**Slide:** 11.

### 27. Why int64 storage and 128-bit accumulators? (MODERATE)

**T.** "The generator was designed for verification first. A signed 128-bit accumulator can't overflow for any 16-bit format and any layer size we use, so no range argument is needed per network. `int64` storage kept one type across layers. Both choices cost us on the A73: the 128-bit multiply-add is the ten-instruction loop.

The measured accumulators stay below 2 to the 35, so a 64-bit accumulator with 32-bit operands would suffice, as one `smaddl` per term, with int16 storage. That would be a new file and a new hash, so it would need its own certificate."

**Conf:** HIGH (design rationale per generator code; speed-up not measured).
**Slide:** 15; backup 19.

### 28. Are latency differences significant? (MODERATE)

**T.** "Each build ran three passes over the 7,830 validation images, 23,490 single-image inferences, on one A73 core pinned with taskset.

- **Medians:** 22.0 ms for float32, 31.7 for int64, 27.9 for int16.
- **Spread:** p95 is within 0.2 ms of the median, and the three-pass medians agree.

So the 6-to-10 ms gaps are many times the run-to-run spread. We didn't report a formal test, and there are caveats: no warm-up runs were discarded; frequency and throttling weren't observable; and we saw isolated maxima of 63 to 70 ms we can't explain. It's one board, one compiler, one flag set."

**Src:** paper §IV-C, §V-C; submitted (2) for "no warm-up discarded".
**Conf:** HIGH.
**Slide:** 14.

### 29. What's special about the two certified images? (MODERATE)

**T.** "Both were finder-positive: the CROWN screen proved every margin, and their checks happened to complete. Their minimum screen margins were 584 for 06267 and 2,552 for 04083. Finder-positive pairs have tighter relaxations around them, so the certified pairs are not a random subset. That's why we describe a pipeline rate, not a robustness rate of the model."

**Src:** `RESULTS_SO_FAR.md` Table 3.
**Conf:** HIGH.
**Slide:** 12.

### 30. How would it fit a real perception pipeline? (MODERATE)

**T.** "Today the guarantee covers one component: the classifier's integer program on a resized crop, for specific inputs and radii. A real pipeline has a camera, an ISP, detection, tracking and a vehicle interface, and none of these is covered.

I'd see this as evidence that fits into a broader assurance argument: it shows that the deployed arithmetic behaves as certified on the regions you care about, alongside testing and safety-process evidence. Integration as an NDK library or behind a HAL is engineering we haven't done. We make no ISO 26262 claim."

**Conf:** MEDIUM (opinion; the scope facts are HIGH).
**Slide:** 16, 26.

### 31. Is decomposition a contribution? (MODERATE)

**T.** "Not by itself. Assume–guarantee reasoning and layer-wise decomposition for neural networks are well established. What's specific here:

- the decomposition is checked against bit-precise C semantics, with every constant recomputed in C;
- the certificate carries the rounding residuals and clamp cases explicitly;
- we measure where it stands: complete-network coverage versus monolithic BMC at 24 to 48 neurons, at linear cost in certificate size."

**Conf:** HIGH.
**Slide:** 5, 9.

### 32. Why not 8-bit? (MODERATE)

**T.** "We evaluated predefined 8-bit configurations on validation only. The best, Q3.4, reached 80.75%, below our 90% accuracy gate. There's also a verification subtlety. With four fractional bits, the input encoding divides a byte by 16, so a one-byte change often vanishes after rounding. That makes 8-bit look easier to verify for the wrong reason.

We later ported the finder to Q3.4 and tried it on validation images at radius one: none of the six we tried closed. So 8-bit isn't automatically more verifiable."

**D.** Other 8-bit formats: Q4.3 65.57%, Q2.5 71.56% on validation (memory note `monolithic-esbmc-wall-layer0`).
**Conf:** HIGH.
**Slide:** 11.

### 33. Can someone reproduce this? (MODERATE)

**T.** "Every run pins source hashes, seeds and limits, and the protocol with its three amendments is versioned. The board bundle carries SHA-256 manifests, and the outcome ledgers keep both primary and rerun records. The repository is currently private. Releasing the generated C, the harnesses, the protocol and the scripts is an authors' decision we're working on. Until then, it's available on request."

**Conf:** MEDIUM. The "on request" wording depends on the authors' decision; confirm before saying it.
**Open:** artifact release not decided.

### 34. Does quantization reduce robustness? (MODERATE)

**T.** "We didn't measure that. We verify the deployed integer program only. We don't certify the float model at the same radius, so we have no paired comparison. It would be an interesting follow-up."

**Conf:** HIGH.

### 35. `--interval-analysis` is trusted code (HIGH)

**T.** "Correct. The pinned profile enables ESBMC's interval analysis and its simplification. Those options let ESBMC's abstract interpreter add assumptions and simplify assertions, so it's part of the trust base.

We pinned them before the campaign and didn't change them. Afterwards, on one validation image, we re-ran 66 sampled obligations without the flags, and all stayed VERIFIED. That's sampled, post-hoc and on validation, so it's reassurance, not a re-proof of the test certificates. A declared secondary run without the flags could only downgrade a result."

**Src:** memory note `interval-analysis-ablation`.
**Conf:** HIGH.
**Open:** test certificates not re-run without the flags.
**Slide:** 21.

### 36. Literal-array box harnesses (HIGH)

**T.** "In box mode, ESBMC proves several pieces, all on the deployed arithmetic:

- symbolic lemmas that the encoder, the rounding step, and clamp with ReLU are monotone;
- ground harnesses that recompute every proposed interval endpoint and check it equals the certificate;
- a non-vacuity check on the input box.

The step that sign-split endpoints of an affine form bound every point in the box is standard interval arithmetic. In this mode it is a mathematical argument, not an ESBMC obligation. So I'd describe box facts as ESBMC-checked endpoint arithmetic plus proved monotonicity, combined by a textbook argument that sits in the trusted part. The slide's phrase 'on the verbatim C' is shorthand for that."

**Src:** `src/verification/conv_proof.py` L630–732; `interval_lemmas.py`; `interval_lemma_parts.py`; SC C-03.
**Conf:** MEDIUM-HIGH. I read the lemma list and harness renderers; I did not trace every call path of the box-ledger producer used in the test campaign.
**Open:** confirm that no additional symbolic affine lemma exists in the protocol path (`run_crown_chain_v2_protocol.py` → `conv_proof`).
**Slide:** 10, 20.

### 37. Why 8 misclassified? (LOW)

**T.** "Eight drawn images are misclassified by the deployed C at the centre, so property 2 already fails without any perturbation. They have no certificate to find. We keep them in the denominator and count them separately from solver results. Eight of 80 is 10%, consistent with an 8.65% test error."

**Conf:** HIGH.
**Slide:** 12.

### 38. Why VIM3? Why not the NPU? (LOW)

**T.** "AOSP provides a car target for it, `aosp_yukawa_car`, so we could run a real AAOS build. The A311D has big Cortex-A73 and little A53 cores, so we can pin to a realistic application core. The NPU runs vendor-compiled kernels whose arithmetic we can't see or verify. Our guarantee ends at the C source, so we evaluated the CPU path."

**Conf:** MEDIUM ("realistic" is opinion; the build and target facts are HIGH).

### 39. Energy? (LOW)

**T.** "Not measured. We had no external power instrumentation, and the board didn't expose frequency or governor information."

**Src:** submitted (2) §IV-C. **Conf:** HIGH.

### 40. Before or after resizing? (MODERATE)

**T.** "After. The region is an L-infinity ball over the 32-by-32 RGB byte image produced by centre-aligned nearest-neighbour resizing. The verification boundary starts at that preprocessed tensor. The original image, the resize and detection are outside it."

**Src:** paper §III-A, §IV-B. **Conf:** HIGH.

### 41. Do you prove no saturation? (MODERATE)

**T.** "No. Our contracts include the clamp, so saturating inference is modelled exactly as it runs. Absence of saturation would be a stronger property, and we don't claim it. One ReLU lemma class does assume no upper saturation, but there it's an explicit assumption that must itself be justified by a proved fact."

**Src:** `crown_chain_v2.py` L1028–1031 (`nosat_upper`); `methodology.md`.
**Conf:** HIGH.

### 42. Why not pool validation results? (MODERATE)

**T.** "They answer different questions. The test campaign is the pre-registered result. The validation campaign came later, on a different sample, with a stable machine, as a diagnostic. It certified 5 of 20. Pooling would mix a protocol result with a development result, so we keep it separate."

**Conf:** HIGH.

### 43. Why Z3? (MODERATE)

**T.** "The `paper-z3` profile was pinned in the protocol after the validation pilot, where all 58,695 harnesses verified with it. A TIMEOUT or UNKNOWN never counts as VERIFIED, so a weaker solver can cost completeness but can't create a false certificate. Bitwuzla was better for the large monolithic layer-0 queries and for catching a wrong-weight mutant. For mutation testing we'd use Bitwuzla."

**Conf:** HIGH.

### 44. Ties? (LOW)

**T.** "The property is strict: the true logit must be greater than every other logit. A tie therefore fails the property, whichever index the C argmax would pick."

**Conf:** HIGH.

### 45. QEBVerif? (LOW)

**T.** "QEBVerif bounds the difference between a real-valued network and its quantized version at the model level. We don't bound that error. We verify the classification of the integer program directly. The two are complementary."

**Conf:** HIGH.

---

## Part B — Challenge pass on HIGH and CRITICAL answers

Each entry asks: "Does your evidence really establish what you just claimed?"

| Q | First-draft wording | Problem | Revision (already applied in 03 and above) |
|---|---|---|---|
| 1 | "ESBMC verifies the network bit-precisely by composition" | Conflates local and global: composition is Python | "ESBMC proves local obligations; the network claim is conditional on a trusted composition." |
| 2 | "No counterexamples were found, so failures are due to the method" | Unsupported: the pipeline cannot find counterexamples | "Zero refuted = no obligation failed; no falsification search was run; inconclusive carries no information either way." |
| 2 | Slide 17: "Limited by the finder, not by counterexamples" | Same overstatement on a slide | See `06_slide_improvements.md` S1 |
| 3 | "Only ESBMC and Z3 are trusted" | False: binding, step linkage, closure, overflow envelope and the interval argument are trusted | Full list, grouped |
| 4 | "The 2.5% shows the approach works" | It shows feasibility on 2 images, not that the approach works in general | "Feasibility and cost; usefulness depends on finder precision" |
| 4 | "54 + 16 are not failures of the method" | 54 are failures of the method's finder | "The checking stage isn't what limits the rate; the finder is" |
| 5 | "The rerun cannot change the outcome" | It did change the outcome, from 1 to 2 | "The rerun cannot produce a VERIFIED the primary configuration could not: same obligations and limits. It completed work the primary run lost to memory." Also flag the 16-vs-17 amendment bookkeeping as unresolved. |
| 6 | "Fixed-point is slow because of `__int128`" | Instruction count is evidence, not a cycle profile | "Consistent with the disassembly"; cause stated with MEDIUM confidence; no speed-up claimed |
| 6 | "A 32-bit accumulator would fix it" (from *CRE* §3) | Contradicts accumulators up to 2^35 | Use "64-bit accumulator (`smaddl`)" |
| 7 | "We outperform QNNVerifier" | Not run | "A QNNVerifier-style monolithic baseline on our file" |
| 8 | "ε = 1 covers sensor noise" | Unvalidated physical interpretation | "Bounded pixel variation of the resized crop; no physical claim" |
| 9 | "Cost is linear, so it scales" | Linear in certificate terms, not network size; depth breaks precision first | Explicit "no scaling claim" |
| 10 | "The checker was sound" | Demonstrated gaps existed at submission | Disclose the gaps, the re-audit result, and its post-submission status |
| 15 | "Decomposition is faster than monolithic" | Different properties and solvers | "Monolithic doesn't reach the network even on an easier property with the better solver" |
| 16 | "Block decomposition is always sound" | Only with identical parameters, Q-format and input contract, and full output coverage | Conditions stated |
| 17 | "ESBMC checks the binding" | Only sampled rows | "Trusted Python, sampled ESBMC corroboration" |
| 18 | "ESBMC proves no overflow" | It's a Python envelope; `--overflow-check` was not pinned | Stated as Python, with post-hoc sampled checks as reassurance only |
| 19 | "The board runs the verified program" | It runs a compiled binary; parity is tested on 7,830 inputs only | "Proof ends at the source; parity is measured" |
| 20 | "QNN uses less memory" | Only the uncertified int16 build does | Stated with numbers for all three builds |
| 35 | "The flags don't matter" | Sampled, validation-only, post-hoc ablation | "Reassurance, not a re-proof" |
| 36 | "Box blocks are proved on the verbatim C" | Box harnesses are ground; the interval argument is mathematical | Precise description, MEDIUM-HIGH confidence |

**Contradictions found between the manuscript and the documentation:**

- **C1.** Paper "Solver CEX" column and "reported as refuted" vs a protocol with no REFUTED class. This is a wording issue; it does not change any number.
- **C2.** Amendment 3 lists 16 aborted images vs 17 in the primary column. UNRESOLVED (072).
- **C3.** *CRE* "32-bit accumulator" vs measured < 2^35. The *CRE* doc is wrong, not the paper.
- **C4.** `RESULTS_SO_FAR.md` median "−1,975" vs paper −6,038.5. The paper is right for the 54 pairs (*CRE* §0).
- **C5.** `RESULTS_SO_FAR.md` "rerun pending" for 11 images vs the actual re-attempts, all aborted again (*CRE* §2). The documentation is out of date; the paper is right.
- **C6.** Submitted (2) "per-layer fixed-point quantization" contribution vs the global Q7.8. Fixed in (10).

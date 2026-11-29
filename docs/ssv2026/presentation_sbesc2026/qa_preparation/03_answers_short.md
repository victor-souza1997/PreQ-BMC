# 03 — Short spoken answers (15–25 s each)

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

These are the revised answers, after the challenge pass in `04_answers_technical.md` §B, updated for v4 after the Codex review (see `../CODEX_REVIEW_RESPONSES.md`). Numbers match `07_quick_reference.md`.

Use a **[limit]** sentence whenever an answer touches one, and say it plainly rather than defensively.

---

**1. Does ESBMC verify the whole network?**
No, and we don't claim it does. ESBMC proves each local obligation: about 49 to 51 thousand small harnesses per image, on the exact integer arithmetic. Composing them into the network claim is a Python procedure we trust: dependency closure, the binding to the C arrays, and linking the chain steps. So the network-level result is conditional on that composition. That's on slide 10.

**2. Could your pipeline have found a counterexample?**
Our pipeline certifies; it doesn't search for counterexamples. The protocol treats a failed chain obligation as a wrong certificate, not as a counterexample. Also, ESBMC did report FAILED in one place: the interval-box stage could not prove the margins, because boxes allow logit combinations the network may never produce. The CROWN chains then proved them for the two certified images. So: no concrete counterexample was produced, but we ran no falsification search, and the 70 unresolved pairs could go either way.

**3. What is in your trusted base?**
ESBMC and Z3 with our pinned settings, plus the Python parts: the dependency closure, step linkage and clamp rules, the binding of certificate layers to the C arrays, which ESBMC only spot-checks on sampled rows, and a static bound that rules out accumulator overflow. The compiler, the binary and the board are outside the guarantee.

**4. 2.5% is very low — is this useful?**
It's low, and we report it as it is. The point is feasibility and cost: that you can certify the complete deployed C at all, and what it takes. The finder removed most candidates: 54 pairs had a margin bound below one. Of the 18 that passed, memory stopped 16 before the checks finished. Even if all 18 had verified, the ceiling would be 22.5%.

**5. Isn't the rerun a second chance?**
That's why we report both rows. The pre-registered primary result is 1 of 80. The rerun kept the same certificates, harnesses, per-call limits and outcome rules; only the number of parallel jobs changed, which changed whether a check could finish before the memory guard aborted it. It resumed the aborted images; one more completed, the other 16 aborted again.

**6. Why is fixed-point slower? NEON?**
We checked the binaries. No build uses NEON in its multiply-accumulate loops, not even float32. The float loop is 6 scalar instructions per weight; ours is 10, because our generator accumulates in 128 bits, which on AArch64 takes two multiplies and a carry chain. On the x86 host, the int16 build is actually faster than float. So it's this generated code on this board, not fixed-point in general.

**7. What's new compared with QNNVerifier, CEG4N, Quadapter?**
CEG4N and Quadapter synthesize quantization formats; we take a fixed format and a given C file. QNNVerifier checks a C implementation as one SMT query. We didn't run it; our separate baseline ran ESBMC directly on our compact C file, and verified at most 24 first-layer outputs. Our contribution is the integration: an untrusted integer CROWN finder whose steps are re-checked by ESBMC against the deployed arithmetic, composed into a complete-network certificate, evaluated in a pre-registered campaign.

**8. Why ε = 1 byte? Physical attacks?**
One byte is the smallest nonzero change in our input domain, and even there the bounds are the limiting factor. It already covers up to 3 to the 3,072 images per region. But it's a pixel-level perturbation of the resized 32×32 crop. It says nothing about stickers, lighting, blur or the camera pipeline, and we don't claim it does.

**9. Will it scale?**
We can't claim that. Checking cost is linear in the size of the certificate, about 180 microseconds per multiply term. But bound precision is the real wall: on a deeper model we tried during model selection, interval boxes became vacuous by the fourth block. So scaling needs tighter intermediate bounds first. We studied one 14-thousand-neuron network.

**10. Was the checker correct at submission?**
After submission we hardened it and found real gaps. A chain could skip a layer, a fact could cite another neuron's chain, and zero-product columns weren't asserted. We re-audited both certified test certificates under the closed checker. They pass the structural checks, and the missing columns were checked in supplementary harnesses, all verified. The results stand, but that's post-submission evidence and we label it that way.

**11. Why did 54 pairs fail at the finder?**
CROWN couldn't prove a margin of at least one for some competitor class. The median shortfall is large, about minus 6,000 in integer units. Our post-submission diagnostics, on validation data only, trace most of the loss to loose intermediate bounds inherited at ε = 1. Several refinements tightened bounds, but none certified an extra image. So yes, tighter intermediate bounds are the lever.

**12. Would more memory have helped the 16?**
Possibly, but we can't claim it. Those aborts came from host memory pressure: the in-flight chain checks ended UNKNOWN or MEMOUT, none FAILED. On a separate validation campaign on a stable machine, ESBMC closed 5 of 6 finder-positive images. That suggests the aborts were largely environmental, but it's a different sample, and we don't count it.

**13. What does Android Automotive contribute?**
It's the deployment target, not something we verify. We ran the certified C as a native executable on an AAOS build of the VIM3, an Android 16 pre-release, via adb shell, and its integer outputs matched the host. No AAOS service, API or HAL is used or verified. Integration through the NDK or a vehicle HAL is future work.

**14. What's next?**
Tighter intermediate bounds, since that's where the margin is lost. Input-domain splitting with a proved composition rule. And cheaper harness encodings to cut cost and memory. Each of these needs its own checker extension, so ESBMC stays the judge.

**15. Is the monolithic baseline fair?**
It's not a controlled comparison, and I wouldn't sell it as one. The direct runs used the compact int16 file, a validation image and an interval property; the certificates use the int64 file, test images and the margin property. What it shows is where the configurations we tried stopped: directly, 24 first-layer outputs with 12 free bytes, out of memory beyond that, and a timeout on the whole network; composed, two complete certificates.

**16. Why does composition work?**
Each layer proves "if the input is in A, the output is in G". The link condition is that G of one layer is inside A of the next. Chain those, starting from the encoded input ball and ending with positive margins, and every input in the ball is covered. Splitting a layer into output blocks is sound because the blocks share the same parameters and input contract and together cover every output.

**17. How do you know the certificate uses the deployed weights?**
A Python binding step parses the deployed C arrays and checks they match the certificate layers exactly, in order. ESBMC corroborates that on sampled rows, because it can't load the whole file. So the binding is trusted Python with sampled ESBMC checks. We list it in the trust base.

**18. How are overflow, rounding, saturation modelled?**
Exactly as the C does it. 128-bit accumulation, divide by 256 rounding half away from zero, add the bias, clamp to 16 bits, then ReLU, then clamp again. ESBMC sees that code in the lemmas. Overflow is excluded by a static bound computed in Python: the largest layer envelope is about 3.4 times 10 to the 10, below 2 to the 35, far inside 128 bits.

**19. Does the verified C match the binary?**
The proof ends at the C source. The board runs a GCC build of the same file, checked by hash. Then we measured: identical logits on all 7,830 validation images. That's evidence, not proof. We don't verify the compiler or the binary.

**20. Is the int16 build certified?**
No. It has the same arithmetic but a different file and hash, so it would need its own certificate. Its link to the certified file is identical outputs on 7,830 images. The certified int64 file actually uses more memory than float32, and we say so.

**21. Isn't the slide-3 example just quantization?**
Yes, that example shows the quantization step, and a quantized-model verifier would see it too. The point is that the guarantee has to be about what actually runs. The C adds more on top: the rounding mode, saturation, accumulator width and order. We verify the C, so all of these are covered.

**22. Do you verify the float network?**
No. Only the integer C program. The float32 model is the training source and the reference for accuracy, latency and memory; we make no robustness claim about it.

**23. Why integer CROWN and not α/β-CROWN or MILP?**
Every constant in the certificate must be checkable exactly in C, including rounding terms. So we use an exact-integer variant of CROWN back-substitution. The finder is untrusted, so in principle any bound method could feed the checker. We didn't benchmark α/β-CROWN or a MILP finder here; MILP-tightened facts are one of our next steps.

**24. Is 12–20 h CPU time?**
No: it's ESBMC elapsed time summed over all calls. The submitted draft said CPU-hours; the camera-ready corrects that. Wall-clock is lower because jobs ran in parallel; on validation images checking took roughly 3 to 5 hours at four jobs. We didn't report wall-clock for the test images.

**25. 8.4 GiB vs a 4 GiB limit?**
Different things. 4 GiB is the limit per ESBMC call, and every call stayed within it. 8.4 GiB is the peak summed over all parallel jobs for image 04083, which partly ran at 12 jobs.

**26. Why 80 images? Pre-registered where?**
Eighty was set by the compute budget, as a prefix of one seeded random permutation of the test set. It was fixed in a committed protocol file, with the sources, limits and outcome rules, before any verification run on test data. It's not a public registry; "pre-registered" means fixed in our versioned protocol before any test outcome.

**27. Why int64 and 128-bit accumulators?**
The generator was built for verification first: it promotes to 128 bits before multiplying, and our static envelope shows the largest layer sum stays below 2 to the 35. That's convenient for verification and costly on AArch64. The envelope says a 64-bit accumulator would fit, but that would be a new file needing its own certificate.

**28. Are the latency differences significant?**
Each build ran three passes over 7,830 images, one thread with affinity to the four A73 cores, and p95 stays within 0.2 ms of the median. The gaps are 6 to 10 ms, far outside that spread in this run. We didn't run a formal test across sessions, and it's one board and one compiler setting.

**29. What's special about the two certified images?**
Their finder margins were positive and they happened to finish checking. Certification depends on how tight the relaxation is around that image, so the certified pairs aren't a random subset. That's why the rate describes the pipeline, not the model's robustness.

**30. How would this fit a real pipeline?**
Today it covers the classifier on a cropped, resized sign. Detection, the camera, preprocessing and the vehicle interface are outside. In practice you'd use it to certify the deployed classifier's arithmetic for specific inputs and radii, alongside testing and safety-process evidence. NDK or HAL integration is future work.

**31. Is decomposition a contribution?**
Decomposition by itself isn't new, and we don't claim it. What's specific here is checking every finder step against the deployed integer semantics: rounding residuals, clamps, the exact helpers. And measuring what that costs on a complete CNN.

**32. Why not 8-bit?**
Our 8-bit Q3.4 variant reached only 80.75% on validation, below our 90% gate. Also, with four fractional input bits, a one-byte change often disappears after encoding. So 8-bit would make verification look easier for the wrong reason.

**33. Can someone reproduce this?**
Every run pins source hashes, seeds and limits, and the protocol and its amendments are versioned. I can identify the protocol, the hashes and the artifacts we used. When and how they are published is the authors' decision.

**34. Does quantization reduce robustness?**
We didn't measure that. We only certify the integer program; we don't compare its robustness with the float model's.

**35. Isn't `--interval-analysis` extra trusted code?**
Yes, it's in the trust base: those flags let ESBMC's abstract interpreter add assumptions. We pinned them before the campaign. In a later check on a validation image, 66 sampled obligations were still verified without them. That's sampled evidence, not a re-run of the test certificates.

**36. How do literal-array box harnesses cover the ε-box?**
ESBMC proves symbolic monotonicity lemmas for the rounding and the clamp and ReLU, and the encoder's monotonicity. It then recomputes each interval endpoint exactly in C. The step from endpoints to the whole box is the standard interval-arithmetic argument, and that step is not itself an ESBMC obligation. So it's part of what we trust.

**37. Why 8 misclassified?**
Those 8 images are already wrong at the centre, so property 2 fails with no perturbation. We count them separately and keep them in the denominator. Eight of 80 is consistent with the model's 91% test accuracy.

**38. Why the VIM3, and not its NPU?**
AOSP has an Android Automotive target for it, so we could run a real AAOS build on a big.LITTLE Cortex-A73 board. The NPU runs vendor kernels we can't verify, and our guarantee ends at the C source. So we used the CPU.

**39. Energy?**
Not measured. We had no external power measurement, and the board didn't expose frequency or governor information.

**40. Before or after resizing?**
After. The region is over the resized 32×32 byte image; the resize itself is outside the verified boundary.

**41. Do you prove no saturation?**
No. Our contracts include the clamp, so saturating behaviour is modelled exactly. Proving that saturation never happens would be a stronger property, which we don't claim.

**42. Why not pool validation results?**
Different sample, different purpose. The test campaign is the result. A later validation campaign certified 5 of 20; we keep it separate and never pool it.

**43. Why Z3 for the chains?**
The solver profile was pinned in the protocol before the campaign. A TIMEOUT or UNKNOWN is never accepted as VERIFIED; the soundness of ESBMC and Z3 themselves is an assumption we state.

**44. Ties?**
The property is a strict inequality, so a tie counts as a failure, whatever tie rule the C argmax uses.

**45. QEBVerif?**
QEBVerif bounds the error between a real and a quantized network at the model level. We verify classification robustness of the generated C file. They're complementary.

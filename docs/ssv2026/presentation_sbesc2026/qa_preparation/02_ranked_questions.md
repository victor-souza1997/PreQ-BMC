# 02 — Ranked questions (45)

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

**Ranking.** Questions are ordered by likelihood × impact. Likelihood scores HIGH = 3, MEDIUM = 2, LOW = 1. Impact scores CRITICAL = 4, HIGH = 3, MODERATE = 2, LOW = 1. Ties go to the more likely question. Likelihood is an informed judgement, not a statistic.

**Reviewer lenses.**

| Code | Lens |
|---|---|
| A | Formal methods and SMT/BMC |
| B | Neural-network verification |
| C | Embedded and automotive |
| D | Methodology and reproducibility |
| E | Novelty |

**Categories.**

| Code | Meaning |
|---|---|
| VL | Very likely |
| LT | Likely technical |
| DM | Difficult methodological challenge |
| US | Uncommon but serious |

Slide numbers refer to `SBESC2026_SSV_PreQ-BMC.pptx`:

- **Main slides:** 1–18.
- **Backup slides:** 19 arithmetic, 20 harnesses, 21 trust base + re-audit, 22 inconclusive, 23 rerun, 24 scalability, 25 A73, 26 AAOS, 27 comparison.

Answers: short in `03_answers_short.md`, technical and deeper in `04_answers_technical.md`. Both use the same numbers.

## Summary table

| # | Question | Lens | Cat. | Likelihood | Impact | Slides |
|---|---|---|---|---|---|---|
| 1 | Does ESBMC verify the whole deployed network? What exactly does it prove? | A | VL | HIGH | CRITICAL | 8, 10, 21 |
| 2 | "None refuted, no counterexample" — could your pipeline have found one? | A, D | VL | HIGH | CRITICAL | 12, 17, 22 |
| 3 | What is in your trusted computing base? | A | VL | HIGH | CRITICAL | 10, 21 |
| 4 | 2.5% certified is very low. What does that number mean, and is the method useful? | B, D, E | VL | HIGH | HIGH | 12, 17 |
| 5 | Isn't the rerun a second chance that inflates the result? | D | VL | HIGH | HIGH | 12, 23 |
| 6 | Why is fixed-point slower than float32? Did you use NEON? | C | VL | HIGH | HIGH | 14, 15, 25 |
| 7 | What is new compared with QNNVerifier, CEG4N and Quadapter? | E | VL | HIGH | HIGH | 4, 5, 27 |
| 8 | Why ε = 1 byte? Does this say anything about physical attacks? | B | VL | HIGH | HIGH | 7, 16 |
| 9 | Will this scale to larger or deeper networks? | B, E | VL | HIGH | HIGH | 13, 24 |
| 10 | Was the checker itself correct when you submitted? | A | US | MEDIUM | CRITICAL | 21 |
| 11 | Why did 54 pairs fail at the finder, and would tighter bounds fix it? | B | VL | HIGH | MODERATE | 12, 22 |
| 12 | Would more memory or time have certified the 16 aborted pairs? | D | VL | HIGH | MODERATE | 12, 22, 23 |
| 13 | What does Android Automotive contribute? Is any of AAOS verified? | C | VL | HIGH | MODERATE | 6, 16, 26 |
| 14 | What would you do next to raise the certification rate? | E | VL | HIGH | MODERATE | 17 |
| 15 | Is the monolithic baseline a fair comparison? | A, E | DM | MEDIUM | HIGH | 13 |
| 16 | How do local layer proofs compose soundly? Why is block decomposition valid? | A | LT | MEDIUM | HIGH | 9 |
| 17 | How do you know the certificate refers to the deployed weights? | A | DM | MEDIUM | HIGH | 10, 21 |
| 18 | How are overflow, rounding, saturation and operation order modelled? | A | LT | MEDIUM | HIGH | 7, 19 |
| 19 | Does the verified C correspond to the binary you measured? | C | LT | MEDIUM | HIGH | 6, 14 |
| 20 | Is the compact int16 build certified? Your memory saving comes from it. | C | DM | MEDIUM | HIGH | 14, 25 |
| 21 | Your slide-3 example is a quantization effect, not an implementation effect. | B | LT | MEDIUM | MODERATE | 3 |
| 22 | Do you verify the floating-point network? | B | LT | MEDIUM | MODERATE | 6, 7 |
| 23 | Why integer CROWN rather than α/β-CROWN or MILP? | B | LT | MEDIUM | MODERATE | 8 |
| 24 | Is "12–20 hours" wall-clock time or CPU time? | D | LT | MEDIUM | MODERATE | 13 |
| 25 | Peak RSS is 8.4 GiB but the limit is 4 GiB — which is it? | D | LT | MEDIUM | MODERATE | 13 |
| 26 | Why 80 images, how were they chosen, and pre-registered where? | D | DM | MEDIUM | MODERATE | 11 |
| 27 | Why int64 storage and a 128-bit accumulator? | C | LT | MEDIUM | MODERATE | 15, 19 |
| 28 | Are the latency differences statistically meaningful? | D | LT | MEDIUM | MODERATE | 14 |
| 29 | What is special about the two certified images? | B, D | LT | MEDIUM | MODERATE | 12 |
| 30 | How would this fit a real automotive perception pipeline? | C | LT | MEDIUM | MODERATE | 16, 26 |
| 31 | Compositional verification is old. Is decomposition a contribution? | E | DM | MEDIUM | MODERATE | 5, 9 |
| 32 | Why not 8-bit? | B, C | LT | MEDIUM | MODERATE | 11 |
| 33 | Can someone reproduce this? Are the artifacts available? | D | LT | MEDIUM | MODERATE | — |
| 34 | Does quantization make the network less robust? | B | LT | MEDIUM | MODERATE | 3 |
| 35 | You rely on ESBMC's `--interval-analysis` — isn't that more trusted code? | A | US | LOW | HIGH | 21 |
| 36 | Box harnesses use literal arrays — how do they cover the whole ε-box? | A | US | LOW | HIGH | 10, 20 |
| 37 | Why are 8 images misclassified, and why count them? | D | LT | MEDIUM | LOW | 12 |
| 38 | Why the VIM3? Why not its NPU? | C | LT | MEDIUM | LOW | 11, 26 |
| 39 | What about energy or power? | C | LT | MEDIUM | LOW | 16 |
| 40 | Is the perturbation applied before or after resizing? | B | US | LOW | MODERATE | 7 |
| 41 | Do you prove that no saturation occurs? | A | US | LOW | MODERATE | 7, 19 |
| 42 | You have more validation results — why not pool them? | D | US | LOW | MODERATE | 22 |
| 43 | Why Z3 for the chains? Doesn't Z3 hide failures as timeouts? | A | US | LOW | MODERATE | 13 |
| 44 | What happens with ties between logits? | A | US | LOW | LOW | 7, 19 |
| 45 | How does this relate to QEBVerif's quantization-error bounds? | E | US | LOW | LOW | 4 |

## Why each question would be asked

1. **ESBMC on the whole network.**
   - The abstract and slides say "ESBMC certified"; RQ2 then shows that monolithic ESBMC stops at layer 0.
   - Any formal-methods listener will ask how both can be true.
   - The answer separates per-obligation proofs (ESBMC) from composition (Python).
2. **Counterexamples.**
   - Table III has a "Solver CEX = 0" column. Slide 12 says "none refuted"; slide 17 says "not by counterexamples".
   - The protocol has no REFUTED outcome, and CHECK_FAILED means "certificate wrong, not counterexample". The zero is structural.
   - A careful listener will notice that a certifier cannot refute.
3. **Trusted base.** Paper §V-B and §VI list a trust base, and slide 10 has a "trusted" column. SSV is a verification venue, so this will be probed.
4. **Low rate.** The headline number is 2/80. This is the most natural sceptical question.
5. **Rerun.**
   - Two rows in Table III, and the abstract says "after a disclosed rerun".
   - Reviewer 1 already asked about this. Statistically minded listeners worry about re-running until success.
6. **Slowdown.** Counter-intuitive: fixed-point is usually sold as faster. Reviewers 1 and 3 already asked.
7. **Novelty.** Table I positions against four tools, none of which was run. Reviewer 3 already asked.
8. **ε = 1.** One byte sounds tiny, and the venue is automotive, where physical attacks come to mind.
9. **Scale.** A 14k-neuron network at 12–20 h per image invites "what about ResNet / YOLO?".
10. **Checker at submission.**
    - The paper's soundness rests on the checker, and the post-submission P1 found real false-acceptance paths.
    - It is only likely to come up if the presenter mentions the re-audit (backup 21), or if someone asks how the checker was tested.
    - High stakes: a wrong answer damages credibility.
11. **54 finder failures.** The largest outcome block on slide 12.
12. **16 aborts.** Slide 12 says "memory guard", which invites "why not buy more RAM?".
13. **AAOS.** It is in the title, yet slide 6 and the paper say AAOS is not verified. Reviewer 3 already asked.
14. **Next steps.** A standard closing question; the answer reveals whether the authors understand the bottleneck.
15. **Monolithic baseline.**
    - The monolithic rows check an *interval* property on layer 0, with Bitwuzla; the decomposed rows check *robustness* with Z3.
    - An expert may call this apples to oranges.
16. **Composition.** Slide 9 shows equations (3)–(6), and the block split of hidden layers is stated briefly in §III-C.
17. **Binding.** The trust list includes "layer-to-C array binding". How do you know the proved coefficients are the deployed weights?
18. **Overflow, rounding, saturation.** These are the core finite-width concerns; §III-B states the semantics and the static bound.
19. **C vs binary.** Board results are shown next to formal results; the compiler sits in between.
20. **int16 build.** The memory win comes from an uncertified file; slide 14 shows both builds.
21. **Slide-3 example.** The 77/77 tie comes from weight quantization, which a model-level quantized verifier (e.g. MILP) would also capture. A precise listener may say it does not show a *C* gap.
22. **Float network.** The motivation compares the real-valued model with the C program, so people ask whether the float model is verified too.
23. **Integer CROWN.** Anyone who knows α/β-CROWN, auto_LiRPA or MILP verifiers will ask why a custom finder was used.
24. **Time units.** The submitted version said "CPU-hours"; Reviewer 1 and others may have read it.
25. **Memory units.** Table IV shows 8.4 GiB next to "4 GiB limit per call".
26. **Sample.** n = 80 is not justified in the paper. "Pre-registered" may be read as a public registry.
27. **Design choices.** `int64` storage and `__int128` look wasteful to embedded engineers.
28. **Latency statistics.** No confidence interval or test is reported for latency.
29. **Certified images.** Listeners want to know if certified pairs are "easy" ones.
30. **Integration.** An automotive engineer will ask about cameras, detection, ISO 26262 and so on.
31. **Decomposition.** Assume–guarantee reasoning dates back decades.
32. **8-bit.** The abstract mentions Q3.4 at 80.75%; embedded people expect int8.
33. **Reproducibility.** The private repository was raised by Reviewer 3.
34. **Quantization and robustness.** A natural research question the paper does not answer.
35. **Interval-analysis flags.** Only someone who knows ESBMC options would ask.
36. **Ground box harnesses.** Only someone who reads the harnesses would ask, but it touches soundness.
37. **Misclassified.** Reviewer 2 asked about the "Miscl." column.
38. **VIM3.** The board has an NPU; why not use it?
39. **Energy.** An embedded audience often asks; the template deck was about power.
40. **Resize.** Exact domain question.
41. **Saturation.** Finite-width semantics question.
42. **Validation results.** Only if the backup mentions the 5/20 validation result.
43. **Z3 vs Bitwuzla.** The monolithic baseline used Bitwuzla, the pipeline Z3.
44. **Ties.** Edge case of argmax semantics.
45. **QEBVerif.** It is cited; a specialist may ask about the relation.

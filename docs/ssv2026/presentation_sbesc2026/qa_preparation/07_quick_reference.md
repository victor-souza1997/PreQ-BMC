# 07 — Presenter quick reference (one page, v6)

Updated after the Codex review. Every number below was re-checked against the raw records on the external disk (`/mnt/aosp/preqbmc_ext/output/`). See `../CODEX_REVIEW_RESPONSES.md`.

## Scope of the guarantee (say it the same way every time)

> **PROVED (each obligation):** ESBMC proved every obligation the accepted certificate needs. That is ≈49k–51k chain harnesses per image, plus the box blocks, all on the integer arithmetic of the int64 reference C (`dd535f54…`).
>
> **CONDITIONAL (network claim):** the network claim follows by composition, a trusted Python step. It covers dependency closure, chain-step linkage, binding to the C arrays, the interval argument for box facts and the overflow envelope.
>
> **Not covered:** the compiler, the binary, AAOS, the hardware, inputs outside the ball, and the int16 build.

| Outcome | Meaning | Never say |
|---|---|---|
| VERIFIED (1 → 2) | Every **required** obligation VERIFIED and the closure complete: robust under the C semantics in that ball | "ESBMC verified the whole network"; "no obligation failed" |
| Box-stage margin checks | 84 FAILED per certified image (42 interval margins + 42 abstract witnesses). Not required; the chains closed all 42 margins | "every proof attempt passed" |
| FINDER_INCONCLUSIVE (54) | CROWN margin bound stayed below 1; ESBMC chain checks never ran | "likely non-robust" |
| CHECK_INCONCLUSIVE (17 → 16) | Host memory guard; in-flight chain obligations UNKNOWN or MEMOUT | "the solver couldn't prove it" |
| MISCLASSIFIED (8) | Wrong already at the centre; the only known violations | "counterexamples found by ESBMC" |
| Concrete counterexample (0) | None produced by a solver; **no falsification search was run** | "no counterexamples exist" |
| Board parity 100% | **MEASURED**: 7,830 images × 43 logits, both integer builds vs host | "binary verified" |

## Numbers

- **Certification.**
  - Primary: **1/80 = 1.25% [0.2, 6.7]**. After the rerun: **2/80 = 2.5% [0.7, 8.7]**. Both are 95% Wilson intervals.
  - Among the 72 correctly classified: 1/72 primary, 2/72 after the rerun.
  - Ceiling: 18/80 finder-positive = 22.5%. The median worst screen margin of the 54 is −6,038.5.
- **Cost (chain stage).**
  - 06267: 48,871 calls, 42,541 s summed (11.8 h), 4.1 GiB aggregate.
  - 04083: 50,851 calls, 73,714 s summed (20.5 h), 8.4 GiB aggregate; it ran partly at 12 jobs.
  - Limits per chain call: 60 s and 4 GiB. The box stage is a separate budget (120 s, 6 GiB): 689 calls and 2,002 s for 06267.
  - Cost per exported term: 177–188 µs above ≈4k terms. Layer 2 takes the largest share: 56% (06267) and 58% (04083). The paper says 57–69%.
- **Direct ESBMC** (compact **int16** C, **validation 3652**, interval property).
  - Whole network, concrete input: TIMEOUT at 600 s.
  - 24 layer-0 outputs with 12 free bytes: VERIFIED in 186 s (Bitwuzla).
  - 18 free bytes, or 48 outputs: out of memory at about 5 GB.
  - This is **not** a controlled comparison with the certificates.
- **Model.**
  - 14,123 neurons, 307,211 stored parameters, Q7.8.
  - Test accuracy: float32 91.32%, C 91.35%. Balanced accuracy 87.33%; the worst class (30) is 44.7%.
  - Q3.4 reached 80.75% on validation, below the 90% gate.
- **Board.** One thread with affinity to CPUs 2–5 (the A73 cluster). Build: AOSP Baklava, an Android 16 pre-release, userdebug.
  - Latency, single-pass median (encode + forward): float32 22.0 ms; int64 31.7 ms (**1.44×**); int16 27.9 ms (**1.27×**).
  - Three-pass medians give 1.44× and **1.26×**. p95 stays within 0.2 ms of the median. The three-pass maxima are 59.4 / 68.6 / 65.1 ms, with no known cause.
  - Peak RSS, one image × 1,000 passes: 1,856 / 3,132 / 1,260 KiB = 1.81 / 3.06 / 1.23 MiB. **Only int16 saves memory.**
  - Accuracy: 7,075 / 7,066 / 7,066 of 7,830 correct.
  - On the x86 host, int16 takes 1.99 ms against 2.38 ms for float32.
- **Disassembly.** The inspected MAC loops have no NEON. A float loop is 6 scalar instructions; an integer loop is 10 (`mul` + `smulh`, `adds` + `adc`). This is a plausible contributor to the slowdown, not a measured cause.
- **Overflow.** The largest static layer envelope is 33,948,696,576, which is below 2^35. It is a Python bound, so trusted.
- **Post-submission, supplementary.** 241 (06267) + 264 (04083) harnesses checked the omitted zero-product columns, all VERIFIED. Across 7 exports that makes 1,510 harnesses. Status: accepted with supplement.

## Strongest novelty statement

"None of the ingredients is new: CROWN, BMC and composition all exist. What's new is binding them to the deployed artifact. An untrusted exact-integer CROWN finder proposes bounds. ESBMC re-checks the step obligations, rounding residuals and clamps included, against the integer semantics of the C file. The steps compose into a complete-network certificate for a 14k-neuron CNN; our direct ESBMC runs verified at most 24 first-layer outputs. We also measure the cost, and we run the same C on an AAOS board with matching integer outputs."

## Slide map (v6)

- **Main:**
  - 2 introduction (image 06267)
  - 3 problem
  - 4 background: formal verification
  - 5 background: CROWN / BMC / SMT / ESBMC
  - 6 contributions
  - 7 workflow
  - 8 arithmetic
  - 9 boxes → chains (FAILED box margins)
  - 10 trust boundary
  - 11 setup
  - 12 RQ1
  - 13 RQ2
  - 14 board
  - 15 disassembly
  - 16 limitations
  - 17 conclusions
- **Backups:**
  - 19 how ESBMC checks a C property
  - 20 intervals vs. linear bounds
  - 21 related work
  - 22 composition
  - 23 arithmetic
  - 24 harnesses
  - 25 trust and re-audit
  - 26 inconclusive
  - 27 rerun
  - 28 scalability
  - 29 A73
  - 30 AAOS
  - 31 tool comparison
  - 32 flags and overflow

## The 12 questions to memorize (short answers in 03)

1. **Does ESBMC verify the whole network?** No. It proves local obligations, and a trusted step composes them.
2. **"Your log says VERIFICATION FAILED."** Yes, at the box stage: interval margins were too loose. The chains closed them. No concrete counterexample was produced, and no falsification search was run.
3. **What is trusted?** ESBMC + Z3 with the pinned flags; the Python closure, linkage and binding; the interval argument; the overflow envelope; everything below the C source.
4. **Isn't 2.5% low?** Yes. The finder removed 54 pairs, and memory stopped 16 of the remaining 18. The ceiling is 22.5%.
5. **Isn't the rerun a second chance?** The same obligations and per-call limits were used; only the number of jobs changed, which decides whether a check finishes before the memory guard aborts it. Both rows are reported.
6. **Why slower than float?** The integer loops are longer scalar sequences, 10 instructions against 6. No inspected loop uses NEON. The int16 build is faster on x86. This is a plausible contributor; we did not measure cycles.
7. **What's novel vs QNNVerifier, CEG4N, Quadapter?** Those do synthesis or one monolithic query. We did not run them.
8. **Why ε = 1? What about physical attacks?** Every channel of the resized crop changes by one level. It does not cover physical perturbations.
9. **Does it scale?** No claim. The observed cost is linear in certificate terms; depth breaks precision first.
10. **Was the checker sound at submission?** Gaps were found after submission. The structural checks pass, the supplement passed, and it is reported as later evidence.
11. **What does AAOS contribute?** It is the deployment target. Nothing in AAOS is verified, and no API or HAL is used.
12. **Is the int16 build certified?** No. The certificate-linked int64 build uses the most memory.

## Difficult moments: what to do

| Moment | What to do |
|---|---|
| Pressed on soundness | Name the trusted step rather than defend it: "that's a trusted Python step; here's what it checks." |
| Shown a FAILED in a log | Say which stage it came from: box-stage margin checks, an abstraction. Then show slide 9 (box stage vs. chain stage) and backup 20 for why boxes lose correlations. |
| Pressed on the low rate | Agree, then give 54 / 16 and the 22.5% ceiling. |
| A number you don't remember | "I'd rather not guess. It's in Table IV or on the backup slide." |
| A claim beyond the paper (ISO 26262, physical attacks, other networks) | "We don't claim that," plus one sentence on what would be needed. |
| Paper vs record discrepancy | State it plainly. Examples: the paper says "no ESBMC obligation returned FAILED" and that the board has "2 GB" (`free` shows 3,744 MiB), and one §V-C sentence calls the int16 file "certificate-linked". In each case the records decide. |

## Source map

| Topic | Where |
|---|---|
| Claims and numbers | Camera-ready (10), Tables III–IV and Fig. 2 |
| Box-stage FAILED checks | `output/crown_chain_v2_test_20260925/{005,015}/box/proof/proof_summary.json` |
| Direct ESBMC baseline | `output/ssv_scalability_20260928/TABLES.md`; `docs/ssv2026/paper_text/table_verification_cost.tex` |
| Board runs, affinity, build | `output/vim3_runs_20260928/{results_vim3.jsonl, run_ordered.sh, board_props_20260929.txt}` |
| Outcome classes, sampling, amendments | `experiments/ssv2026_test_protocol.json`; git log; `072/outcome.resource_abort.*.json` |
| Trust base, checker gaps, supplement | `preqbmc-qformat/docs/ssv2026/P1_checker_closure.md`, `P2_reaudit.md` |
| Arithmetic, overflow envelope | `src/backends/c_qnn_generator.py` L60–83; `proof_summary.json` → `accumulator_safety` |
| Disassembly | `output/ssv_camera_ready_20261104/loops.txt` |
| Slide-by-slide evidence | `../slide_evidence.md` |

# Slide evidence ledger

Source of every number on the slides. Canonical source: the final camera-ready PDF, `SBESC___SSV_2026___AAOS_with_PreQ_BMC (10).pdf` (Downloads, 2026-11-14). It supersedes the submitted version `docs/papersANDdissertation/SBESC___SSV_2026___AAOS_with_PreQ_BMC (2).pdf`, which says "CPU-hours" and "1.26 MB". The deck follows the final wording: "summed ESBMC time" and KiB/MiB.

Tags: **PROVED**, all ESBMC obligations VERIFIED. **MEASURED**, run on data. **CONDITIONAL**, depends on trusted components. **INCONCLUSIVE**. **ASSUMED**. **ILLUSTRATIVE**, worked arithmetic that is not data.

| Slide | Claim | Tag | Source |
|---|---|---|---|
| 3 | 0.3010·256 = 77.056 → 77 and 0.2995·256 = 76.672 → 77, so the margin goes from +0.0015 to 0 | ILLUSTRATIVE | Arithmetic; Q7.8 with round-half-away, as in paper §III-B |
| 4 | What each method verifies; QNNVerifier, CEG4N and Quadapter were not run | ASSUMED (positioning) | Paper §II, Table I, §VI; `camera_ready_review_evidence.md` §6 |
| 5 | Three contributions | — | Paper §I (contributions list) |
| 5 | Earlier per-layer synthesis on small dense networks | — | LADC 2026 PreQ-BMC manuscript (`docs/papersANDdissertation/LADC_2026_…pdf`). The SBESC paper does not cite it, so the slide does not name it |
| 6 | Pipeline figure (the paper's Fig. 1, unchanged); ≈49k–51k harnesses per image | MEASURED | Paper Fig. 1 (`figures/paper_fig1_pipeline.pdf`), Table IV |
| 7 | Neuron order: Σ in `__int128`, ÷256 round-half-away, +b, clamp to 16 bits, ReLU on hidden layers | — | Paper §III-B; `src/backends/c_qnn_generator.py` (worktree) |
| 7 | ε = 1 byte over 3,072 bytes; at most 3^3072 images | ILLUSTRATIVE count | Paper §IV-B. Each byte has ≤ 3 values; fewer at 0 and 255 |
| 8 | ReLU lemma harness | — | Simplified from `render_relu_class_lemmas` ("upper" class) in `src/verification/crown_chain_v2.py`. Variable `ceiling` is shortened to `ceil`, `nondet_long_long` to `nondet`, and the literal bound to `R` |
| 8 | Box blocks of 24 neurons, 120 s | — | Paper Table II |
| 9 | Layer sizes 6,144 / 4,096 / 3,072 / 768 / 43; contracts (3)–(6) | — | Paper §III-C, §IV-B |
| 10 | Proved, trusted and outside lists | CONDITIONAL | Paper §V-B, §VI ("Formal verification"); worktree `docs/ssv2026/P1_checker_closure.md` ("What remains trusted") |
| 11 | Splits 31,379 / 7,830 / 12,630; 14,123 neurons; 307,211 parameters; 91.32% / 91.35%; seed 20260925; tools and limits | MEASURED | Paper §IV-B, Table II |
| 12 | Primary: 8 / 1 / 0 / 54 / 17, 1.25% [0.2, 6.7]. Rerun: 8 / 2 / 0 / 54 / 16, 2.50% [0.7, 8.7] | PROVED (certified pairs) and MEASURED (counts) | Paper Table III; `data/rq1_outcomes.csv` |
| 12 | 0 FAILED obligations; the rerun changed only the job count | MEASURED | Paper §V-A |
| 13 | Monolithic rows and decomposed rows (42,541 s / 48,871; 73,714 s / 50,851; 4.1 / 8.4 GiB) | MEASURED | Paper Table IV; `data/rq2_cost.csv`. Hours are computed: 42,541/3600 = 11.8; 73,714/3600 = 20.5 |
| 13 | 24–48 of 14,123 neurons (0.2–0.3%); 177–188 µs per term | MEASURED | Paper §V-B |
| 14 | Medians 22.0 / 31.7 / 27.9 ms; p95 22.1 / 31.9 / 28.1 ms; RSS 1,856 / 3,132 / 1,260 KiB; accuracy 90.36 / 90.24 / 90.24%; 100% parity | MEASURED | Paper Fig. 2 (data in `docs/ssv2026/plot_images.py`), §V-C, §V-D; `data/rq3_board.csv` |
| 14 | 1.44× and 1.27× slower | MEASURED | Paper §V-C. The ratios use the single-pass medians in Fig. 2. Three-pass medians (31.67 / 27.75 / 21.99) give 1.44× and 1.26× |
| 15 | No NEON; 6 vs 10 scalar instructions; host 1.99 vs 2.38 ms | MEASURED | Paper §V-C; `camera_ready_review_evidence.md` §3; listings in `output/ssv_camera_ready_20261104/` |
| 16–17 | Limitations and findings | — | Paper §V–VII |
| B "Trust base" | 1,510 supplementary harnesses all VERIFIED; 35 shards | PROVED (post-submission, supplementary) | Worktree `docs/ssv2026/P2_reaudit.md` |
| B "Inconclusive" | Finder ceiling 18/80 = 22.5% [14.7, 32.8]; median −6,038.5; near-miss losses 184–333 vs 2,600–4,500; −876 → −647 | MEASURED (validation, post-submission) | Paper §V-A; `camera_ready_review_evidence.md` §0, §4 |
| B "Rerun" | Amendments 4→12→6→4; L4 2,720 VERIFIED; 50,851 hashes re-checked | MEASURED | `camera_ready_review_evidence.md` §2; `experiments/ssv2026_test_protocol.json` |
| B "Scalability" | Per-layer pilot table (58,690 harnesses, 13.92 h); depth wall | MEASURED (validation and model selection) | `RESULTS_SO_FAR.md` §4; `camera_ready_review_evidence.md` §5; `data/validation_pilot_layers.csv` |
| B "A73" | Host medians 2.38 / 2.55 / 1.99 ms; static sizes 1.79 / 3.01 / 1.17 MB | MEASURED | `camera_ready_review_evidence.md` §3 |
| B "AAOS" | adb shell, taskset, aosp_yukawa_car | MEASURED | Paper §IV-C, Table II; `camera_ready_review_evidence.md` §7 |

## Deliberate choices

- **Test campaign and rerun.** The original campaign and the disclosed rerun are always shown side by side. Validation results are kept out of the main slides.
- **Exploratory refinements.** P3, I-P and I-R appear only in a backup slide, in one line, as "certified no extra image".
- **Time units.** "Summed ESBMC time" is never called CPU time or wall-clock time.
- **Memory units.** The decomposed peak RSS is labelled as an aggregate over parallel jobs.
- **Reluplex and Marabou.** Slide 4 adds them, as the task asked, even though the paper does not cite them. They are references [5] and [6] in the deck.

## v4 additions (checked against `/mnt/aosp/preqbmc_ext/output/`)

| Slide | Claim | Tag | Source |
|---|---|---|---|
| 8, 12, 13, 17 | Box stage per certified image: 689 calls, 605 VERIFIED, **84 FAILED** (42 `final_margin` + 42 `abstract_margin_witness`, `required_for_certificate: false`); the chain stage proved all 42 margins | MEASURED | `crown_chain_v2_test_20260925/{005,015}/box/proof/proof_summary.json` |
| 13, 24, 27 | Direct ESBMC rows: compact int16 C, validation image 3652, interval property; Bitwuzla = `paper-fast` | MEASURED | `ssv_scalability_20260928/TABLES.md`; `paper_text/table_verification_cost.tex` |
| 14 | Single-pass median and p95 (two decimals); 7,075 / 7,066 / 7,066 correct; encode + forward; `taskset -c 2-5` | MEASURED | `vim3_runs_20260928/results_vim3.jsonl`, `run_ordered.sh`; bundle `vim3_bench.c` |
| 15 | Instruction order of the int16 loop; int64 uses `ldr` | MEASURED | `ssv_camera_ready_20261104/loops.txt` |
| 20 | Hardened pilot run: 58,695 harnesses, 50,123 s (13.92 h) | MEASURED | `crown_chain_v2_20260924/image3652/claude_hardened_complete/complete_check_summary.json` |
| 23 | 072 aborted at 13:19:45 and 16:18:09 on 2026-09-27 | MEASURED | `crown_chain_v2_test_20260925/072/outcome.resource_abort.*.json` |
| 24 | Layer 2 share: 6.66 of 11.82 h and 11.97 of 20.48 h | MEASURED | `TABLES.md` (decomposed section) |
| 25 | Three-pass maxima 59.41 / 68.57 / 65.05 ms | MEASURED | `results_vim3.jsonl` |
| 26 | Baklava, release 15, SDK 35, preview SDK 1, userdebug | MEASURED | `vim3_runs_20260928/board_props_20260929.txt` |
| 28 | Largest layer envelope 33,948,696,576 (static Python bound) | CONDITIONAL (trusted Python) | `proof_summary.json` → `accumulator_safety` |

## v5 additions (slide numbers shift by +2 from slide 4 on)

| Slide | Claim | Tag | Source |
|---|---|---|---|
| 4 | `y = (77·x + 128)/256` for x ∈ 0..255: `assert y ≤ 77` VERIFIED; `assert y ≤ 76` FAILED, counterexample x = 255 | PROVED / MEASURED (ESBMC 7.11 run, 2026-11-22) | `data/esbmc_demo/demo_77.c`, `demo_76.c`; brute-force check: max y = 77 at x = 255 only |
| 5 | x₁ ∈ [−1, 2], x₂ ∈ [−2, 1]; z₁ = x₁ − x₂ ∈ [−2, 4]; z₂ = 2x₁ − x₂ ∈ [−3, 6]; interval y ∈ [−8, 7]; true y = −x₁ ∈ [−2, 1] | ILLUSTRATIVE (exact arithmetic) | Adapted from H. Zhang, ECE598HZ Lecture 7 |

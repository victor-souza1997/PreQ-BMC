# SSV v9 — scientific traceability

## How to read this table

**Authority**
- **"Paper"** means the camera-ready (10). The PDF named in the request, (2), is the submitted version. Its numbers are the same, except for the wording differences recorded in v6/v8 ("CPU-hours", "per-layer", the MB/MiB values).

**Evidence classes**

| Class | Meaning |
|---|---|
| **D** | Directly supported by the paper |
| **I** | Illustrative background (not experimental) |
| **S** | Supplementary evidence beyond the paper |
| **C** | Claim needing clarification |

## Claims, main slides 1–24

| Slide | Claim | Class | Source |
|---|---|---|---|
| 1 | Title, five authors, Sidia | D | Paper header |
| 3 | Image 06267 is one of the two certified regions | D | Table III; protocol image list |
| 4 | Stickers made LISA-CNN read Stop as Speed Limit 45; 100% of lab images | I (literature) | Eykholt et al. CVPR 2018, Fig. 1, Table 1 / Table 2 |
| 5 | 0.3010 and 0.2995 both round to 77 in Q7.8; tie | I | Arithmetic; Q7.8 rule from §III-B |
| 6 | Objective and three contributions | D | §I contribution list, rephrased; no stronger claim |
| 7 | B_ε(x), strict margin over 42 competitors, ε = 1 byte, ≤ 3^3072 images | D, I | Eq. (1)–(2), §III-A, §IV-B; 3^3072 is an upper-bound count |
| 7 | m_k(x′) notation | I | Notation introduced for the talk; equivalent to Eq. (2) |
| 8 | Neuron arithmetic: Q7.8, `__int128`, ÷256 round-half-away, bias, clamp, ReLU (hidden only) | D, S | §III-B; `src/backends/c_qnn_generator.py` L60–83 |
| 8 | Range [−128, 128 − 2⁻⁸]; int64 reference, int16 compact | D | §III-B, Table II |
| 8 | Overflow excluded by a static bound (33,948,696,576 < 2^35) | D (bound), S (value) | §III-B ("Python-computed static bound"); the value is from `proof_summary.json` → `accumulator_safety` |
| 9 | Interval example: [−8, 7] vs [−2, 1] | I | Adapted from Zhang, ECE598HZ lecture [16]; arithmetic re-checked |
| 10 | ReLU chord u/(u−l)(z−l); (2/3)(z+1) through (−1, 0) and (2, 2); lower bound 0 among αz | I | Zhang et al. NeurIPS 2018 [8]; plotted from exact values |
| 10 | "PreQ-BMC uses an exact-integer, clamp-aware variant" | S | `crown_chain_v2.py` (five ReLU classes, clamp lemmas); no α/β-CROWN code in the repository |
| 11 | m_k ≥ a_kᵀx′ + b_k; L_k > 0 establishes, L_k ≤ 0 is inconclusive; worked example 3 − ReLU(z) ≥ 1 | I | CROWN [8]; arithmetic re-checked |
| 11 | 54 regions stopped at the finder | D | Table III |
| 12 | A ∧ C_k ∧ ¬G; UNSAT, SAT, UNKNOWN; ESBMC 7.11 demo (x = 255) | I, S | ESBMC BMC/SMT workflow; demo re-run on 2026-11-23 (`data/esbmc_demo/`) |
| 12 | Z3 in the reported runs; harnesses fully unwound | D, S | Table II ("Z3 paper-z3"); `esbmc.py` profile; §III-C |
| 13 | Finder proposes, ESBMC checks generated C, Python composes and binds (trusted) | D | §III-C, §V-B, §VI ("trusted Python binding", "dependency closure") |
| 14 | Shared ReLU lemma (upper class) and affine-step template | S | Code from `render_relu_class_lemmas`, `_render_affine`; the right panel is a **template** with symbols |
| 14 | Rounding bound \|256·round(acc/256) − acc\| ≤ 128 | S | `render_rounding_lemma` docstring; test `test_rounding_lemma_is_tight` |
| 15 | Workflow; proof ends at the C source | D | Fig. 1, §III-B |
| 16 | 589/589 box blocks; boxes could not establish the 42 margins; the chains did; ≈49k–51k harnesses | D, **C** | Table IV and note 4. **Clarification:** §V-A says "no ESBMC obligation returned FAILED", while the box-stage records show 84 FAILED preliminary obligations per certified image (`required_for_certificate: false`). The slide says "could not establish"; the backup cost table keeps "margins FAILED¹" |
| 16 | Composition rules (3)–(6) | D | §III-C, Eqs. (3)–(6) |
| 17 | Proved / trusted / outside lists; zero-product supplement | D, S | §V-B, §VI; P1/P2 documents (`preqbmc-qformat/docs/ssv2026/P1_checker_closure.md`, `P2_reaudit.md`) |
| 18 | 31,379 / 7,830 / 12,630; 14,123 neurons; 307,211 parameters; 91.32% / 91.35%; Q3.4 80.75% on validation | D | §IV-B, abstract |
| 18 | Host "20 GiB RAM" | **C** | Paper Table II says "20 GB RAM". The WSL configuration is `memory=20GB`, which WSL treats as 20 GiB; `MemTotal` shows 19.5 GiB. "20 GiB" was used, as the request specifies |
| 18 | 80 pairs, seed 20260925, ESBMC 7.11.0 + Z3, 60 s and 4 GiB per chain call | D | §IV-B, Table II |
| 18 | VIM3 / A311D / A73, AAOS, GCC 13.3, one thread | D | Table II, §IV-C |
| 19 | Primary 8/1/0/54/17; rerun 8/2/0/54/16; 1.25% [0.2, 6.7]; 2.5% [0.7, 8.7] | D | Table III |
| 19 | Meaning of finder- vs checker-inconclusive | D | §V-A bullets |
| 20 | Direct ESBMC: 24 outputs with 12 free bytes; 48 out of memory; whole network timeout | D | Table IV, §V-B |
| 20 | 48,871 / 42,541 s / 4.1 GiB; 50,851 / 73,714 s / 8.4 GiB; 4 GiB per call; box stage 689 calls, 2,002 s | D | Table IV and notes |
| 20 | "not a controlled comparison" | D, S | Table IV notes; `paper_text/table_verification_cost.tex` (compact int16 vs int64 reference) |
| 21 | Accuracy 90.36 / 90.24 / 90.24; single-pass medians 21.99 / 31.68 / 27.94; p95 22.13 / 31.85 / 28.08; RSS 1,856 / 3,132 / 1,260 KiB | D | Fig. 2 (camera-ready); board JSONL |
| 21 | Three-pass medians 21.99 / 31.67 / 27.75 ms | D | §V-C |
| 21 | 43 logits × 7,830 images, max error 0 | D | §V-D |
| 22 | 6 vs 10 scalar instructions; no NEON in the inspected loops; x86 1.99 vs 2.38 ms | D (camera-ready §V-C), S (listings) | `output/ssv_camera_ready_20261104/loops.txt` (disk currently unreadable; listings preserved in v8 backup) |
| 23–24 | Limitations and conclusions | D | §V–VII |

## Claims, backup slides

| Backup | Claim | Class | Source |
|---|---|---|---|
| From an integer CROWN certificate to an ESBMC obligation | Real chain `chain/L2/n3052/upper`; 251 columns; −26·−65536 = 1,703,936 → 6656; constant −12,812,288; bound 18; 4 harnesses VERIFIED | S (**validation pilot, not test**) | `data/real_chain_3652_L2_n3052_upper/` (copies, manifest hashes, re-check 2026-11-24) |
| Verification cost in detail | Table IV, including the box-stage row | D, S | Table IV; `proof_summary.json` |
| Trust base and re-audit | 241 + 264 supplementary harnesses, all VERIFIED | S | P2 report |
| Inconclusive outcomes | Finder ceiling 18/80; validation diagnostics | D (ceiling), S (diagnostics) | §V-A; worktree diagnostics documents |
| Rerun | Amendments 4→12→6→4; 072 abort times | S | Protocol JSON and git; 072 outcome files |
| Interval flags and overflow | 66 sampled obligations without flags; sampled `--overflow-check` | S (sampled, post-hoc) | Ablation on validation image 3652 |
| Tool comparison | Qualitative only; QNNVerifier, CEG4N and Quadapter not run | D | §II, §VI |

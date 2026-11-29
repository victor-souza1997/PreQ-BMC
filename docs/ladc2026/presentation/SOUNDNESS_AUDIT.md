# PreQ-BMC (LADC 2026): soundness audit of composition, input coverage and fixed-point semantics

**Scope.** This is the configuration of the paper's main cohort: derived error budgets, enforced chaining, verified bound tightening and β = 2. Evidence is the source code in `src/` of the main checkout (read only, 2026-11-22/23):
- `src/synthesis/preqbmc.py`
- `src/verification/c_templates.py`
- `src/utils/fixed_point.py`
- `src/synthesis/pipeline.py`
- `src/backends/fixed_point.py`

Also used: one generated harness read earlier in this session (`…/ladc_a_mnist_1blk10_beta_sweep_eps0p25_block2/layers/blocks/layer_0_block_0_n0_2_Q13_F8.c`), and the run table `all_experiments.csv` (Iris β = 1 row).

**Not available.** The external disk with the run outputs gave I/O errors during this audit. I could not re-open logs to confirm, file by file, that every accepted hidden harness contains the reachable-bound assertion.

Nothing in the paper, the code or the records was modified.

## 1. Composition with verified bound tightening

### What the code does

1. **Contract target.** For a hidden layer l and a candidate format, Python builds:
   - the integer contract box G_pre^[l] = [T⁻ − δ, T⁺ + δ], where T is the δ-deflated, outward-rounded integer preimage (`_candidate_contract_target_bounds_int`, `_layer_preimage_bounds_int`);
   - a reachable box E^[l] = `exact_layer_interval(...)`, computed with `apply_relu=False` over the same assumption box `_assumption_box_int` (`_candidate_reachable_interval`). This box is the exact per-neuron range of the clamped pre-activation, computed with the deployed integer arithmetic.
2. **Harness.** For every block, the harness (`render_hidden_affine_bounds_program`) receives:
   - `input_bounds_low/high`: the same assumption box;
   - `preimage_low/high`, `contract_tolerance`: T and δ;
   - `reachable_low/high`: E^[l] restricted to the block's neurons (`_reachable_harness_arguments(start, end)`).
3. **Assertions.** For each neuron of the block, the harness computes the sign-aware endpoints `out_lb`, `out_ub` of the clamped pre-activation with the deployed helpers (`mac_i128`, `div_round_half_away_from_zero_i128`, `clamp_to_signed_range_i128`), then asserts:
   - `out_lb >= accepted_low && out_ub <= accepted_high`, i.e. ẑ_i ∈ G_pre,i;
   - `_reachable_bound_assertion`: `out_lb >= reachable_low[i] && out_ub <= reachable_high[i]`, i.e. ẑ_i ∈ E_i.
4. **Next assumption.** After ESBMC returns VERIFIED, `_record_hidden_chaining_check` sets:
   - `guaranteed_low = max(max(clip(G_pre⁻), 0), max(E⁻, 0))`
   - `guaranteed_high = min(max(clip(G_pre⁺), 0), max(E⁺, 0))`

   That is, the post-activation box ρ(G_pre) ∩ ρ(E) = ρ(G_pre ∩ E) (ReLU is monotone on intervals). An empty intersection aborts. The box is stored by `_store_verified_activation_bounds`.
5. **Use by the next layer.** `_layer_input_bounds_int` returns exactly this stored box when `tighten_verified_bounds` is set and l > 1. It raises an error if it is missing or if its scale differs (`scale != 1 << frac`). The error budget, the reachable proposal and the next harness's `input_bounds` therefore all use this box.

### Argument

Let R^[l] be the set of clamped pre-activation vectors that layer l produces for inputs in A_in^[l] (its image).
- **Exact endpoints.** For each neuron, the harness endpoints are the exact minimum and maximum of ẑ_i over the box:
  - the affine sum's sign-aware endpoints are attained at box corners;
  - RHAZ division by a positive power of two, adding the bias, and clamping are monotone non-decreasing.
- **One harness checks both boxes.** ESBMC VERIFIED gives R_i^[l] ⊆ G_pre,i^[l] ∩ E_i^[l] for every neuron i, hence R^[l] ⊆ G_pre^[l] ∩ E^[l] as boxes.
- **Next layer.** The reachable post-activations are ρ(R^[l]) ⊆ ρ(G_pre^[l] ∩ E^[l]) = A_in^[l+1].
- **Induction.** Starting from the inputs in A_in^[1], the reachable activations of each hidden layer lie in the next assumed box.
- **Output.** The output obligations Ψ_j quantify over A_in^[L] (∩ validated cuts). Under tightening, the analytic Eq. 16 shortcut is disabled (`analytic_margin_ok and not self.tighten_verified_bounds`), so every competitor goes through an ESBMC query; the query ledger shows 767 output-competitor queries, all VERIFIED. Hence:

**∀ â ∈ A_in^[1]: N̂(â)_t > N̂(â)_j for all j ≠ t** (the encoded-domain result).

### Answers to the required questions

| Question | Finding |
|---|---|
| Is E^[l] pre- or post-activation? | Pre-activation, clamped (`apply_relu=False`). ReLU is applied when the next assumption is built. |
| Compatible scales? | Yes: both are integers at scale 2^F[l] for total width Q[l]; the next layer checks `scale == 1 << frac`. |
| Independent or circular? | Not circular. Python proposes E; ESBMC checks it on the C semantics. A wrong E makes the query fail; it cannot produce a false VERIFIED. |
| Is the chaining record an independent check? | **No.** With tightening, `_record_hidden_chaining_check` compares the stored box with itself (`assumed = guaranteed`), so `chaining_ok` is always true. Soundness rests on the harness assertions plus the code path in step 5. **Do not cite `chaining_ok` as evidence.** |
| Is paper Eq. 8 the rule used? | **No.** Eq. 8 states G_act ⊆ A_in^[l+1]. Under tightening A_in^[l+1] = ρ(G_pre ∩ E) ⊆ G_act; in the Iris β = 1 run, neuron 0 of layer 0 had contract [38, 57] and propagated box [44, 51]. The rule actually used and justified is **R^[l] ⊆ G_pre^[l] ∩ E^[l]** (checked) with **A_in^[l+1] = ρ(G_pre^[l] ∩ E^[l])** (constructed). The candidate formulation in the request is therefore supported, in this form. |
| Every reachable activation inside the next assumption? | Yes, by the argument above, provided every accepted block harness contained the reachable assertion. That holds by construction in the template whenever tightening is on. Confirmed for one harness (it declares `reachable_low/high`). Not re-checked across all logs (disk unavailable). |

**Verdict.** The composition argument is **sound by construction**, conditional on:
1. the harness generator emitting both assertions (template-level; one file confirmed);
2. ESBMC and Z3 being correct;
3. every `__int128` intermediate being representable. This is checked by a static Python bound (`arithmetic_safety`), not by ESBMC, because `--overflow-check` is not used.

**Open item.** Re-run a grep over the accepted harnesses for `affine output outside proposed reachable bounds` once the disk is readable.

## 2. Input-domain coverage

**What the code does.**
- `pipeline.py` builds the real box `x_low = clip(sample − ε)` and `x_high = clip(sample + ε)` in raw units. It then passes **`np.float32(x_low / input_scale)`** and `np.float32(x_high / input_scale)` as `x_low_real` / `x_high_real`.
- For layer 1, `_layer_input_bounds_int` calls `quantize_interval_int_bounds(x_lo, x_hi, F + int_bit, F)`. `int_bit` is sign-inclusive (Quadapter convention, `_export_integer_bits`), so `F + int_bit = Q[1]`. That is the same saturation width as the deployed encoder, which calls `quantize_int(sample, input_total_bits = Q[1], input_fractional_bits = F[1])` on float64 values. **Checked: no width mismatch.**
- `quantize_int` clamps, scales by 2^F and rounds half away from zero. It is monotone and coordinate-wise, so the integer box of the quantized endpoints equals the exact image q(B) **when the endpoints are exact**. In that case each coordinate's image is every integer between q(lo) and q(hi).

**Finding.** The endpoints are the float32-rounded normalized values, while the deployed encoder normalizes in float64.
- If fl32(lo/s) is above the true lo/s and a rounding threshold of the encoder falls between them, then q_deployed(x) for real inputs near the lower endpoint can be one integer below A_in^[1]. The same holds symmetrically at the upper endpoint.
- The 2026-09-10 methodology audit reproduced such a half-ULP boundary case.

| Statement | Status |
|---|---|
| A_in^[1] = integer box of quantized (float32) endpoints | **Constructed** (code) |
| q_exact(B_ε(x₀)) = box of q(exact endpoints) | **True** by monotonicity (mathematical) |
| q_deployed(B_ε(x₀)) ⊆ A_in^[1] | **Not established.** Possible boundary failures; no validation exists. |
| ∀ â ∈ A_in^[1]: N̂(â)_t > N̂(â)_j | **Established** for the 26 regions (ESBMC chain, §1) |
| ∀ x ∈ B_ε(x₀): N̂(q(x))_t > N̂(q(x))_j (real-input robustness) | **Not established.** It needs the row above it. |

**Slide wording.**
- Slides 16 and 20 state the established row and the open inclusion.
- The detailed workflow backup writes A_in^[1] ← q(B_ε(x₀)) (construction, Alg. 1); no slide writes an equality.

**Fix options for the authors.**
- (a) Compute the endpoints in exact or float64 arithmetic with the deployed normalization.
- (b) Widen each coordinate by one integer and keep the proof obligation.
- (c) Validate q(lo), q(hi) against the deployed encoder for each region.

## 3. Fixed-point semantics

| Item | Code | Paper | Status |
|---|---|---|---|
| Format | Q = 1 + I + F, I excluding the sign (`_export_integer_bits`) | Sec. 2.2 | Consistent |
| Integer range | `clamp_to_signed_range_i128`: [−2^(Q−1), 2^(Q−1)−1] | not stated | Real range [−2^I, 2^I − 2^−F] |
| Saturation | clamp | Eq. 3 writes it with RHAZ | **Paper error**; slides use clamp |
| Rescaling | `div_round_half_away_from_zero_i128(acc, 2^F[l−1])`, then `+ bias`, clamp, ReLU | Eq. 5 | Consistent; F^[0] = input fractional bits, not defined in the paper |
| Accumulator | `__int128` multiply-accumulate | Sec. 4.4 | Representability from the static bound, not from ESBMC |
| Contract target | ẑ ∈ T ⊕ [−δ, δ] = integer P (outward rounded) | "verifies T" (Sec. 4.3) | The checked box is P; δ filters candidates |
| Output | exact ESBMC check per competitor under tightening | Eqs. 16–17 | Consistent; Eq. 16 not used in this configuration |
| Blocks | partition of the outputs, shared box and format | Eq. 13, Sec. 4.5 | Sound; paper's β/k notation inconsistent |

## 4. Roles of the analyses

In this configuration:
- **DeepPoly** decides eligibility, i.e. whether the source property holds on the float network.
- **MILP** preimages determine the contract targets.

Neither result is an assumption of the ESBMC proof of the encoded-domain statement:
- the first box comes from the input encoder;
- later boxes come from ESBMC-checked contracts;
- every output competitor is checked exactly.

A wrong DeepPoly or MILP result can only make regions ineligible or candidates fail. It cannot make the encoded-domain claim false.

**What the claim does trust:** ESBMC and Z3, the harness generator, the Python input-box construction, the static int128 bound, and the deployed C being the exported file.

## 5. Final assessment
- **Encoded-domain claim (26/26):** supported by a sound chain. Residual trust: the tool chain, the generator and int128 representability. Confirming the reachable assertion in all harnesses is still open.
- **Real-input robustness:** not established (§2).
- **Compiled binary / hardware:** out of scope.

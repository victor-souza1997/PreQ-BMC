# Real chain harnesses: validation pilot 3652, chain `chain/L2/n3052/upper`

**Provenance**
- **Source:** `scratchpad/arch/v2_hardened_l2/chain_02084/`. These are the hardened v2 harnesses of the **validation pilot image 3652**, written 2026-09-25. All harness files are copied here unmodified.
- **Hashes:** each harness matches its sha256 in `scratchpad/arch/v2_hardened_l2/manifest.json`.
- **Scope:** this is development data, **not** a test-campaign result. It is used in the presentation only to show what one ESBMC obligation looks like.

**Re-check on 2026-11-24 for the presentation**
- **Tool:** ESBMC 7.11.0 with the `paper-z3` flags: `--z3 --bv --timeout 60 --memlimit 4g --interval-analysis --interval-analysis-simplify`.
- **Results:**

| Harness | sha256 (prefix) | Result |
|---|---|---|
| `chain_L2_n3052_upper_s0_affine_0.c` (251 columns) | 0853584cefa9330f | VERIFICATION SUCCESSFUL |
| `chain_L2_n3052_upper_s0_affine_close.c` | ba52cf501e8421f5 | VERIFICATION SUCCESSFUL |
| `chain_L2_n3052_upper_s5_concretize.c` | 09b812fc4c8cdc01 | VERIFICATION SUCCESSFUL |
| `chain_L2_n3052_upper_chain_close.c` | 57756b9ea2493c84 | VERIFICATION SUCCESSFUL |

**What the chain establishes:** the upper bound of L2 neuron 3052 is at most the Q7.8 code 18. The final check asserts `18 == floor(1180899 / 65536)`.

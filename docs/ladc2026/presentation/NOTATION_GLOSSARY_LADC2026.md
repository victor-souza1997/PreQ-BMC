# LADC 2026: notation glossary (math_review_v3)

Slide numbers refer to `LADC2026_PreQ-BMC_UFAM_math_review_v3.pptx`; "B" marks a backup slide. Paper references are to the camera-ready LADC paper.

## Index convention

| Slides | Meaning | Paper |
|---|---|---|
| i | output neuron of layer l | i |
| k | input neuron of layer l | j (Eqs. 5, 9, 10) |
| j | competitor class, j ≠ t | j (Eqs. 4, 16, 17); k in Sec. 2.3 |
| t | target class | t (Sec. 4.1); c in Sec. 2.3 |
| l, L | layer index; number of affine layers | same |
| m | output neurons of a layer | m^[l] |
| r, K | block index; number of blocks | r; k (Eq. 13) |
| h | relational-cut index | k (Eqs. 14–15) |

## Networks and inputs

| Symbol | Meaning | Slides | Paper |
|---|---|---|---|
| N | original floating-point network (L affine layers) | 8, 11, B25 | Sec. 4, 4.1 |
| N̂ | quantized network as computed by the generated C (integer semantics) | 5, 6, 8, 16 | Eq. 4 |
| x₀ | reference input, the centre of the region | 5, 6, 8, 11, 13, 16, 20 | Sec. 4.1 (x in Alg. 1, Fig. 1) |
| x | any input in the region | 5, 6, 8 | Eq. 4 |
| ε | L∞ radius (MNIST: raw pixel units, 0–255) | 5, 11, 15, 17, 19, B | Secs. 2.3, 5.1 |
| B_ε(x₀) | clipped L∞ box around x₀ | 5, 6, 8, 11, 13, 16, 20 | Sec. 2.3, Eq. 4 |
| t, j | target class; competitor class | 5, 6, 8, 11, 16, B30 | Eqs. 4, 16, 17 |
| q | input encoder: clip, scale by 2^F, round half away from zero, saturate (runs before the C) | 5, 6, 8, 11, 16, 20 | Eq. 4 text |
| O | safe output region (target wins) | 13, B25 | Sec. 4 |

## Quantization

| Symbol | Meaning | Slides | Paper |
|---|---|---|---|
| ζ^[l] = (I^[l], F^[l]) | format of layer l (paper ⟨I, F⟩) | 6, 11, 12, 14, 19 | Sec. 2.2 |
| I^[l] | integer bits, sign not counted | 3, 6, 12 | Sec. 2.2 |
| F^[l] | fractional bits; F^[0] = input fractional bits (not defined in the paper) | 3, 6, 12 | Sec. 2.2 |
| Q^[l] = 1 + I^[l] + F^[l] | word length | 3, 6, 18, B31 | Sec. 2.2 |
| S^[l] = 2^F[l] | integer scale of layer l; integer n stands for n·2^−F | 3, 12, B26 | Sec. 4.1 |
| range | integers −2^(Q−1) … 2^(Q−1)−1; reals [−2^I, 2^I − 2^−F] | 3, 12 | not stated |
| RHAZ(n, d) | n/d rounded half away from zero | 4, 12 | Eqs. 3, 5 |
| sat_Q(v) | clamp v to [−2^(Q−1), 2^(Q−1)−1] | 12 | Eq. 3 (written incorrectly with RHAZ) |
| Ŵ_ik^[l], b̂_i^[l] | integer weight and bias at scale S^[l] | 12 | Eq. 5 |
| â_k^[l−1], ẑ_i^[l], â_i^[l] | integer input activation; clamped pre-activation; ReLU output | 12, 14, B | Eq. 5 |
| W_ik^[l] | real weight | B26 | Eq. 9 |

## Verification and contracts

| Symbol | Meaning | Slides | Paper |
|---|---|---|---|
| A_in^[l] | assumed integer input box of layer l | 6, 11–14, 16, 20 | Eqs. 6–8 |
| A_in^[1] | box of quantized endpoints of B_ε(x₀); needs q(B_ε(x₀)) ⊆ A_in^[1] for real inputs | 11, 16, 20 | Alg. 1 line 3 |
| G_pre^[l] | guarantee box for the clamped pre-activation | 6, 12, 13 | Eq. 6 |
| G_act^[l] = ρ(G_pre^[l]) | post-activation guarantee | 6, 13 | Sec. 4.2 |
| ρ | activation: ReLU (hidden), identity (output) | 6, 13 | Eq. 2 |
| E^[l] | separately verified affine enclosure (bound tightening) | 13 | Sec. 4.2 text |
| P^[l] | backward preimage; P^[l] ⊆ (f^[l+1:L])^−1(O) | 6, 7, 11, 13, B25, B26 | Sec. 4 |
| f^[l+1:L] | float suffix, layers l+1 … L | 13, B25 | Sec. 4 |
| p⁻, p⁺ | preimage bounds, integer units, rounded outward | 13, B26 | Eq. 11 |
| δ^[l], δ_i^[l] | per-neuron error budget, integer units | 6, 11, 13, B26, B30 | Eq. 9 |
| M_k | max \|â_k^[l−1]\| over A_in^[l] | B26 | Eq. 10 |
| T^[l] | deflated target [p⁻ + δ, p⁺ − δ] | 13, B26 | Eq. 11 |
| Assum^[l], Guar^[l] | harness assumption and guarantee; query Assum ∧ ¬Guar | 12 | Eq. 12 |
| G_i^[l](â) | guarantee of output neuron i | 14, B28 | Eq. 13 |
| B_r | neuron set of block r | 14, B28 | Eq. 13 |
| β | block size (maximum neurons per query) | 14, 15, 17, 19, B | Sec. 4.5, Table 4 |
| C_h^±, D_h | bounds and direction of relational cut h | B29 | Eqs. 14–15 |
| x̂, X̂ | encoded input; encoded input domain | B29 | Eq. 15 |
| Ψ_j | output margin: ŷ_t > ŷ_j over A_in^[L] ∩ C_cuts | 6, 11, 13, B25, B30 | Eq. 17 |
| ŷ_t, ŷ_j | integer logits of the generated C | B25, B30 | Eq. 17 |
| G_t^−, G_j^+ | interval bounds of output logits | B30 | Eq. 16 |
| C_cuts | conjunction of validated cuts | B30 | Eq. 17 |

## Operators

| Operator | Meaning |
|---|---|
| ∀ | for all |
| ∈ | belongs to |
| ⊆ | is contained in (the left side lies inside the right side) |
| ∩ | intersection |
| ⊕ | Minkowski sum |
| ∧, ⋀ | and; conjunction over an index set |
| ¬ | not |
| ⇔ | is equivalent to |
| ⇒ | implies |
| ← | assignment / construction |
| ≡ | is defined as |
| ⊤ | transpose |
| ⌈·⌉, ⌊·⌋ | round up; round down |
| L∞ | maximum norm |

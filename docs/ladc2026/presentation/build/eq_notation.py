"""Per-slide equation notation for the speaker notes (math_review_v3).

EQREF[slide_function] = [(symbol as written on the slide, plain-text key or None, meaning on that slide)].
The key is searched in the slide's plain text by the audit (build/audit_notation.py); None = generic letter
or operator that cannot be matched reliably as a substring. Only symbols that appear on that slide are listed.

Index convention used on the slides (paper indices in brackets where they differ):
  i  output neuron of layer l;  k  input neuron of layer l  [paper: j in Eqs. 5, 9, 10];
  j  competitor class, j != t;  t  target class  [paper Sec. 2.3: c];  r  block index;
  K  number of blocks  [paper: k in Eq. 13];  h  cut index  [paper: k in Eqs. 14-15].
"""

HEADING = "Equation Notation — Presenter Reference (not to be spoken)"

# shared wording (context-specific entries are written out in full below)
_x0 = ("x₀", "x0", "the reference input: the centre of the verified region (an MNIST image, an Iris or Seeds sample)")
_x = ("x", None, "an arbitrary input inside the region B_ε(x₀)")
_eps = ("ε", "ε", "the L∞ radius of the region: the largest change allowed in each input coordinate "
                   "(MNIST: raw pixel units on the 0–255 scale)")
_B = ("B_ε(x₀)", "Bε(x0)", "the input region: all inputs whose coordinates each differ from x₀ by at most ε, "
                            "clipped to the valid input domain")
_q = ("q", "q(", "the input encoder: clips, scales by 2^F and rounds half away from zero to the integer inputs "
                 "of the generated C")
_Nhat = ("N̂", "N̂", "the quantized network, i.e. the integer computation performed by the generated C")
_N = ("N", None, "the original floating-point network")
_t = ("t", None, "the target class (the reference model's prediction at x₀)")
_j_comp = ("j", None, "a competitor class, any class other than t")
_forall = ("∀", "∀", "for all")
_in = ("∈", "∈", "belongs to (is an element of)")
_neq = ("≠", "≠", "different from")
_gt = (">", None, "strictly greater than; ties count as a failure")
_sub = ("⊆", "⊆", "is contained in; the left set must lie inside the right set")
_Ain_l = ("A_in^[l]", "Ain[l]", "the assumed integer input box of layer l (the layer contract's assumption)")
_Ain_1 = ("A_in^[1]", "Ain[1]", "the integer input box of the first layer, built by quantizing the two endpoints "
                                "of each coordinate interval of B_ε(x₀)")
_zeta = ("ζ^[l]", "ζ[l]", "the fixed-point format of layer l, i.e. the pair (I^[l], F^[l])")
_beta = ("β", "β", "the block size: the maximum number of output neurons in one ESBMC query")
_Linf = ("L∞", "L∞", "the maximum-norm: distance = largest absolute coordinate difference")
_Psi = ("Ψ_j", "Ψj", "the output-margin obligation for competitor j: the target logit exceeds the logit of j for "
                     "every input of the last-layer box (Eq. 17)")
_P = ("P^[l]", "P[l]", "the backward preimage of layer l: a region of layer-l values from which the remaining "
                       "floating-point layers reach the safe output region (a sufficient condition)")
_delta = ("δ^[l]", "δ[l]", "the per-neuron error budget of layer l, in integer units of scale 2^F[l]")
_Qbits = ("Q^[l]", "Q[l]", "the total word length of layer l in bits, Q^[l] = 1 + I^[l] + F^[l] (sign bit included)")

EQREF = {
    "s_why_quantize": [
        ("I", None, "number of integer bits, not counting the sign bit (here I = 1)"),
        ("F", None, "number of fractional bits (here F = 2)"),
        ("Q", None, "total word length in bits, Q = 1 + I + F (sign + integer + fractional); here Q = 4"),
        ("2^−F", "2−F", "the step between neighbouring representable values; an integer n stands for n · 2^−F"),
        ("2^−2 = 0.25", "2−2", "the step of this illustrative format"),
        ("n", None, "the stored signed integer; here n ∈ {−8, …, 7}, i.e. −2^(Q−1) … 2^(Q−1) − 1"),
        ("[−2.00, 1.75]", "[−2.00, 1.75]", "the representable real range [−2^I, 2^I − 2^−F] for I = 1, F = 2"),
        ("→", None, "'is stored as': rounding half away from zero inside the range, saturation (clamping) outside it"),
    ],
    "b_decision": [
        ("y", None, "the illustrative score; class A if y > 0, otherwise class B"),
        ("w₁, w₂", "w1", "the two weights of the toy score: real values 0.30 and −0.20; quantized integers 1 and −1 "
                         "(values 0.25 and −0.25)"),
        ("x₁, x₂", "x1", "the two input features of the toy score (not the network input x of later slides); "
                         "real values 1.00 and 1.40, quantized integers 4 and 6"),
        ("x = (1.00, 1.40)", "x = (1.00, 1.40)", "the example input point in the (x₁, x₂) plane"),
        ("I = 1, F = 2", "I = 1, F = 2", "the illustrative format (1 integer bit, 2 fractional bits, step 0.25)"),
        ("acc", "acc", "the integer accumulator w₁x₁ + w₂x₂ computed on integers; its scale is 2^(2F) = 16"),
        ("RHAZ(−2 / 4)", "RHAZ", "integer division of the accumulator by 2^F = 4, rounding half away from zero: "
                                "−0.5 becomes −1"),
        ("x₂ = 1.5 x₁", "1.5 x1", "the decision boundary (y = 0) with the real weights"),
        ("x₂ = x₁", None, "the decision boundary with the quantized weights (input rounding ignored)"),
    ],
    "s_robustness": [
        _x0, _x, _eps, _B, _q, _Nhat,
        ("N̂(q(x))_t", "N̂(q(x))t", "the score (logit) of the target class t for the encoded input q(x)"),
        ("N̂(q(x))_j", "N̂(q(x))j", "the score of competitor class j for the same input"),
        _t, _j_comp, _forall, _in, _gt, _neq,
    ],
    "b_notation": [
        _N, _Nhat, _x0, _x, _B, _eps, _Linf, _t, _j_comp, _neq, _zeta,
        ("I^[l], F^[l]", "I[l]", "integer bits (sign not counted) and fractional bits of layer l"),
        ("Q^[l] = 1 + I^[l] + F^[l]", "Q[l] = 1 + I[l] + F[l]", "word length of layer l: one sign bit, I^[l] "
                                                               "integer bits and F^[l] fractional bits"),
        ("n · 2^−F", "2−F", "the real value represented by the stored integer n"),
        ("q", None, "the input encoder: clip, scale by 2^F, round half away from zero, saturate"), _Ain_l,
        ("A_in^[L]", "Ain[L]", "input box of the output layer L (the last hidden layer's activations)"),
        ("G_pre^[l]", "Gpre[l]", "guarantee box for the clamped pre-activation of layer l"),
        ("G_act^[l] = ρ(G_pre^[l])", "Gact[l] = ρ(Gpre[l])", "the post-activation guarantee: ReLU (ρ) applied to "
                                                             "the pre-activation guarantee box"),
        ("ρ", "ρ", "the layer activation: ReLU for hidden layers, identity for the output layer"),
        _P, _delta, _Psi,
        ("ẑ, â, Ŵ, b̂", "ẑ", "hatted symbols: integer pre-activations, activations, weights and biases of the "
                            "generated C"),
        ("∀, ∈, ⊆, ∧, ¬", "∀", "the legend on the slide: for all, belongs to, is contained in, and, not"),
    ],
    "s_roles": [
        _P,
        ("assume(A); assert(G)", "assume(A)", "the harness restricts its inputs to the assumption A and asserts the "
                                              "guarantee G"),
        ("A ∧ ¬G", "A ∧ ¬G", "the formula ESBMC hands to Z3: an input satisfying A whose output violates G"),
        ("∧", "∧", "logical and"),
        ("¬", "¬", "logical not"),
        ("UNSAT / SAT", "UNSAT", "no satisfying assignment (verified within the bound) / a counterexample exists"),
        ("→", None, "'is reported as'"),
    ],
    "s_decision": [
        ("y", None, "the illustrative two-input score; class A if y > 0, otherwise class B"),
        ("I = 1, F = 2", "I = 1, F = 2", "the illustrative format: 1 integer bit, 2 fractional bits, step 0.25"),
        ("RHAZ", "RHAZ", "integer division rounding half away from zero, used to rescale the integer sum"),
        ("+0.02, −0.25", "+0.02", "the floating-point and the quantized score of the same input"),
    ],
    "s_overview": [
        _B, _x0, _P, _zeta,
        ("Φ", "Φ", "the set of candidate fixed-point formats"),
        _in, _delta,
        ("l, l+1", None, "the current hidden layer and the next one"),
        _Psi, _t, _j_comp, _neq,
    ],
    "s_composition": [
        ("A_in^[1], A_in^[2], A_in^[l], A_in^[l+1]", "Ain[1]", "assumed integer input boxes of layers 1, 2, l, l+1"),
        ("L", None, "number of affine layers; L−1 is the last hidden layer"),
        ("ẑ^[l](A_in^[l])", "ẑ[l](Ain[l])", "the set of clamped integer pre-activations that layer l produces for "
                                             "inputs in A_in^[l] (its exact image)"),
        ("G_pre^[l]", "Gpre[l]", "the contract box for the clamped pre-activation (deflated target widened by δ)"),
        ("E^[l]", "E[l]", "the affine enclosure proposed in Python and asserted by ESBMC in the same harness"),
        ("∩", "∩", "intersection of two boxes"),
        ("ρ", "ρ", "ReLU applied coordinate-wise to a box or a set"),
        ("⊆, ⊇", "⊆", "is contained in / contains"),
        _Psi, _t, _j_comp, _neq,
        ("⇒", "⇒", "implies"),
        ("â", "â", "an integer input vector of the first-layer box"),
        ("N̂(â)_t, N̂(â)_j", "N̂(â)t", "target and competitor logits computed by the generated C for input â"),
        ("G_act^[l]", "Gact[l]", "ρ(G_pre^[l]), the post-activation contract box used in paper Eq. 8"),
        _forall, _in, _gt,
    ],
    "s_bridge": [
        _N, _Nhat, _q, _x, _x0, _B,
        ("for all", "for all", "the property must hold for every listed x and every competitor j"),
        ("N(x)_t, N(x)_j", "N(x)t", "the float network's scores for the target t and a competitor j"),
        ("N̂(q(x))_t, N̂(q(x))_j", "N̂(q(x))t", "the generated C's integer scores for the encoded input q(x)"),
        _t, _j_comp, _in, _gt, _neq,
    ],
    "b_workflow": [
        _N, _x0, _eps, _t,
        ("Φ", "Φ", "the set of candidate fixed-point formats tried for each layer"),
        _P,
        ("A_in^[1] ← q(B_ε(x₀))", "Ain[1] ← q(Bε(x0))", "initialisation of the first-layer integer box from the "
                                                         "quantized endpoints of the region (Algorithm 1, line 3)"),
        ("←", "←", "assignment / construction, not a proved equality"),
        ("l", None, "the hidden-layer index, 1 … L−1"),
        ("L", None, "the number of affine layers; layer L is the output layer"),
        ("l < L−1?", "L−1", "the loop test: is there another hidden layer after l?"),
        _Ain_l, _zeta, _in, _delta,
        ("A_in^[l+1]", "Ain[l+1]", "the input box of the next layer, which receives the verified guarantee"),
        _Psi, _neq,
    ],
    "s_semantics": [
        _zeta,
        ("I^[l], F^[l]", "I[l]", "integer bits (sign not counted) and fractional bits of layer l"),
        ("n · 2^−F", "2−F", "the real value represented by the integer n"),
        ("[−2^I, 2^I − 2^−F]", "[−2I", "the representable real range of a format; it corresponds to the integers "
                                       "−2^(Q−1) … 2^(Q−1) − 1"),
        ("ẑ_i^[l]", "ẑi[l]", "the clamped integer pre-activation of output neuron i of layer l"),
        ("sat_Q(v)", "satQ", "saturation: clamp the integer v to [−2^(Q−1), 2^(Q−1) − 1] with Q = Q^[l]"),
        ("RHAZ(n, d)", "RHAZ", "integer division n / d rounded half away from zero (the C helper "
                               "div_round_half_away_from_zero_i128)"),
        ("Σ_k", "Σk", "sum over the input neurons k of layer l"),
        ("Ŵ_ik^[l]", "Ŵik[l]", "quantized integer weight from input k to output i, at scale 2^F[l]"),
        ("â_k^[l−1]", "âk[l−1]", "integer activation of input neuron k (output of layer l−1), at scale 2^F[l−1]"),
        ("2^F[l−1]", "2F[l−1]", "the rescaling divisor: it removes the input scale so the sum returns to scale 2^F[l]"),
        ("b̂_i^[l]", "b̂i[l]", "quantized integer bias of neuron i, at scale 2^F[l]"),
        ("â_i^[l] = max(0, ẑ_i^[l])", "âi[l] = max(0", "ReLU of the clamped pre-activation (hidden layers only)"),
        _Ain_l,
        ("G_pre^[l]", "Gpre[l]", "the layer guarantee: an admissible box for the clamped pre-activation ẑ^[l]"),
        ("Assum^[l] ∧ ¬Guar^[l]", "Assum[l]", "the harness query: an input in the assumption whose output violates "
                                              "the guarantee; ESBMC must show it unsatisfiable (Eq. 12)"),
        _forall, _in, ("∧, ¬", "¬", "logical and, logical not"),
    ],
    "s_synthesis": [
        _B, _x0,
        ("O", None, "the safe output region: outputs in which the target class t wins"),
        _P,
        ("f^[l+1:L]", "f[l+1:L]", "the floating-point suffix: layers l+1 to L composed"),
        ("(f^[l+1:L])^−1(O)", "−1(O)", "the exact preimage: every layer-l value that the suffix maps into O"),
        _sub,
        ("p⁻, p⁺", "p−", "lower and upper preimage bounds, converted to integers at scale 2^F[l] (rounded outward)"),
        _delta,
        ("T^[l]", "T[l]", "the deflated contract target: the preimage shrunk by δ^[l] on both sides"),
        ("⇒", "⇒", "implies"),
        ("2^F[l]", "2F[l]", "the integer scale of layer l"),
        ("ẑ^[l]", "ẑ[l]", "the clamped integer pre-activation computed by the C harness"),
        ("⊕", "⊕", "Minkowski sum: T ⊕ [−δ, δ] widens T by δ on both sides"),
        ("[−δ^[l], δ^[l]]", "[−δ[l]", "the box of allowed deviations"),
        _in,
    ],
    "s_blocks": [
        ("m", None, "the number of output neurons of the hidden layer"),
        _beta, _Ain_l, _zeta,
        ("â", "â", "an integer input vector of the layer, ranging over A_in^[l]"),
        ("G_i^[l](â)", "Gi[l]", "the guarantee for output neuron i: its clamped pre-activation lies in its "
                                "contract interval"),
        ("i", None, "an output neuron of the layer, 1 … m"),
        ("B_r", "B", "the set of output neurons in block r"),
        ("r", None, "the block index, 1 … K"),
        ("K", None, "the number of blocks (paper Eq. 13 writes k)"),
        ("⋀", "⋀", "conjunction over the listed neurons or blocks"),
        ("⇔", "⇔", "is equivalent to"),
        _forall, _in,
    ],
    "s_setup": [_eps, _in, _beta, _Linf],
    "s_outcomes": [
        ("∀ â ∈ A_in^[1]: N̂(â)_t > N̂(â)_j", "N̂(â)t", "the proved statement: for every integer input of the first-layer "
                                                     "box, the target logit beats every competitor logit"),
        ("â", "â", "an integer input vector in A_in^[1]"),
        _Ain_1, _Nhat, _t, _j_comp, _neq, _forall, _in, _gt, _B, _x0, _q,
        ("q(B_ε(x₀)) ⊆ A_in^[1]", "q(Bε(x0)) ⊆ Ain[1]", "the open obligation: the deployed encoding of every real "
                                                        "input of the region lies in the verified box"),
        _sub,
    ],
    "s_blocksize": [_beta, _eps],
    "s_accuracy": [_Qbits],
    "s_comparison": [_eps, _beta, _zeta],
    "s_scope": [
        ("q(B_ε(x₀)) ⊆ A_in^[1]", "q(Bε(x0)) ⊆ Ain[1]", "input-encoding coverage: the deployed encoding of every real "
                                                        "input of the region lies in the verified first-layer box"),
        _q, _B, _x0, _Ain_1, _sub,
    ],
    "b_earlier": [_eps],
    "b_algorithm": [
        _N, _x0, _eps, _t,
        ("Φ", "Φ", "the set of candidate fixed-point formats"),
        ("P^[l]", "P^[l]", "backward preimage of layer l, computed by MILP"),
        ("A_in^[1]", "A_in^[1]", "first-layer integer input box"),
        ("q(B_ε(x0))", "q(B_ε(x0))", "the encoded region (the algorithm writes x; the slide uses x0)"),
        ("L", None, "number of affine layers"),
        ("ζ^[l]", "ζ^[l]", "candidate format of layer l"),
        ("δ^[l]", "δ^[l]", "per-neuron error budget of layer l"),
        ("Ψ_j", "Ψ_j", "output-margin obligation for competitor j"),
        ("ŷ_t, ŷ_j", "ŷ_t", "target and competitor logits of the generated C"),
        ("←", "←", "assignment"),
        ("O", None, "the safe output region (target class wins)"),
        ("(f^[l+1:L])^−1(O)", "−1(O)", "the exact preimage of O under the float suffix, layers l+1 … L"),
        _sub, _neq, _in,
    ],
    "b_budget": [
        ("δ_i^[l]", "δi[l]", "error budget of output neuron i of layer l, in integer units of scale S^[l]"),
        ("Σ_k", "Σk", "sum over the input neurons k of layer l"),
        ("M_k", "Mk", "the largest absolute integer value of input k over A_in^[l]"),
        ("S^[l] = 2^F[l]", "S[l] = 2F[l]", "the integer scale of layer l; S^[l−1] is the scale of its inputs"),
        ("W_ik^[l]", "Wik[l]", "the real (unquantized) weight from input k to output i"),
        ("â_k^[l−1]", "âk[l−1]", "integer activation of input k"),
        ("δ_k^[l−1]", "δk[l−1]", "error budget inherited from input neuron k of the previous layer"),
        ("⌈·⌉", "⌈", "rounding up to an integer"),
        ("|·|", None, "absolute value"),
        ("A_in^[l]", "Ain[l]", "input box of layer l"),
        ("T^[l]", "T[l]", "deflated contract target"),
        ("p⁻, p⁺", "p−", "integer lower and upper preimage bounds"),
        ("⊕", "⊕", "Minkowski sum: add every point of one box to every point of the other"),
        ("[−δ^[l], δ^[l]]", "[−δ[l]", "the box of allowed deviations"),
        ("P^[l]", "P[l]", "the preimage box, rounded outward to integers: [⌊S^[l] p⁻⌋, ⌈S^[l] p⁺⌉]"),
        ("ẑ^[l]", "ẑ[l]", "the clamped integer pre-activation checked by the harness"),
        ("⌊·⌋", "⌊", "rounding down to an integer"),
        ("⇒", "⇒", "implies"),
        _sub, _in,
    ],
    "b_harness": [
        ("in_lo[j], in_hi[j]", "in_lo", "integer lower and upper bounds of input j (the box A_in^[l]); "
                                        "j here is the C loop index over inputs"),
        ("weights[i][j], biases[i]", "weights", "quantized integer parameters of output neuron i"),
        ("s_lb, s_ub", "s_lb", "exact minimum and maximum of the accumulator over the box (sign-aware endpoints)"),
        ("mac_i128", "mac_i128", "multiply-accumulate in __int128"),
        ("div_round_half_away_from_zero_i128(·, 256)", "div_round", "RHAZ division by the input scale 2^8"),
        ("clamp_bounds_to_signed_range", "clamp_bounds", "saturation of both bounds to TOTAL_BITS = Q = 13"),
        ("target_lo, target_hi, delta", "delta", "deflated target T and budget δ; the assertion checks "
                                                 "[lb, ub] ⊆ T ⊕ [−δ, δ]"),
        ("__ESBMC_assert", "__ESBMC_assert", "the property ESBMC must prove for every execution"),
        _beta, _eps,
    ],
    "b_block_proof": [
        ("â", "â", "an integer input vector of the layer"), ("A_in^[l]", "Ain[l]", "the layer's input box"),
        ("G_i^[l](â)", "Gi[l]", "guarantee for output neuron i"),
        ("m", None, "number of output neurons"), ("i", None, "output neuron index"),
        ("B_r; B_1, …, B_K", "B", "block r; the K blocks partition {1, …, m}"),
        ("K", None, "number of blocks"), ("r", None, "block index"), _zeta,
        ("⋀", "⋀", "conjunction"), ("⇔", "⇔", "is equivalent to"), ("∧", "∧", "logical and"), _forall, _in,
    ],
    "b_cuts": [
        ("C_h^−, C_h^+", "Ch", "lower and upper bounds of relational cut h"),
        ("D_h", "Dh", "the direction (coefficient vector) of cut h"),
        ("⊤", "⊤", "transpose: D_h^⊤ â is a weighted sum of activations"),
        ("â^[l−1]", "â[l−1]", "the integer activations of layer l−1 (the inputs of layer l)"),
        ("â^[l−1](x̂)", "(x̂)", "those activations as computed by the generated C from the encoded input x̂"),
        ("x̂", "x̂", "an encoded (integer) network input"),
        ("X̂", "X̂", "the encoded input domain, i.e. the first-layer box A_in^[1]"),
        ("≤", "≤", "less than or equal"), _forall, _in,
    ],
    "b_output": [
        ("G_t^−", "Gt", "lower bound of the target logit from the output-layer interval"),
        ("G_j^+", "Gj", "upper bound of competitor j's logit"),
        ("δ_t, δ_j", "δt", "error budgets of the target and competitor outputs"),
        _Psi,
        ("≡", "≡", "is defined as"),
        ("â^[L−1]", "â[L−1]", "integer activations of the last hidden layer"),
        ("A_in^[L]", "Ain[L]", "input box of the output layer L"),
        ("C_cuts", "Ccuts", "the conjunction of formally validated relational cuts"),
        ("∩", "∩", "intersection"),
        ("ŷ_t(·), ŷ_j(·)", "ŷt", "target and competitor logits computed by the generated C"),
        _t, _j_comp, _neq, _forall, _in, _gt,
    ],
    "b_table2": [_Qbits, _beta],
    "b_table4": [_beta, _eps],
    "b_ablation": [_beta, _zeta],
    "b_baselines": [_Linf],
}

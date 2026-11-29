# LADC 2026 deck: mathematical audit (math_review_v3)

**Deck audited:** `LADC2026_PreQ-BMC_UFAM_math_review_v3.pptx`, built from `LADC2026_PreQ-BMC_UFAM_context_v2.pptx`, which is unchanged.

**Reference:** the LADC camera-ready paper. Paper-level findings are numbered #1–#22 in `PAPER_INCONSISTENCIES_LADC2026.md`.

**Slide numbers** are those of v3: the new notation slide is slide 6, so every slide from 6 onward is one higher than in context_v2.

**Domain column:**
- **R** — real arithmetic;
- **Z** — integer fixed-point arithmetic;
- **B** — abstract bounds or sets.

| Slide | Expression on slide (v3) | Paper | Domain | Check | Decision |
|---|---|---|---|---|---|
| 3 | Q = 1 + I + F; step 2^{−F}; range [−2.00, 1.75] for I = 1, F = 2; 0.30 → 0.25, 2.40 → 1.75 | Sec. 2.2, Eq. 3 | R↔Z | Range [−2^I, 2^I − 2^{−F}] holds for I excluding the sign bit (#3). Recomputed: 0.30·4 = 1.2 → 1; 2.40·4 = 9.6 → 10 → clamped to 7 | Kept |
| 4 | y = w1x1 + w2x2; float +0.02; ints (1, −1), (4, 6); acc = −2; RHAZ(−2/4) = −1 → −0.25; boundaries x2 = 1.5x1, x2 = x1 | Illustrative | R, Z | Exact rational recomputation; the point is A with real weights and B with quantized weights. Labelled illustrative; the plot ignores input rounding (stated) | Kept |
| 5 | ∀ x ∈ B_ε(x0): N̂(q(x))_t > N̂(q(x))_j, ∀ j ≠ t | Eq. 4 | R input, Z network | Matches Eq. 4. This is the **real-input** property; the 26 proofs establish the encoded-domain version (slide 16) | Kept; notes explain the two versions |
| 6 | Glossary (new) | Secs. 2–4 | — | Every entry checked against the paper and code; index mapping in the glossary file | New |
| 7 | assume(A); assert(G); A ∧ ¬G; UNSAT → VERIFIED | Sec. 2.4, Eq. 12 | logic | Correct | Kept |
| 8 | N(x)_t > N(x)_j versus N̂(q(x))_t > N̂(q(x))_j for all x ∈ B_ε(x0), j ≠ t | Eq. 4, Alg. 1 line 1 | R / Z | Correct; "for all" written in words | Kept |
| 11 | Inputs N, x0, ε, t, Φ; A_in^{[1]} ← q(B_ε(x0)); Ψ_j; l < L−1 | Fig. 1, Alg. 1 | B | Paper writes x for the centre and "=" in Fig. 1. Changed to x0 (consistent with Sec. 4.1) and "←" (construction, as in Alg. 1), because equality with the deployed encoder's image is not established (#7) | **Changed** |
| 12 | ζ^{[l]} = (I^{[l]}, F^{[l]}); n·2^{−F}; [−2^I, 2^I − 2^{−F}]; ẑ_i = sat_Q(RHAZ(Σ_k Ŵ_ik â_k^{[l−1]}, 2^{F[l−1]}) + b̂_i); â_i = max(0, ẑ_i); ∀ â^{[l−1]} ∈ A_in^{[l]}: ẑ^{[l]} ∈ G_pre^{[l]}; RHAZ(n, d); sat_Q(v) = clamp | Eqs. 3, 5–7, 12 | Z | Scales checked. Input index changed j → k to free j for competitors (#5). sat_Q defined as a clamp, correcting Eq. 3 (#1). Two-argument RHAZ defined (#2). Range added (#3). The paper's ⟨I, F⟩ is written (I, F) because ONLYOFFICE garbles ⟨⟩ in Arial | **Changed** |
| 13 | P^{[l]} ⊆ (f^{[l+1:L]})^{−1}(O); T^{[l]} = [p⁻ + δ, p⁺ − δ]; G_act = ρ(G_pre); "⊆ (Eq. 8)" | Secs. 4.2–4.3, Eqs. 8, 11 | B; T in Z | Inclusion direction correct (sufficient). Added "p± and δ^{[l]} in integer units of scale 2^{F[l]}" (#11). Added a footnote that with tightening A_in^{[l+1]} = G_act ∩ E^{[l]} (#9). Centre renamed x → x0 | **Changed** |
| 14 | ∀ â ∈ A_in^{[l]}: ⋀_{i=1..m} G_i(â) ⇔ ⋀_{r=1..K} ∀ â ∈ A_in^{[l]}: ⋀_{i∈B_r} G_i(â) | Eq. 13, Sec. 4.5 | B | Paper writes ∀x and k blocks. Changed to ∀ â ∈ A_in^{[l]} and K (#15, #16). Equivalence holds for a partition with a shared domain | **Changed** |
| 15 | ε ∈ {…}; β = 2 | Sec. 5.1 | — | Correct | Kept |
| 16 | ∀ â ∈ A_in^{[1]}: N̂(â)_t > N̂(â)_j, j ≠ t; A_in^{[1]} = box of quantized endpoints; not yet shown: q(B_ε(x0)) ⊆ A_in^{[1]} | Secs. 4.7, 5.3, 6 | Z / B | Previously "A_in^{[1]} = q(B_ε(x))" with the centre as x. Now the proved statement and the open obligation are both formal (#7) | **Changed** |
| 17–19 | β, ε, Q^{[l]}, ζ^{[l]} as labels | Tables 2–4 | — | Correct | Kept |
| 20 | Input-encoding coverage: q(B_ε(x0)) ⊆ A_in^{[1]} for the deployed encoder (endpoints in float32) | Sec. 6 | B | Formal statement of the limitation (#7) | **Changed** |
| 25 (backup) | Algorithm 1 transcription | Alg. 1 | — | x → x0 for consistency; otherwise verbatim | **Changed** |
| 26 (backup) | Eqs. 9–11 with index k; M_k over A_in^{[l]}; harness asserts ẑ ∈ T ⊕ [−δ, δ] = integer P = [⌊S p⁻⌋, ⌈S p⁺⌉] | Eqs. 9–11 | Z | Units verified (#12). Outward rounding and what the harness asserts made explicit (#10, #11) | **Changed** |
| 27 (backup) | Harness code | Sec. 4.4 | Z | Matches the generated file (simplified excerpt) | Kept |
| 28 (backup) | Eq. 13 with K, â | Eq. 13 | B | As slide 14 | **Changed** |
| 29 (backup) | C_h^− ≤ D_h^⊤ â^{[l−1]} ≤ C_h^+; ∀ x̂ ∈ X̂ | Eqs. 14–15 | Z | Cut index renamed k → h (#5); X̂ is the encoded domain (notes) | **Changed** |
| 30 (backup) | G_t^− − δ_t > G_j^+ + δ_j; Ψ_j ≡ ∀ â^{[L−1]} ∈ A_in^{[L]} ∩ C_cuts: ŷ_t > ŷ_j | Eqs. 16–17 | B / Z | Transcribed correctly; Eq. 16 ambiguity noted (#18) | Kept |

## Notation sections in the speaker notes
- **What was added.** On the 27 slides that carry equations or mathematical symbols, the notes now end with **"Equation Notation — Presenter Reference (not to be spoken)"**. It lists only the symbols on that slide, with the meaning they have there. The data is in `build/eq_notation.py`.
- **Automated check.** `build/audit_notation.py`; output in `data/notation_audit_v3.txt`. For every slide it checks that:
  1. the section is the last part of the notes;
  2. every listed symbol whose plain-text key can be matched occurs on the slide;
  3. every mathematical glyph on the slide (∀ ∈ ⊆ ∧ ⋀ ¬ ⊕ ≠ ⇔ ⇒ ← ∩ ≡ ⊤ Σ ⌈ ⌊ ε ζ δ β ρ Ψ Φ, the hatted symbols, RHAZ, sat_Q, L∞, A_in, G_pre, G_act, P^{[l]}, T^{[l]}, Q^{[l]}) is explained.
- **Result.** No problems. The audit caught four real gaps (glossary symbols, a ⊆ on the algorithm slide, a ⇒ on the budget slide, ε and β in the harness caption), all fixed. It also caught a rendering bug: the glossary printed raw `^{…}` because bold text could not contain sub- or superscripts. The markup parser now nests.
- **Limits.** Single-letter symbols (x, t, j, l, L, m, r, K, i) cannot be matched as substrings, so they were checked by reading each slide. Visual check: all 36 slides rendered with LibreOffice and with ONLYOFFICE's converter (x2t); every equation slide inspected.

## Answers to the final critique questions
1. **Mathematically incorrect equations in the slides?** None now. Before v3, slides 11 and 16 wrote "A_in^{[1]} = q(B_ε(x))" as if equality with the deployed encoder's image were proved. Slide 13's composition arrow implied Eq. 8 holds literally under tightening. Both are fixed.
2. **Slides inconsistent with the paper?** Only deliberately: index renames (j → k for input neurons, k → K, k → h), ∀x → ∀ â, x → x0, sat_Q as a clamp, ⟨⟩ → (). Each is listed above and maps one-to-one to the paper.
3. **Inconsistencies in the paper?** Yes. There is one confirmed error (#1, the saturation definition). Seven claims or rules are stronger than, or different from, what the code establishes: #7, #8, #9, #10, #19, #21, #22. Notation and missing-assumption issues: #2–#6, #11–#17, #20. Two items are unresolved (#17, #18).
4. **Inclusion directions.** P^{[l]} ⊆ (f^{[l+1:L]})^{−1}(O), T ⊕ [−δ, δ] ⊆ P and G_act ⊆ A_in^{[l+1]} all have the right direction. The last is not the rule actually used under tightening (#9).
5. **Real vs integer quantities.** Now distinguished on slides 12, 13, 16 and 26. The paper mixes p± (real) with δ (integer) in Eq. 11 (#11).
6. **Formats and ranges.** Q = 1 + I + F with the sign bit excluded from I. Integer range −2^{Q−1} … 2^{Q−1}−1; real range [−2^I, 2^I − 2^{−F}]. Correct on slides 3 and 12.
7. **Local robustness.** Stated precisely (strict inequality, all j ≠ t, clipped box). The real-input form (slide 5) and the encoded-domain form (slide 16) are now separated.
8. **Contracts.** Correct (Eqs. 6–8), with the tightening footnote.
9. **Input-encoding limitation.** Now formal: q(B_ε(x0)) ⊆ A_in^{[1]} for the deployed encoder is the missing obligation (slides 16, 20).
10. **Blocks and output margins.** Correct after the K / â renaming.
11. **Does the notation slide help?** Yes, as a reference. It removes the j/k ambiguity up front and states the "hats are integers" convention. It is dense (19 items), so the presenter should not read it.
12. **Notation notes complete?** Yes, on all 27 equation-bearing slides (automated plus visual check).
13. **20 minutes?**
    - Planned narration: 1100 s (18.3 min); word counts give about 18.5 min.
    - That leaves little margin. Rehearsal is likely to run 19–20 min.
    - If it runs long, cut slide 7 (tools, 40 s) to 25 s and shorten slide 6 to 20 s.

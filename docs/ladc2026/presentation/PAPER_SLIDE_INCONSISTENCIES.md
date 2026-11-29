# LADC 2026: paper, implementation and slide inconsistencies (v4)

This file extends `PAPER_INCONSISTENCIES_LADC2026.md` (items #1–#22, unchanged). The detailed composition and input-coverage evidence is in `SOUNDNESS_AUDIT.md`. The manuscript was not modified.

## Changes in status since v3

| # | Topic | v3 status | v4 status | Evidence |
|---|---|---|---|---|
| 9 | Eq. 8 vs verified bound tightening | Notation: Eq. 8 not literally the rule used | **Resolved as a sound alternative rule.** The code proves R^[l] ⊆ G_pre^[l] ∩ E^[l] in one harness and builds A_in^[l+1] = ρ(G_pre^[l] ∩ E^[l]). Eq. 8 (G_act ⊆ A_in^[l+1]) is the untightened rule and is false under tightening (Iris example: [38, 57] vs [44, 51]). The paper should state the rule actually used. | `c_templates._reachable_bound_assertion`; `preqbmc._record_hidden_chaining_check`, `_layer_input_bounds_int` |
| 7 | Input box A_in^[1] | Missing assumption | Unchanged and sharpened. Equality with q(B) holds only for exact endpoints. The code quantizes float32-normalized endpoints; deployment uses float64. Input-box width checked: same Q as the deployed encoder (no mismatch). | `pipeline.py` lines 1190–1200; `quantize_interval_int_bounds`; `_export_integer_bits` |
| 18 | Eq. 16 meaning | Unresolved | **Not used in the evaluated configuration.** With tightening the analytic shortcut is disabled and every competitor is an exact ESBMC query. The ambiguity in the paper remains. | `preqbmc.py` lines 1770 and 1994 |

## New findings

| # | Finding | Class | Confidence | Slide action |
|---|---|---|---|---|
| 23 | With tightening, the recorded `chaining_ok` compares the stored box with itself and is always true. It is not independent evidence of composition; soundness comes from the harness assertions and the box hand-over. | Reporting / methodological note | High (code) | Notes on slide 13; `SOUNDNESS_AUDIT.md` |
| 24 | The claim "DeepPoly and MILP propose; only ESBMC results certify" (v3, slides 7 and 28) understates DeepPoly's role (the source prerequisite) and does not say what the ESBMC proof still trusts. In the evaluated configuration, neither DeepPoly nor MILP output is an assumption of the encoded-domain proof. | Slide wording | High | Slide 7 rewritten; B28 and B38 reworded; trusted list adds the Python input-box construction |
| 25 | Reachable-bound assertions were confirmed in one accepted harness and in the template; not re-checked across all logs (external disk unreadable). | Unresolved (evidence gap) | — | Listed as open in `SOUNDNESS_AUDIT.md` |
| 26 | `__int128` representability is established by a static Python bound, not by ESBMC (no `--overflow-check`). | Missing statement in the paper (Sec. 4.4 says "provided that…") | High | Trusted line on slide 20 |

## Slide corrections that depend on these findings
- **Slide 13 (new composition slide).** Shows the checked inclusion and the constructed assumption, and footnotes that Eq. 8 is the untightened rule.
- **Slides 16 and 20.** State the open obligation q(B_ε(x₀)) ⊆ A_in^[1].
- **Slide 7.** States the roles precisely.

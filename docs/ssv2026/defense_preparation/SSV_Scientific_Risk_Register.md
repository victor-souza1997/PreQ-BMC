# SSV scientific risk register

*Ranked by consequence for the scientific claim.* The first group can change whether an accepted certificate justifies its stated property. The second group changes how a valid result should be interpreted or reported. The final group concerns generalization and reproducibility. Suggested wording is for the presentation and Q&A; the manuscript and slides are source material.

## Risks to the conditional proof

### 1. Original affine coverage omitted touched zero-sum columns

**Affected claim.** Completeness of the original ESBMC coverage for affine certificate arithmetic. This is a **demonstrated technical defect**. A cancellation may be true, but omitting its reconstruction leaves that part of the original solver record incomplete.

**Evidence and status.** P1 independently reconstructed expected assertion coverage from CSR support. P2 identified 448/535 touched columns in 06267/04083. The missing sum, quotient and residual identities numbered 1,344/1,605 and were grouped in 241/264 additional successful harnesses. Across seven saved exports, 1,510 supplementary harnesses closed coverage in 35 shards. The targeted omission is addressed for these artifacts. The result does not establish the correctness of arbitrary translations or conference endorsement of the supplement.

**Action.** Spoken clarification alongside v9 16–17, 24, with backup 40. Say “The original solver evidence had a coverage gap. The conditional evidence for the saved certificates includes a later, separately recorded verification of those missing identities.” Preserve original costs in Table IV. A05, C30. [P2 report](/home/joao/code/preqbmc-qformat/docs/ssv2026/P2_reaudit.md) · [Actual supplementary C](../../../output/p2_reaudit_20261030/test_06267/l4_supplement/harnesses/zero_00032.c)

### 2. Correct assertions can refer to an incorrect chain or neuron

**Affected claim.** Transfer of local inequalities to the classifier. An invalid dependency or emitter can make a collection of successful solver checks irrelevant. This is a **potential soundness concern** with documented structural failure modes.

**Evidence and status.** P1 added checks for actual layer traversal, step identities, neuron/side ownership, rival coverage, clamp citations, shard coverage and mutations. The saved exports passed the retrospective structural checks. The original chain-close C includes precomputed true coefficient-link flags. Even after P1/P2, matching assertion labels does not prove that every C expression implements its label. Translation, interstep arithmetic linkage and closure remain trusted.

**Action.** Clarify v9 13–17 and 39–40. Attribute arithmetic and local implications to ESBMC and typed graph construction and closure to Python. An independent semantic checker is an additional research project. A02–A06, C30. [P1 audit](/home/joao/code/preqbmc-qformat/docs/ssv2026/P1_checker_closure.md) · [Historical chain-close C](../../../output/crown_chain_v2_test_20260925/005/check_l4/harnesses/chain_00038/chain_margin_40-38_chain_close.c)

### 3. Source binding and arithmetic domains are assumptions of the theorem

**Affected claim.** The result refers to the actual pinned C with well-defined finite arithmetic. **Trusted assumptions** include the ordered source parser, exact operation order and static range reasoning.

**Evidence and status.** Both certified source copies match the int64 bundle source. Ordered Python binding spans represented rows and geometry; a sampled symbolic L4 row-zero check corroborates one read path. The largest deployed static MAC envelope is 33,948,696,576. The generic overflow flag was absent in the pinned campaign; the ablations cover selected cases, including 66 pilot obligations without interval flags. The matching digests and bounded samples cannot discharge complete independent source equivalence or an all-expression overflow theorem.

**Action.** Preserve v9 17, 38, 40, 47; explicitly name the scope of samples. Further research could independently check C correspondence and verify all necessary expression ranges, including temporaries. A06, A11, B28. [Source and sample register](../technical_handbook_ssv/v2/EVIDENCE.md) · [Ablations](../roundtable/SYNTHESIS.md)

### 4. Raw positive gaps, signed residuals and saturation need precise wording

**Affected claim.** Integer row substitution and the final strict *clamped* winner. A wrong quotient, slope direction or missing rail condition can invalidate the proof.

**Evidence and status.** V9 slide 14 says coefficients pass through division exactly, while its own pseudocode shows a floor and residual. Actual s2 produces −1,022,855=256(−3,996)+121. V9 slide 13's closing wording conflates conventional CROWN with the team's integer finder. For the actual 06267 root, raw lower bound 584 and the target interval [2,137,4,298] support the clamped comparison. P1 checked clamp citations. The selected numerical example is resolved; implementation-wide translator validity remains conditional.

**Action.** Recommended slide corrections for 13–14: “Our integer finder proposes signed relations”; “Decompose each column into floor quotient and nonnegative residual; bound the residual in the intercept.” Say who checks rail citations. A07, A09–A10, C31. [Historical root extract](../technical_handbook_ssv/v2/evidence/test_06267_trace.json) · [v9 slides](../presentation_sbesc2026/SBESC2026_SSV_PreQ-BMC_v9.pdf)

## Risks to experimental interpretation

### 5. The manuscript's unrestricted FAILED sentence conflicts with the box ledgers

**Affected claim.** Whether every generated ESBMC obligation succeeded. This is a **demonstrated reporting discrepancy**. The camera-ready V-A says no ESBMC obligation returned FAILED.

**Evidence and status.** For each successful image, 589 required layer blocks verified. Separately, 42 optional interval-margin and 42 associated abstract-witness obligations were marked FAILED. Table IV's “84 output margins” across two successful images can be confused with 84 optional failures *per image*. The relational proof closes 42 rivals per image. No concrete solver-generated counterexample was recorded, and the eight nominally incorrect centers remain visible. The record discrepancy is resolved by naming the obligation class.

**Action.** Use backup 35 with 16, 39 and 41. Say “The optional box margin route failed. Required relational evidence, including the separately dated supplement, closed the margins.” Avoid unrestricted “no failures.” B17, C29. [Original 005 box ledger](../../../output/crown_chain_v2_test_20260925/005/box/proof/proof_summary.json) · [04083 box ledger](../../../output/crown_chain_v2_test_20260925/015/box/proof/proof_summary.json)

### 6. Replacing the primary estimate with the rerun estimate changes the experiment

**Affected claim.** Empirical proof yield, including stopping and selection. This is an **experimental limitation**, distinct from whether a completed proof is valid.

**Evidence and status.** Primary 1/80, 17 checker aborts; amended 2/80, 16. All 17 original checker-abort rows have updated attempt records. An interim note listing eleven retries as pending was superseded. Image 04083 reused L0–L3, ran 2,720 L4 checks at four jobs and rechecked all 50,851 harness hashes at aggregation. The sample and per-call limits stayed fixed. Scheduling can affect resource-limited completion. The results without host contention are unknown.

**Action.** Report both rates in that order, use v9 19, 35, 42, and retain 80 as the denominator. If discussing the 16 aborts on slide 23, specify “after the disclosed rerun.” Do not treat Wilson intervals as uncertainty about proof truth. A12–A13, B23, C33. [Primary ledger](../../../output/crown_chain_v2_test_20260925/results_preregistered_primary.json) · [Final ledger](../../../output/crown_chain_v2_test_20260925/results.json)

### 7. Precision and scalability claims exceed the available comparisons if left unqualified

**Affected claim.** The prevalence of true robustness and the performance advantage of the method. Both are **experimental limitations**. A negative lower bound can coexist with a robust network; a timed-out baseline has no observed completion time.

**Evidence and status.** Fifty-four test screens were inconclusive. Separate validation 016 diagnostics improved one rival from −876 to −647 using slope/side refinement; a partition gave −646 for its worse child, while the tested additional relational queries were inconclusive. V9 backup 41 combines those mechanisms in one sentence. The direct full compact validation query used a different property/build/image than the decomposed test runs. The dominant test proof-work shard was zero-based L2, which owns work through earlier layers. The camera-ready abstract correctly describes summed call time; an older audit's “CPU-hours” correction refers to an earlier draft.

**Action.** Correct the mechanism attribution on backup 41. Use v9 20, 35, 43 for observed cost without a speedup ratio or complexity law. Say “summed per-call elapsed seconds” and “aggregate peak solver RSS.” Further study needs matched settings and controlled scaling. B19–B22, C32–C34. [Camera-ready review history](../camera_ready_review_evidence.md) · [Validation partition study](/home/joao/code/preqbmc-qformat/docs/ssv2026/IP_partition_016.md)

## Deployment, external validity and ordinary limitations

### 8. Binary parity and AAOS execution can be mistaken for formal system assurance

**Affected claim.** Transfer of source robustness to the compact build, compiled program or vehicle. There is **incomplete verification evidence** for such a transfer.

**Evidence and status.** All 43 integer logits matched the host reference on 7,830 validation images for the two tested integer binaries. The compact source differs from the certificate-linked reference source. Native execution used no automotive-specific API or HAL. The digital post-resize neighborhood does not specify admissible sensor scenes, hazards or deadlines.

**Action.** Retain v9 15, 17, 44–45. Say “The formal subject is the reference source; the native experiment measures execution and fidelity on this board.” Further research would be needed for binary-level, sensor-level or functional-safety claims. B16, B25–B26. [Native results](../../../output/vim3_runs_20260928/results_vim3.jsonl) · [Board bundle manifest](../../../output/vim3_bundle_20260928/bundle_manifest.json)

### 9. A scalar-loop observation can turn into an unsupported causal explanation

**Affected claim.** Why fixed point was slower and what an optimized runtime would do. This is an **experimental limitation**.

**Evidence and status.** Observed three-pass A73 medians were 21.99/31.67/27.75 ms for float/reference/compact. The disassembly shows six versus ten scalar loop instructions. Compact also beat float on the x86 host. The data provide no controlled instruction, cache, energy, thermal or worst-case timing attribution. The compact build did improve board latency versus the int64 reference. Its board loss is relative to float.

**Action.** Retain the cautious interpretation of v9 22, 30, 44. If challenged, name the comparator and the experiment that would separate mechanisms. No numerical correction to these timing figures. A14, B27, C38. [Native JSONL](../../../output/vim3_runs_20260928/results_vim3.jsonl) · [Inspected loops](../../../output/ssv_camera_ready_20261104/loops.txt)

### 10. Physical RAM, process peak RSS and solver memory are different quantities

**Affected claim.** Reproducibility of the board configuration. This is an **unresolved configuration discrepancy** of lower significance for the source theorem.

**Evidence and status.** Camera-ready Table II lists 2 GB LPDDR4, while the captured board `free` output reports about 3,744 MiB visible. That is incompatible with presenting 2 GB as a confirmed physical capacity for this run. A memory snapshot does not establish the exact physical board SKU. The published 1,856/3,132/1,260 KiB are process RSS in a separate repeated single-image workload; 4.1/8.4 GiB are aggregate solver peaks on the verification host.

**Action.** Spoken clarification if asked; verify the physical SKU before repeating a board-capacity claim. Keep the measured process label on backup 44, the affinity mask CPUs 2–5 on backup 45 and the host memory units separate. C38. [Original board report](../../../output/vim3_runs_20260928/board_vim3.txt) · [Captured workload metrics](../../../output/vim3_runs_20260928/results_vim3.jsonl)

### 11. Scope of novelty and external validity

**Affected claim.** Algorithmic priority, comparative superiority and practical generality. These are **ordinary limitations** once the contribution is scoped to this integration.

**Evidence and status.** QNNVerifier already analyzes finite-word-length neural implementations; CROWN, DeepPoly, proof-producing neural verification and certified checkers predate or independently address parts of the workflow. CEG4N, Quadapter, QEBVerif and quantized MILP answer related but distinguishable questions. One CNN, radius, sample and native board cannot identify a best method or deployment-wide success rate.

**Action.** V9 slide 6's integration framing is defensible. Use backups 36, 46. Present the exporter, source-linked conditional proof, measured failure decomposition and native characterization. Comparative rankings require matched experiments. A15, B20, C35–C36. [Primary literature and comparison guide](SSV_Advanced_Scientific_Defense.md#prior-work-an-examiner-may-bring-up)

# SSV mock examination

Rehearse each exchange with a colleague. Ask the next question even when the first answer sounds polished. The goal is to see whether the speaker can identify exactly which premise carries the conclusion.

## 1. Professor of formal verification — The missing proof step

**Professor.** You say the network was certified. I see thousands of green labels on auxiliary programs. Which one says my particular input must be classified correctly?

**Presenter.** No single label says that. Fix your input inside the certified byte region. The encoder admits it. The checked inequalities constrain that same execution through the layers. If their sources, dependencies and all 42 clamped comparisons are correctly linked, the target wins. The collector that performs those links is trusted.

**Professor.** I opened the terminal C harness. One coefficient-link assertion says `assert(1)`. How could the solver catch a wrong connection?

**Presenter.** It could not catch that error from a literal one. Python had already compared the coefficient arrays. A different assertion in that file recomputes the ceiling that gives 584. One line records trust in an earlier comparison; the other checks arithmetic. I would not present those lines as equivalent evidence.

**Professor.** Worse, your original emitter skipped columns. Would you have accepted an incomplete proof?

**Presenter.** The original completeness check did miss necessary identities. In test 06267, column 302 of the weakest margin received two nonzero products that cancelled. Python had the number zero, but the original C did not ask ESBMC to reconstruct that cancellation. That is a demonstrated gap in the original solver evidence.

**Professor.** Why should I accept the repair when the same team wrote it?

**Presenter.** You can inspect the independent enumeration of expected support, the preserved original files, the separate supplementary C and the recorded checks. For the two test exports the supplement covered 448 and 535 touched columns. P1 also rejected mutations involving wrong neuron sides and missing roots. The claim today uses that dated evidence. Trust in semantic translation and Python linkage remains. A separately implemented semantic checker would give stronger assurance.

**Professor.** Then what wording would you use in the conclusion?

**Presenter.** One primary region and a second after the disclosed rerun have conditional reference-C robustness evidence. The complete evidence for those saved certificates includes a post-submission zero-column supplement. I would keep both the original yield and the provenance of the repair visible.

**What was being tested.** Whether you distinguish a true SMT formula, a correct encoding and a complete proof. An adequate answer names the false-acceptance mechanism and the remaining trust, even after all added checks passed. Retrieve v9 37, 39–40; HB 29–30, 37–43. [Actual zero-column C](../../../output/p2_reaudit_20261030/test_06267/l4_supplement/harnesses/zero_00032.c)

## 2. Professor of neural verification — Exact arithmetic, loose bounds

**Professor.** You call this exact integer CROWN. Why did 54 regions fail at the finder if the arithmetic is exact?

**Presenter.** The exact quantity is the value of our chosen integer lower expression. Its relation to the true margin is one-sided. It can be loose because a ReLU line covers unreachable values or several rounding errors are charged at their individual worst signs. A negative lower bound leaves the true minimum unknown.

**Professor.** Give me a calculation where preserving a dependency matters.

**Presenter.** Take two stride-one windows with kernel [1,2]. Their outputs are x₀+2x₁ and x₁+2x₂. In four plus the first minus twice the second, the coefficient on x₁ is two minus two. The minimum over unit input intervals is zero. Independent output intervals give minus two by letting the shared coordinate take incompatible values.

**Professor.** That is just linear algebra. Where is it in the deployed integer model?

**Presenter.** At L2 input coordinate 3,525, one real margin has 19 contributing products from one window and eight from another. Their subtotals give minus 742,331. Floor division by 256 gives minus 2,900 and remainder 69. The actual C chunk checks all three values. The remainder needs a valid lower side, and inference rounding still contributes to the intercept.

**Professor.** Why didn't you solve those 54 with optimized slopes or branching?

**Presenter.** We did not run a matched test of those methods. A better search could propose integer slopes. A branch proof would also have to cover each child under the deployed semantics. In a later validation diagnostic the two child bounds were minus 644 and minus 646; the worse child still fell short. That tells us about one attempted split, not 54 test cases.

**What was being tested.** Whether you can distinguish algebraic exactness, abstraction loss and experimental evidence. Do the transpose and the negative floor yourself. Retrieve v9 28, 32, 38, 41; HB 18–23, 30–31, 58. [Stored 27-term column](../technical_handbook_ssv/v2/evidence/test_06267_trace.json)

## 3. Professor of SMT and BMC — What work did the solver do?

**Professor.** Why should I view fifty thousand solver invocations as scientific assurance when a calculator could check many of the lines?

**Presenter.** A calculator can replay a ground product. I would consider an independently implemented exact checker for those chunks. The same workflow also checks symbolic arithmetic and instance-specific implications. We measured this workflow and its high cost. We have no evidence that process-per-chunk SMT is the best implementation.

**Professor.** Name a harness for which substituting the two endpoint numbers would miss the program's actual question.

**Presenter.** In 06267 s1, coordinate 10, the emitted code chooses a nondeterministic signed-16 z. It asks whether any z from −311 through 509 violates the signed ReLU bound. The proof of piecewise linearity explains why three breakpoints suffice mathematically. The emitted assertion actually ranges over all admitted z.

**Professor.** How did a bounded tool verify an arbitrary accumulator?

**Presenter.** The shared rounding harness chooses a signed 64-bit value, widens it, computes the actual helper at divisor 256 and checks its error in wide arithmetic. The finite type supplies the domain. Failure would require a value with error outside plus or minus 128. For programs with loops I also need sufficient unwinding. The deployed rows must be shown to stay inside the lemma's domain.

**Professor.** Did enabling overflow checks on every call establish that last statement?

**Presenter.** No. Static all-row magnitude envelopes support it. The maximum reported is 33,948,696,576. Selected pilot lemmas and chunks had overflow-enabled checks and selected native samples ran under a sanitizer. Those records strengthen specific pieces, while exhaustive independent overflow verification is still open.

**Professor.** Which call would you eliminate first?

**Presenter.** I would benchmark exact streaming replay of the ground columns, with support derived independently, while retaining symbolic scalar and activation checks. I would compare on identical certificates and require the same coverage and recorded failures. I cannot quote a speedup for that proposed design.

**What was being tested.** Identify a free variable and its domain before using the word “symbolic.” Distinguish a proposed cheaper architecture from a measured result. Retrieve v9 28, 31, 39, 47; HB 24, 29, 34–35, 43. [L4 shared lemmas](../../../output/crown_chain_v2_test_20260925/005/check_l4/harnesses/shared_lemmas/)

## 4. Professor of embedded systems — An unfavorable performance result

**Professor.** You used 128-bit MACs for a 16-bit format and integer inference lost. Did you benchmark an unnecessarily slow design?

**Presenter.** We benchmarked the generated reference and compact builds. The static MAC envelope fits signed 64 bits, so a narrower implementation is a credible comparison. It would need its intermediate arithmetic and source correspondence checked. We did not measure that variant and cannot quantify how much the reference design cost.

**Professor.** You have disassembly. Why can't you say exactly what caused the latency gap?

**Presenter.** The inspected float loop has six scalar instructions and the integer loop ten, including high-half multiplication and carry. Instruction counts do not give cycles, memory stalls, scheduling or clock frequency. They give a plausible mechanism. No controlled ablation isolates it.

**Professor.** Compact int16 did improve the board result, didn't it?

**Presenter.** Yes, relative to int64. Its board median was 27.75 ms versus 31.67. Float was faster at 21.99 ms. On the host compact beat float, 1.99 versus 2.38 ms. It is important to name the comparator and platform before saying “improved.”

**Professor.** Why not deploy the compact build and inherit the proof from those matching outputs?

**Presenter.** On 7,830 validation images both integer builds matched all 43 host logits. I would report that when selecting what to investigate. To transfer the proof I would also need coverage of every admitted input and correspondence of storage, arithmetic and generated code, and a binary-level argument if the claim reaches the executable.

**What was being tested.** Whether you recognize a defensible alternative design and can state what evidence would settle its value. Keep native measurements separate from a causal mechanism or proof transfer. Retrieve v9 30, 44–45, 47; HB 35, 43, 54. [Board records](../../../output/vim3_runs_20260928/results_vim3.jsonl) · [Assembly](../../../output/ssv_camera_ready_20261104/loops.txt)

## 5. Professor of experimental methodology and automotive safety — A useful denominator

**Professor.** Two of eighty after changing resources, radius one, one board. What inference about automotive safety is left?

**Presenter.** We can establish a conditional local property of a particular C classifier on named byte regions and describe its native behavior on this board. This gives implementation evidence and a measure of how rarely our procedure completed. We have no vehicle-level hazard or safety result.

**Professor.** Why give the second certificate equal prominence if it required an extra try?

**Presenter.** I give the primary 1/80 first. The second figure is the same sample after the disclosed resource rerun, 2/80. All 17 original checker aborts have updated attempt records. Only 04083 completed. Extra resource opportunity changes measured completion even with the same formulas and per-call limits.

**Professor.** Does your 95% interval tell an engineer how likely a random sign is to be robust?

**Presenter.** It describes uncertainty in measured certification yield for this sample and procedure. It cannot classify the 54 failed screens or 16 remaining resource aborts as genuinely robust or non-robust. It is also not a probability that an individual certificate is sound.

**Professor.** What change to the input is the theorem really about? Would a physical sign shift qualify?

**Presenter.** Each coordinate of the already resized RGB byte tensor may change by at most one simultaneously, clipped to the byte range. A physical shift can change an edge by far more than one. We would need a model of sensing and resizing plus a corresponding domain proof before treating that shift as covered.

**Professor.** Could your board medians at least justify a real-time safety deadline?

**Presenter.** No. We measured a distribution of native execution times for a prescribed workload. There is no worst-case scheduling analysis or deadline argument. AAOS gives the execution setting, and the benchmark uses no automotive API or HAL. Neither fact supplies end-to-end system safety.

**What was being tested.** Do not let a valid criticism of external validity erase the two source-level results, or let those results expand into unmeasured safety claims. Retrieve v9 34–35, 41–45; HB 41, 50–54. [Primary results](../../../output/crown_chain_v2_test_20260925/results_preregistered_primary.json) · [Disclosed rerun](../../../output/crown_chain_v2_test_20260925/results.json)

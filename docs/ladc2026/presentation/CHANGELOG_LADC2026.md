# LADC 2026 talk: changelog

## final (2026-11-22), from v1

The design and all v1 results, diagrams, tables and backup slides are unchanged except as listed. The paper was not modified. v1 is archived in `versions/v1_20261122/`.

**Scientific scope**
- **Slide 12 (RQ1).** Removed the "1 / 10" panel that sat next to "26 / 26". The right panel is now "What the 26 proofs cover": proved for every integer input in the encoded box A_in^[1] = q(B_ε(x)); not proved that the box contains the encoding of every real-valued input. One line points to the earlier 1/10 result in backup.
- **1/10 provenance.** It comes from the earlier MNIST sample-3 campaign (MNIST 10 and 10×10, five radii each; 1 certified, 9 inconclusive, 0 refuted), run with an earlier pipeline revision, not from the 26-region cohort. The sources are the earlier manuscript draft and the results-revision reviewer map. Its raw run reports are not on the external disk. **New backup slide 18** shows this.
- **Input encoding.** The exported C (`qnn_forward_fixed(const int64_t* input, …)`) takes integer-encoded inputs; the quantizer runs in the Python pipeline. The slides therefore do **not** say that input quantization is modelled in C. They say the C consumes integer-encoded inputs and that input-encoding coverage needs separate validation (slide 12, speaker notes, Q&A 7).
- **Conclusions (slide 16).** "26/26 regions over the encoded integer input box"; the last bullet now reads "Robustness for every real-valued input also needs a validated input encoding; not yet shown". The narration changed to match.
- **Speaker notes.** Slide 7 now ends with "reported as verified, over the encoded input box". Slide 12 notes were rewritten. No note equates encoded-domain verification with real-input robustness.
- **Slide 4.** The equation heading now reads "Target property: …", so Eq. 4 is the goal, not the achieved result.
- **Slide 13 (RQ2).** The footer has two labelled lines: "Per query (charts)" and "Whole pipeline (Table 4)" (209.2 s → 100.8 s, calls 14 → 22). All block-size numbers are unchanged.

**Layout and compatibility**
- **Slide 6.** The contributions are a real auto-numbered list with a hanging indent.
- **Angle brackets.** ONLYOFFICE garbled ⟨ ⟩ in Arial text. They were replaced on slide 3 ("I = 1 integer bit, F = 2 fractional bits") and in the slide 8 headings.
- **Rendering.** Checked in LibreOffice and in ONLYOFFICE's conversion engine (x2t). In both, the UFAM logo (the only image in the file), the Cambria Math equations, the native charts and the automatic slide-number fields render correctly. `validate.py` passes.

**Wording**
- **Title narration.** Changed "The question behind it is easy to state" to "Our question: …". No other generic phrasing was found.
- **Q&A.** Answers 7 and 8 were updated. The review document was updated: P2 adds the integer-input finding, and P3 is marked resolved for the talk.

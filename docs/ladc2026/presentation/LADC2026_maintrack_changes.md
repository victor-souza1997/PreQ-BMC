# LADC 2026 main-track deck (v2): changes from v1

Files: `LADC2026_PreQ-BMC_UFAM_maintrack.pptx` / `.pdf` (v2). v1 (the 17-slide `final` deck and its documents) is in `versions/v1/`, and a copy of v2 is in `versions/v2/`. The earlier draft that was called v1 before is now `versions/v0_20261122/`. The paper was not modified.

Slot: 20 min talk + 5 min questions. The deck has **19 main slides** (v1: 17) and 14 backup slides including references. Planned narration is **980 s, about 16.3 min**; the per-slide word counts give about 15.4 min at 138 words per minute. That leaves 3–4 minutes for transitions and pauses.

## Slides added
- **Slide 6, "3. Related work and positioning" (new).**
  - Two columns: *Inherited from Quadapter* (DeepPoly forward abstraction, MILP backward preimages, layer-wise preimage-guided format search) and *Added in PreQ-BMC* (generated C harnesses with the deployed integer arithmetic, ESBMC checking every certifying obligation, layer contracts with inclusion and output-margin proofs, block-wise decomposition).
  - Below them, four one-line statements of the guarantee each tool proves (QNNVerifier, CEG4N, Quadapter, PreQ-BMC). There is no dense table; the full Table 1 stays in backup.
- **Slide 17, "6. Verification scope and trusted assumptions" (new).**
  - *Established for all 26 regions*: hidden-layer contracts, composition, the output margin over the encoded input box, all ESBMC-checked on generated C.
  - *Not yet established*: input-encoding coverage for real-valued inputs, scalability beyond small FC ReLU networks, compiled-binary/compiler/hardware correctness, an end-to-end guarantee for a deployed system.
  - A footer line lists what is trusted (ESBMC and Z3, the harness generator, `__int128` representability) and states that DeepPoly and MILP only propose.

## Slides moved, split or merged
- **v1 slide 6 ("Research question and contributions") was split.**
  - The inherited/added material and the closest-work table moved to the new slide 6.
  - Slide 7 is now "Research questions and contributions": the research question, RQ1–RQ3 (paper Sec. 4.9) and the four contributions as a numbered list.
- **Agenda.** Now 7 items ("Related work and contributions" added). Section numbers in the titles shifted to match: Methodology 4, Setup 5, Results 6, Conclusions 7.
- **Slide 13 (RQ1).** The bullet repeating the input-encoding point was removed, because slide 17 now covers it. The pointer line to the earlier 1/10 result was removed from the slide and from the main narration. A new bullet says every counted obligation is an ESBMC result on generated C.
- **Earlier 1/10 deployed-transfer result.** It stays in backup only (slide 20, unchanged), reachable through the slide 13 "If asked" note.
- **Slide 18, conclusions.** Restructured into three columns: 3 numbered key takeaways, 3 limitations and 4 future-work items. The text is larger (13 pt). Encoded-domain wording is kept throughout.

## SBC logo
- Added once on the **title slide** (bottom right, 0.75 in tall) and once on the **closing slide** (bottom right). The asset is `assets/sbc_logo.png`, cropped from `sbc - logo.png`.
- **Not added to the footer.** The source image is only 300×387 px: that is sharp at 0.75 in, but a footer mark would repeat a second logo on every slide next to the UFAM logo. The UFAM coat of arms stays at the top right of content slides.

## How the proof boundary was clarified
- Slide 13 says what the 26 proofs cover (the encoded box) and what they do not (real-valued input coverage).
- Slide 17 gives the full boundary: established, not yet established, and trusted.
- The narration on slides 8, 9, 13, 17 and 18 uses "over the encoded input box" and never equates it with robustness for every real input.
- Slide 18's takeaway 1 reads "26/26 regions over the encoded input box"; limitation 1 reads "Encoded input box only; real-input coverage not validated".
- The fact that the generated C takes integer-encoded inputs (`qnn_forward_fixed(const int64_t* input, …)`) is in the slide 17 notes.

## Pacing for the main track
- Two new slides: 60 s and 70 s.
- Slightly longer narration where the 15-minute version was compressed:
  - workflow 65 → 75 s;
  - semantics, synthesis and blocks 55 → 60 s each;
  - block size 55 → 65 s;
  - accuracy 45 → 50 s;
  - conclusions 40 → 55 s;
  - motivation, the two background slides, setup and comparison +5 s each.
- Each lengthened narration adds one concrete sentence:
  - failure paths never become refutations;
  - the `__int128` range assumption;
  - block size bounds outputs per query, not fan-in;
  - what the block-size data support;
  - packing at the selected widths would be a different C artifact.

## Checks done
- `validate.py` passes.
- Rendered with LibreOffice and with ONLYOFFICE's converter (x2t); all 33 slides inspected. 31 automatic slide-number fields; numbering is sequential 1–33, and the title and closing slides carry none.
- The file contains only two images: the UFAM and SBC logos.
- No Sidia or Samsung logos or branding. The only remaining text mention is author affiliation 2 on the title slide ("Sidia Institute of Science and Technology"), which the paper lists for two authors. It is kept for bibliographic accuracy. To remove it, change one line in `s_title` in `build/build_deck.py`.
- No new numbers were introduced. The new slides restate paper claims (Secs. 4.9, 5.3, 6) and records already used in v1.

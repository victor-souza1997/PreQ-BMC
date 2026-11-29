# Assertion–Evidence review — SBESC 2026 SSV talk (v7 → v8_AE)

**Inputs used**
- **Starting deck:** `SBESC2026_SSV_PreQ-BMC_v7.pptx`, the user-edited deck, sha256 `61b0cecc…`. It is unchanged.
- **Paper:** the camera-ready (10) is the authoritative source. The submitted version (2) is used only for comparison, as in v6.
- **Style reference:** `LADC2026_PreQ-BMC_UFAM_v4_AE.pptx`, read through a repaired temporary copy. Its structure and notes conventions were used, but none of its content.
- **Records:** all v8 numbers were verified earlier against the raw records. The external disk returned I/O errors during this session, so no new record was read.

## 1. Narrative audit of v7

The target story is: automotive AI → fixed-point inference → local robustness → formal verification → limits of intervals → CROWN → ESBMC → compositional checking → results → deployment → limitations.

| Step | v7 coverage | Finding |
|---|---|---|
| Automotive AI, fixed-point inference | Slides 3 and 4 | Good. Slide 4's tie example is correct (77.056 → 77, 76.672 → 77) and was kept unchanged. |
| Local robustness, formal verification | Slide 5 | Good. Kept; the title was rewritten as an assertion. |
| **Limits of intervals** | **Missing from the main talk.** Only backup 23 covered it. | This is the main gap. The audience reaches slide 10 ("42 margins FAILED") without having seen why boxes fail. |
| CROWN and ESBMC | Slide 6 put four definitions next to a seven-step flow | Too dense. It says what each tool is, not why both are needed. SMT outcomes were not explained. |
| Compositional checking | Slide 9 (semantics), slide 10 (boxes → chains), slide 11 (trust) | Slide 9 repeats the property from slide 5 and the arithmetic from slide 4, so it is redundant in the main talk. |
| Results | Slide 13 (RQ1), slide 14 (dense table), slides 15 and 16 | Slide 14 is a 10.5-pt, 9-row table, too dense to read while listening. |
| Limitations, conclusions | Slides 17 and 18 | Good. Slide 18's future-work content (the user's own edit) was kept. |
| Agenda | Slide 2 | Generic headings, and the **speaker notes came from the GCCE energy/NPU talk**. |

## 2. Slide-by-slide plan (v7 → v8)

| v7 | Existing title | Main message | Evidence | Problem | Action (v8) | Justification | Time |
|---|---|---|---|---|---|---|---|
| 1 | Title | Who and what | — | Notes not in assertion format | Notes rewritten | — | 20 s |
| 2 | Agenda | Talk structure | List | Generic items; GCCE notes | **8 new items; new notes** | Matches the actual sequence | 15 s |
| 3 | 1. Introduction… | Quantized perception on vehicle hardware | Real image 06267 | Section title, not an assertion | AE title + section label | — | 30 s |
| 4 | 1. Problem… | A margin can vanish in fixed-point C | Worked tie | Section title | AE title; equation notation added to the notes | Example verified and unchanged | 50 s |
| 5 | 2. Background: formal verification… | A proof covers every input of the region | Region on the same image | Section title | AE title; equation notation added to the notes | — | 40 s |
| — | *(new)* | **Independent interval bounds lose relationships between neurons** | Toy network; [−8, 7] vs [−2, 1] number line | — | **New slide 6** (adapted from backup 23) | The highest-priority gap | 45 s |
| 6 | 2. Background: CROWN, BMC, SMT, ESBMC | Tool roles | Definitions + flow | Dense; no SMT outcomes | **Replaced** by new slide 7 (ESBMC/SMT) and new slide 8 (CROWN → ESBMC pipeline); original kept as **backup 26** | Roles are now explained through why each is needed | 45 + 45 s |
| 7 | 3. Objectives and contributions | What is new | Three contributions | Section title | AE title | — | 35 s |
| 8 | 4. Methodology: two paths | Proofs vs measurements | Paper Fig. 1 | Section title | AE title | Diagram unchanged (paper figure) | 40 s |
| 9 | 4. Methodology: what the C computes | Neuron arithmetic and property | Pipeline + equations | Redundant with slides 4 and 5 | **Moved to backup 27** | Saves 50 s for the new background | — |
| 10 | 4. Methodology: boxes, then chains | Boxes fail; chains succeed | 589/589; 42 FAILED; 42 VERIFIED | Section title | AE title; notes link to slide 6 and lead into the results | Main bridge to the results | 55 s |
| 11 | 4. Methodology: proved / trusted / outside | Trust boundary | Three columns | Section title | AE title | User edit ("SMT Solvers") kept | 40 s |
| 12 | 5. Experimental setup | Pre-registered protocol | Four groups | Section title | AE title | — | 35 s |
| 13 | 6. Results (RQ1) | 1/80 then 2/80 | Stacked bars | — | AE title | Both denominators kept | 60 s |
| 14 | 6. Results (RQ2) table | Cost | 9-row table | Too dense | **New concise slide 15** (two columns + bar chart); table kept as **backup 28** | Same numbers, readable | 50 s |
| 15 | 6. Results (RQ3–RQ4) | Board results | Fig. 2 as three panels | Section title | AE title "The certified int64 build was 1.44× slower than float32" | The negative result stays visible | 55 s |
| 16 | Investigating the ARM latency gap | No NEON; longer loops | objdump excerpts | — | AE title; trimmed to 30 s | The user's slide is kept in the main talk | 30 s |
| 17 | 7. Limitations | Local, conditional, costly | Lists | Section title | AE title | — | 35 s |
| 18 | 8. Conclusions… | Conclusions | User-edited | — | Number dropped from the title; user content kept; notes keep the user's future-work text | — | 40 s |
| 19–21 | References / Acknowledgment / Thank you | — | — | — | Unchanged (Thank-you notes rewritten) | — | 10 s |
| backups | — | — | — | — | Order: notation glossary (new), ESBMC harness, interval example, tool roles (old 6), semantics (old 9), cost table (old 14), and the rest | — | — |

**Planned main talk:** 22 slides, 12 min 55 s, about 1,245 spoken words (≈ 96 words per planned minute). References and acknowledgment are shown, not read.

## 3. Assertion and evidence per main scientific slide

| v8 | Assertion (title) | Evidence |
|---|---|---|
| 3 | Perception networks run as quantized code on vehicle hardware | Certified test image 06267 |
| 4 | A margin that holds for the real-valued model can vanish in fixed-point C | Worked rounding tie |
| 5 | A proof must cover every input in the region, not a sample of it | Region of the same image; strict-margin property |
| 6 | Independent interval bounds lose relationships between neurons | Toy network and range comparison |
| 7 | ESBMC checks each C obligation as one SMT query | A 4-line harness actually run with ESBMC 7.11; formula; three outcomes |
| 8 | CROWN-style analysis proposes relational bounds that ESBMC checks against the C arithmetic | Pipeline with a dashed / blue / grey legend |
| 9 | Our contribution: check candidate bounds against the generated C, then measure the cost | Contribution list |
| 10 | Proofs cover the C source; the board run gives measurements | Paper Fig. 1 |
| 11 | Boxes could not prove the 42 margins; relational chains did | Stage counts; composition rules |
| 12 | ESBMC proves local obligations; composition is trusted | Trust columns |
| 13 | 80 GTSRB test regions were fixed before any verification run | Setup and protocol |
| 14 | 1/80 regions certified in the primary run, 2/80 after the rerun | Stacked bars, Wilson CIs |
| 15 | Compositional checking reached the full CNN at substantial verification cost | 24/14,123 direct; chain hours per image |
| 16 | The certified int64 build was 1.44× slower than float32 | Paper Fig. 2 (three panels) |
| 17 | No inspected loop uses NEON; the integer loops are longer | objdump excerpts |
| 18 | The guarantee is local, conditional on trusted steps, and costly | Limits and a not-established list |

## 4. Final critical assessment (demanding SSV attendee)

1. **Can an embedded-systems researcher unfamiliar with CROWN see why it is needed?** Yes. Slide 6 shows the failure of intervals on a three-line example. Slide 11 then shows the same failure in the real network (42 FAILED box margins) and its fix.
2. **Is the interval-vs-relational difference visually obvious?** Yes. A grey bar spans [−8, 7], a blue bar spans [−2, 1], and the slide states one concrete impossible combination (z1 = 4 with z2 = −3).
3. **Does the audience understand what ESBMC adds?** Yes. Slide 7 shows a real harness, the formula and the three outcomes. Slide 8 says why CROWN alone is not enough: it is untrusted code, and it reasons over real numbers rather than the C rounding and clamps.
4. **Is the CROWN/ESBMC division accurate?** Yes. CROWN only proposes (dashed); ESBMC checks generated C; composition is grey and trusted. The slide says it is "our exact-integer variant … not the original library". The repository has no auto_LiRPA or α,β-CROWN imports, which confirms this.
5. **Is the composition of local obligations clear?** Mostly. Slide 11 lists rules (3)–(6), with notation in the notes. The layer-chain picture is in backup 30.
6. **Is the trusted base honest?** Yes: slide 12, backup 33 (re-audit) and backup 40 (flags, overflow).
7. **Are 1/80 and 2/80 interpreted correctly?** Yes. Both carry equal weight and Wilson CIs. The rerun is labelled as disclosed, and the 70 cases are "unresolved, not non-robust".
8. **Are inconclusive outcomes distinguished from counterexamples?** Yes, on slides 7, 11 and 14. "No concrete counterexample; no falsification search was run" is on slide 14.
9. **Are performance limits transparent?** Yes. The title of slide 16 is the negative result. Slide 17 says the cause is plausible, not measured.
10. **Does it explain why this matters for automotive Edge AI without claiming full safety?** Yes. Slides 3–4 give the motivation; slide 18 and backup 38 list what is not established (binary, AAOS, functional safety, WCET, sensor faults).
11. **Does the progression feel natural?** Better than v7. Each background slide answers the question the previous one raises: why not intervals → how is C checked → how do they fit together.
12. **Are the new slides useful?** Slide 6 yes (essential for slide 11). Slide 7 yes. Slide 8 overlaps partly with slide 12 (trust); it could be cut if time is short, because slide 12 carries the trust message.
13. **Overly dense slides?** Slide 11 (three stage boxes plus four rules) remains the densest. Slide 15's chart is small.
14. **Can it be delivered in the official time?** The plan is 12:55. **The official SSV speaking time could not be confirmed** (not in the repository; no fetchable source found). If the slot is 15 min including Q&A, cut slides 8 and 17 (≈75 s) and speak about 11:40.
15. **Does it look like a real conference talk?** Yes. Assertion titles, small grey section labels, the paper's own figures, native charts and plain tables. The agenda keeps the user's green, italic-serif styling, which clashes with the blue/purple palette (see the changelog, unresolved items).

**Recommendation:** present v8_AE. It keeps every v7 edit and all corrected numbers. It adds the missing step (intervals → relations), and replaces the densest v7 slides (6 and 14) with readable versions. The originals stay in backup.

"""v9 final (part 2): results, consistency fixes, real certificate backup; built from v9_draft.

    python build/build_v9_draft.py && python build/build_v9.py      # from presentation_sbesc2026/
"""
from __future__ import annotations

import re
from pathlib import Path

from pptx import Presentation
from pptx.util import Pt

import deck_lib as L
from deck_lib import BLUE, GREY, INDIGO, LIGHT, TEXT, WHITE, P
import build_v8_ae as V8
from build_v8_ae import accent_bar, new_slide, note_line, notes, set_title, title_shape
from build_v9_draft import code_panel, drop, find, rewrite_frame

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "SBESC2026_SSV_PreQ-BMC_v9_draft.pptx"
OUT = ROOT / "SBESC2026_SSV_PreQ-BMC_v9.pptx"
NOTES_MD = ROOT / "SPEAKER_NOTES_SSV_V9.md"
MUTED = "5C5C5C"
ORANGE, LORANGE, RED = "ED7D31", "F4B183", "B85450"
FIG_FLOAT, FIG_INT64, FIG_INT16, FIG_P95 = "4C78A8", "E45756", "72B7B2", "F2CF5B"
E = 914400


# ==================================================================== new / rebuilt slides
def s_setup(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Experimental configuration", "Experimental setup")
    rows = [["Partition", "Images", "Used for"],
            ["Training", "31,379", "Training; split from validation by track"],
            ["Validation", "7,830", "Selection; board measurements"],
            ["Test (official)", "12,630", "Accuracy once; 80 regions"]]
    L.table(s, 0.45, 1.05, 5.3, rows, [1.35, 0.85, 3.1], row_h=0.33, size=11, align=["l", "r", "l"],
            bold_cols=(0,))
    L.text(s, 0.45, 2.55, 5.3, 1.55, [
        P("5-layer CNN, 14,123 neurons, 307,211 stored parameter values, global Q7.8", bullet=True),
        P("Test accuracy: float32 91.32%, Q7.8 C 91.35%", bullet=True, space_before=3),
        P("Q3.4 reached 80.75% on validation during model selection, below the 90% gate; Q7.8 was fixed "
          "before any verification", bullet=True, space_before=3)], size=12.5)
    accent_bar(s, 6.0, 1.15, 2.85)
    L.text(s, 6.25, 1.05, 3.4, 2.95, [
        P("Verification campaign", size=13.5, bold=True, color=INDIGO),
        P("80 preregistered test image–radius pairs, ε = 1 raw byte, seed 20260925", size=12),
        P("ESBMC 7.11.0 + Z3; 60 s and 4 GiB per chain call", size=12, space_before=2),
        P("Host: x86-64, 20 GiB RAM, WSL2", size=12, space_before=2),
        P("Deployment", size=13.5, bold=True, color=INDIGO, space_before=7),
        P("Khadas VIM3 (Amlogic A311D), Cortex-A73, Android Automotive OS", size=12),
        P("GCC 13.3, -O2, static; one thread", size=12, space_before=2)])
    dims = [("Certification coverage", "RQ1"), ("Verification cost", "RQ2"), ("On-target execution", "RQ3"),
            ("Numerical fidelity", "RQ4")]
    for i, (a, b) in enumerate(dims):
        x = 0.45 + i * 2.3
        L.shape(s, x, 4.25, 2.15, 0.6, fill=WHITE, line=INDIGO, radius=0.05,
                paras=[P(a, bold=True, size=12, color=INDIGO), P(b, size=10.5, color=MUTED)], margin=0.05)
    notes(s, dict(
        time=40, assertion="The setup: one CNN, 80 preregistered test regions, one host and one board.",
        evidence="Data partitions, model and accuracy; verification campaign; deployment; four evaluation dimensions.",
        say=("Training and validation images are split by physical sign track, so no sign appears in both; the "
             "official test set is kept apart. The CNN has 14,123 neurons and runs in a global Q7.8 format. "
             "During model selection, on validation data, an 8-bit Q3.4 version reached only 80.75 percent, below "
             "our 90 percent gate, so we fixed Q7.8 before any verification. We then fixed 80 test images, the "
             "radius and all rules in a protocol. We report four things: certification coverage, verification "
             "cost, on-target execution, and numerical fidelity."),
        remember="Q7.8 was chosen by accuracy, before verification; the 80 regions were fixed in advance.",
        deeper=("Paper §IV-B and Table II. The paper's Table II says '20 GB RAM'; the WSL2 limit was configured as "
                "memory=20GB, which WSL interprets as 20 GiB (MemTotal 19.5 GiB visible). Board build: AOSP Baklava "
                "(Android 16 pre-release), userdebug.")))
    return s


def restyle_rq1(slide):
    from pptx.chart.chart import Chart  # noqa: F401
    gf = next(sh for sh in slide.shapes if sh.has_chart)
    ser = gf.chart.plots[0].series
    cols = [(BLUE, WHITE), (ORANGE, WHITE), (LORANGE, TEXT), (RED, WHITE)]
    for sr, (fill, lab) in zip(ser, cols):
        sr.format.fill.solid()
        sr.format.fill.fore_color.rgb = L.rgb(fill)
        sr.data_labels.font.color.rgb = L.rgb(lab)
    # right-hand panel
    for sh in list(slide.shapes):
        if sh.has_text_frame and sh.text_frame.text.startswith("1 / 80"):
            sh._element.getparent().remove(sh._element)
    L.text(slide, 6.75, 0.98, 2.9, 3.4, [
        P("1 / 80", size=24, bold=True, color=INDIGO),
        P("primary: 1.25%, 95% CI [0.2, 6.7]", size=11),
        P("2 / 80", size=24, bold=True, color=BLUE, space_before=5),
        P("after disclosed rerun: 2.5%, CI [0.7, 8.7]", size=11),
        P("Finder inconclusive (54)", size=12, bold=True, color=ORANGE, space_before=8),
        P("candidate margin bound not strong enough", size=10.5),
        P("Checker inconclusive (17 → 16)", size=12, bold=True, color=ORANGE, space_before=4),
        P("positive candidate; checking stopped by host memory", size=10.5),
        P("Misclassified at centre (8)", size=12, bold=True, color=RED, space_before=4),
        P("property already fails at x; refuted: 0", size=10.5)])
    for sh in slide.shapes:
        if sh.has_text_frame and sh.text_frame.text.startswith("Unresolved = unknown"):
            rewrite_frame(sh, [P("70 inconclusive ≠ 70 non-robust. No falsification search was run.")], 12.5)
    notes(slide, dict(
        time=60, assertion="1/80 regions certified in the preregistered run, 2/80 after the disclosed rerun.",
        evidence="Stacked bars for both runs (denominator 80), Wilson intervals, and the outcome categories.",
        say=("All 80 regions stay in the denominator. In the preregistered run, one region was certified. Some "
             "checks had been stopped by the host memory guard; we resumed them with the same certificates and "
             "limits but fewer parallel jobs, and one more completed: 2 of 80. There are two kinds of inconclusive "
             "outcome. Finder inconclusive: the CROWN-style finder could not produce a strong enough margin bound; "
             "54 regions. Checker inconclusive: the bounds were positive, but checking did not finish within the "
             "resources; 16 after the rerun. An inconclusive result does not show that the region is non-robust. "
             "Eight images are already misclassified at the centre."),
        remember="Inconclusive is not non-robust; the limits were bound precision and checking resources.",
        deeper=("Paper Table III. Refuted (solver-found counterexample) category: 0 in both runs. Among the 72 "
                "correctly classified pairs: 1/72 and 2/72. Finder ceiling: 18/80 = 22.5%. We did not run a "
                "falsification search, so we do not claim that no adversarial example exists.")))


def s_cost(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Decomposition reached the full CNN at substantial checking cost", "Verification cost")
    accent_bar(s, 0.5, 1.15, 2.95)
    L.text(s, 0.75, 1.05, 4.0, 3.2, [
        P("Direct ESBMC on one C query", size=14, bold=True, color=INDIGO),
        P("compact C, validation image, interval property", size=11, color=MUTED),
        P("24 layer-0 outputs", size=22, bold=True, color=BLUE, space_before=6),
        P("verified with 12 free input bytes", size=12.5),
        P("48 outputs: out of memory", size=12.5, bullet=True, space_before=6),
        P("whole network: timeout at 600 s", size=12.5, bullet=True, space_before=2)])
    L.text(s, 5.05, 1.05, 4.55, 0.6, [P("Composed proof, per certified test image", size=14, bold=True,
                                       color=INDIGO), P("int64 reference C, robustness property", size=11,
                                                        color=MUTED)])
    L.bar_chart(s, 4.95, 1.65, 4.65, 1.75, ["04083", "06267"], [("h", [20.5, 11.8])], [BLUE],
                number_format='0.0" h"', axis_max=24, major_unit=8, gap=60,
                title="Summed ESBMC time, chain stage (h)", size=10.5, horizontal=True)
    rows = [["Image", "Chain calls", "Summed time", "Peak RSS*"],
            ["06267", "48,871", "42,541 s", "4.1 GiB"], ["04083", "50,851", "73,714 s", "8.4 GiB"]]
    L.table(s, 5.05, 3.42, 4.5, rows, [0.9, 1.15, 1.25, 1.2], row_h=0.27, size=10.5, align=["l", "r", "r", "r"])
    note_line(s, 4.38, "Summed over calls: not wall-clock and not CPU time. *RSS aggregated over concurrent jobs; "
                       "per-call limit 4 GiB. Box stage (06267): 589/589 blocks, 689 calls, 2,002 s. Different C "
                       "file, image, solver and property on the two sides: not a controlled comparison.", size=10.5,
              h=0.65)
    notes(s, dict(
        time=50, assertion="Decomposition reached the full CNN for the reported cases, at a substantial checking cost.",
        evidence="Left: where one direct ESBMC query stopped. Right: summed chain-stage time and calls per image.",
        say=("On the left, ESBMC applied directly to one C file, with a simpler interval property: 24 first-layer "
             "outputs were verified; 48 ran out of memory; the whole network timed out. On the right, the composed "
             "proof for the two certified images: about 49 and 51 thousand chain checks and 12 to 20 hours of "
             "ESBMC time summed over calls. These are not wall-clock times, and the memory values add up all "
             "parallel jobs. The two sides differ in file, image, solver and property, so this is not a speed "
             "comparison. What it shows is that decomposition reached the whole network, at a high cost."),
        remember="Complete-network certificates were possible, but each cost about 50 thousand checks.",
        deeper=("Paper Table IV. 11.8 h = 42,541 s, 20.5 h = 73,714 s. 04083 partly ran at 12 jobs. Observed cost "
                "177–188 µs per exported multiply term above ≈4k terms per harness; layer 2 took 56–58% of chain "
                "time. Full table in backup.")))
    return s


def s_board(prs, tpl, rows):
    s = new_slide(prs, tpl)
    set_title(s, "On the Cortex-A73, both integer implementations were slower than float32",
              "On-target execution", size=18, two_lines=True)
    cats = ["Float32", "Int64", "Int16"]
    colors = [FIG_FLOAT, FIG_INT64, FIG_INT16]
    w, x0, gap = 2.98, 0.32, 0.08
    L.bar_chart(s, x0, 1.1, w, 2.45, cats, [("Accuracy (%)", [float(r["val_accuracy"].rstrip("%")) for r in rows])],
                [FIG_FLOAT], number_format='0.00"%"', axis_format="0.0", point_colors=colors, axis_min=89.5,
                axis_max=90.7, major_unit=0.5, gap=45, title="(a) Validation accuracy (%)", size=10)
    L.bar_chart(s, x0 + w + gap, 1.1, w, 2.45, cats,
                [("Median", [float(r["latency_median_ms"]) for r in rows]),
                 ("P95", [float(r["latency_p95_ms"]) for r in rows])],
                [FIG_FLOAT, FIG_P95], number_format="0.00", axis_format="0", axis_max=40, major_unit=10, gap=60,
                legend=True, legend_pos="top", patterns=[None, "wdUpDiag"],
                title="(b) Single-pass latency (ms)", size=10, label_size=7)
    L.bar_chart(s, x0 + 2 * (w + gap), 1.1, w, 2.45, cats, [("Peak RSS (KiB)", [int(r["rss_kib"]) for r in rows])],
                [FIG_FLOAT], number_format="#,##0", point_colors=colors, axis_max=3600, major_unit=1000, gap=45,
                title="(c) Peak resident memory (KiB)", size=10)
    note_line(s, 3.57, "Int64: certificate-linked reference; int16: compact (not certified). (a) Axis starts at 89.5%: 7,075 / 7,066 / 7,066 of 7,830 correct. (b) One pass over 7,830 "
                       "images, encode + forward, one thread. (c) Separate run, one image × 1,000.", size=10, h=0.4)
    accent_bar(s, 0.5, 4.05, 0.95)
    L.text(s, 0.75, 3.97, 8.85, 1.1, [
        P("Three-pass medians: 21.99 / 31.67 / 27.75 ms (float32 / int64 / int16). Only the compact int16 "
          "build reduced memory.", bullet=True),
        P("Both integer builds reproduced all 43 host logits on 7,830 validation images (max error 0): empirical "
          "fidelity, not formal binary equivalence.", bullet=True, space_before=3)], size=12.5)
    notes(s, dict(
        time=50, assertion="On the Cortex-A73, both integer implementations were slower than float32.",
        evidence="Paper Fig. 2: accuracy, single-pass latency (median and p95) and peak RSS for three builds.",
        say=("We ran three builds on the board: float32, the certificate-linked int64 reference, and a compact "
             "int16 build with the same arithmetic. Accuracy is almost the same, nine images apart. Both integer "
             "builds were slower: in three passes, 31.67 and 27.75 milliseconds against 21.99 for float32. Only "
             "the compact build used less memory than float32. Both integer builds gave exactly the host scores "
             "for all 7,830 images. That is measured fidelity, not a proof that the binary is equivalent."),
        remember="Bit-exact outputs on the board, but no latency gain; only int16 saves memory.",
        deeper=("Single-pass medians in the chart: 21.99 / 31.68 / 27.94 ms (paper ratios 1.44× and 1.27×). "
                "Three-pass ratios: 1.44× and 1.26×. The compact int16 file is not covered by the certificate. "
                "Energy, temperature, frequency and CPU utilisation were not measured.")))
    return s


def s_latency(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Interpretation of Cortex-A73 latency", "On-target execution")
    for i, (h, items, col) in enumerate([
            ("Float32", ["6 scalar instructions per weight in the inspected MAC loop",
                         "Floating-point multiply and add (fmul, fadd)"], FIG_FLOAT),
            ("Fixed-point (int16 and int64)", ["10 scalar instructions per weight in the inspected MAC loop",
                                               "Signed 128-bit accumulation: mul + smulh, adds + adc"], FIG_INT64)]):
        x = 0.5 + i * 4.6
        L.shape(s, x, 1.15, 0.06, 1.7, fill=col, kind="rect")
        L.text(s, x + 0.2, 1.05, 4.2, 1.9, [P(h, size=15, bold=True, color=INDIGO)] +
               [P(t, bullet=True, size=13.5, space_before=4) for t in items])
    accent_bar(s, 0.5, 3.25, 1.2)
    L.text(s, 0.75, 3.15, 8.8, 1.4, [
        P("The inspected MAC loops of all three builds use no NEON vectorization.", bullet=True),
        P("The longer integer loop and the 128-bit accumulator are plausible contributors to the gap; we did not "
          "isolate them (no cycle counts).", bullet=True, space_before=3),
        P("On the x86-64 host the int16 build was faster than float32 (1.99 vs. 2.38 ms).", bullet=True,
          space_before=3)], size=13.5)
    note_line(s, 4.7, "Disassembly of the board binaries: analysis added after submission (camera-ready §V-C). Full "
                      "excerpts in backup.", size=10.5, h=0.35)
    notes(s, dict(
        time=30, assertion="The integer MAC loops are longer scalar sequences; no inspected loop uses NEON.",
        evidence="objdump of the three board binaries: 6 vs 10 scalar instructions per weight.",
        say=("Why slower? We looked at the machine code of the inner loops. None uses NEON, not even float32. "
             "Float32 needs six scalar instructions per weight; our integer code needs ten, because it accumulates "
             "in 128 bits. This is a plausible reason, but we measured whole inferences, not cycles, so we do not "
             "claim it is the only cause."),
        remember="A plausible contributor, not an isolated cause.",
        deeper=("We only claim 'no NEON in the inspected MAC loops', not for the whole binary. GCC 13.3 -O2 does not "
                "vectorize a float reduction without -ffast-math. A 64-bit accumulator would fit the static bound; "
                "that would be a new file needing its own certificate.")))
    return s


def s_limits(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Limitations", "Limitations")
    groups = [("Verification scalability", ["54 relaxation gaps (finder)", "16 checker resource aborts",
                                            "≈49,000–51,000 chain calls per certified image"], INDIGO),
              ("Verification scope", ["One CNN architecture", "One attempted radius (ε = 1 byte)",
                                      "Resized traffic-sign crops", "Conditional source-level guarantee"], BLUE),
              ("Trust and deployment", ["Trusted harness translation, composition and binding",
                                        "Static accumulator-overflow bound", "No formal verification of the "
                                        "executable, OS or hardware"], GREY)]
    for i, (h, items, col) in enumerate(groups):
        x = 0.5 + i * 3.05
        L.shape(s, x, 1.15, 0.06, 3.2, fill=col, kind="rect")
        L.text(s, x + 0.2, 1.05, 2.75, 3.4, [P(h, size=14.5, bold=True, color=col if col != GREY else MUTED)] +
               [P(t, bullet=True, size=13, space_before=5) for t in items])
    note_line(s, 4.6, "These limits are part of the result: they show where implementation-level verification of an "
                      "automotive deployment currently stops.", size=11.5, color=TEXT, h=0.45)
    notes(s, dict(
        time=40, assertion="The guarantee is local, conditional on trusted steps, and costly.",
        evidence="Three groups: scalability, scope, and trust and deployment.",
        say=("Three groups of limits. Scalability: 54 regions stopped at the relaxation, 16 at checker resources, "
             "and each certificate needs about 50 thousand chain checks. Scope: one network, one radius, resized "
             "crops, and a guarantee about the C source under our assumptions. Trust and deployment: translation, "
             "composition, binding and the overflow bound are trusted, and we do not verify the executable, the "
             "operating system or the hardware."),
        remember="Local, conditional and costly.",
        deeper="The loose-intermediate-bound diagnosis comes from two validation images; it is not shown for all 54 test cases."))
    return s


def s_concl(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Conclusions and future work", "Conclusions")
    accent_bar(s, 0.5, 1.15, 2.05)
    L.text(s, 0.75, 1.05, 8.85, 2.2, [
        P("Conclusions", size=14, bold=True, color=INDIGO),
        P("Compositional ESBMC checking certified local robustness for 2 of 80 preregistered regions after the "
          "disclosed rerun (1 of 80 in the primary run).", bullet=True, space_before=2),
        P("Direct monolithic ESBMC did not reach the complete network under the reported conditions.", bullet=True,
          space_before=2),
        P("Bound precision and resource consumption remain the main scalability limits.", bullet=True, space_before=2),
        P("On AAOS, host-to-board numerical fidelity was exact; the compact build reduced memory, but no fixed-point "
          "build improved Cortex-A73 latency.", bullet=True, space_before=2)], size=12.5)
    accent_bar(s, 0.5, 3.4, 1.55)
    L.text(s, 0.75, 3.3, 8.85, 1.75, [
        P("Future work", size=14, bold=True, color=INDIGO),
        P("**Scalability**: tighter integer relational bounds; sound input partitioning", bullet=True, space_before=2),
        P("**Verification efficiency**: faster certificate checking, fewer redundant obligations, machine-checked "
          "composition and binding", bullet=True, space_before=2),
        P("**Embedded optimization**: optimized fixed-point implementations that are themselves certified",
          bullet=True, space_before=2),
        P("**Automotive applications**: broader perturbation models; a wider verification boundary", bullet=True,
          space_before=2)], size=12.5)
    notes(s, dict(
        time=45, assertion="Integer CROWN-style candidates checked by ESBMC can certify the deployed C locally; "
                           "precision and cost are the current limits.",
        say=("To conclude. Integer CROWN-style analysis proposes candidate relations; ESBMC checks the "
             "corresponding obligations under the generated fixed-point C arithmetic; with our composition and "
             "binding assumptions, these facts establish local robustness for specific regions. That worked for "
             "2 of 80 test regions after the rerun, where a direct query did not reach the whole network. Bound "
             "precision and cost are the limits today. On the board the outputs matched exactly, but the integer "
             "code was not faster."),
        remember="Feasible, transparent about its limits.",
        deeper="Future-work wording keeps the four headings of the presenter's v7 slide."))
    return s


def b_cert(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Backup: from an integer CROWN certificate to an ESBMC obligation", None, size=19)
    L.text(s, 0.45, 0.92, 9.1, 0.3, [P("Real chain chain/L2/n3052/upper (validation pilot 3652, hardened run, "
                                       "development data, not a test result)")], size=10.5, color=MUTED)
    L.text(s, 0.45, 1.25, 4.4, 1.35, [
        P("1. Candidate relation", size=12, bold=True, color=INDIGO),
        P("Upper bound of L2 neuron 3052, scaled by 2^{16}: start from −65536 · z_{3052} and substitute backwards "
          "through 5 steps (affine, ReLU, affine, ReLU, affine) to the input box.", size=10.5),
        P("2. Coefficients and constants (step s0)", size=12, bold=True, color=INDIGO, space_before=4),
        P("λ = −65536, bias 195: bias term −12,779,520; rounding term 128 · |λ| = 8,388,608", size=10.5)])
    code_panel(s, 5.0, 1.55, 4.55, 1.2, [
        ("__int128 g_0 = ((__int128)(-26) * (-65536));", TEXT),
        ("__ESBMC_assert(g_0 == (__int128)(1703936), \"… g 3456\");", BLUE),
        ("__int128 q_0 = floor_div_i128(g_0, 256);", TEXT),
        ("__ESBMC_assert(q_0 == (__int128)(6656), \"… floor 3456\");", BLUE),
        ("__ESBMC_assert(g_0 - 256*q_0 == 0, \"… residual 3456\");", BLUE)], size=8.8,
        title="3–4. Affine chunk s0_affine_0 (1 of 251 columns)")
    code_panel(s, 0.45, 2.95, 4.4, 1.25, [
        ("__int128 computed = (__int128)(0) + bias_dot", TEXT),
        ("    + floor_div_i128(residual_dot - 128*l1, 256);", TEXT),
        ("__ESBMC_assert(computed == (__int128)(-12812288),", BLUE),
        ("               \"… s0 output constant\");", BLUE)], size=8.8,
        title="3–4. Step closure s0_affine_close")
    code_panel(s, 5.0, 2.95, 4.55, 1.25, [
        ("value = -19356859; value += (-1080)*(197); …", TEXT),
        ("__ESBMC_assert(value == (__int128)(-1180899), …);", BLUE),
        ("__ESBMC_assert((__int128)(18) ==", BLUE),
        ("    floor_div_i128(-(__int128)(-1180899), 65536), …);", BLUE)], size=8.8,
        title="6. Concretize over the input box, then close the chain")
    L.text(s, 0.45, 4.32, 9.1, 0.75, [
        P("5. Outcome: the four harnesses above match their manifest hashes and returned VERIFICATION SUCCESSFUL "
          "(re-checked 2026-11-24, paper-z3 flags, 0.1–0.3 s each).", size=10.5),
        P("6. Established fact: z_{3052} ≤ 18 (Q7.8 code). It becomes the cited source of an 'upper' ReLU case in the "
          "next layer's chains, used only because every obligation of this chain is VERIFIED.", size=10.5,
          space_before=2)])
    notes(s, dict(
        assertion="Backup: one real chain, from candidate relation to ESBMC assertions and the resulting fact.",
        say=("This is a real chain from the hardened validation pilot. The finder wants an upper bound for neuron "
             "3052 of layer 2. It writes the relation scaled by 2 to the 16 and substitutes backwards. Each step "
             "becomes C: here one column, minus 26 times minus 65536, divided by 256, must give exactly 6656 with "
             "remainder 0; the step closure recomputes the constant with the rounding term. The last harness "
             "evaluates the bound over the input box and asserts the final value 18. All were verified, so the "
             "fact 'neuron 3052 is at most 18' can be used by the next layer."),
        deeper=("Files and hashes: data/real_chain_3652_L2_n3052_upper/ (README). −26 × −65536 = 1,703,936; "
                "1,703,936 / 256 = 6656 exactly. −65536 × 195 = −12,779,520; −12,779,520 + ⌊−8,388,608/256⌋ = "
                "−12,812,288. ⌊1,180,899 / 65,536⌋ = 18. Same generator and checker as the test campaign; the test "
                "harnesses are on the external disk, which was unreadable during this revision."),
        eq=["z_3052: the value of neuron 3052 in layer L2 (Q7.8 code)",
            "λ: the chain coefficient carried to the current layer (here −2^16 at the start)",
            "g, q, residual: coefficient times weight, its floor after ÷256, and the remainder",
            "128·|λ|: worst-case rounding error of one rescale, scaled by |λ|"]))
    return s


# ==================================================================== consistency pass
REPLACE = [
    ("Integer CROWN finder (untrusted)", "Integer CROWN-style finder (untrusted)"),
    ("Integer CROWN finder", "Integer CROWN-style finder"),
    ("2. Chain stage: integer CROWN", "2. Chain stage: integer CROWN-style chains"),
    ("An untrusted integer CROWN finder", "An untrusted integer CROWN-style finder"),
    ("certified int64", "certificate-linked int64"),
]


def text_pass(slide):
    for sh in slide.shapes:
        if sh.has_table:
            for row in sh.table.rows:
                for cell in row.cells:
                    for p in cell.text_frame.paragraphs:
                        for r in p.runs:
                            if "(certified)" in r.text:
                                r.text = r.text.replace("(certified)", "(certificate-linked)")
        if not sh.has_text_frame:
            continue
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                for a, b in REPLACE:
                    if a in r.text:
                        r.text = r.text.replace(a, b)


def font_floor(slide, floor=10.0):
    for sh in slide.shapes:
        if not sh.has_text_frame or sh.top / E > 5.0:
            continue
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if r.font.size is not None and r.font.size.pt < floor and (r.font.name or "") != L.MONO \
                        and sh.name != "Kicker":
                    r.font.size = Pt(floor)


def main():
    prs = Presentation(str(SRC))
    S = list(prs.slides)
    tpl = S[2]
    main_old = S[:27]
    backups = S[27:]
    (title, agenda, intro, adv, problem, obj, rob, carith, intervals, relax, back, smt, comb, checks, workflow,
     stages, trust, setup_o, rq1, cost_o, board_o, asm_o, limits_o, concl_o, refs, ack, thanks) = main_old

    set_title(rob, "Local robustness", "Formal verification")
    set_title(carith, "Fixed-point C arithmetic", "Formal verification")
    set_title(smt, "SMT, BMC and ESBMC", "SMT, BMC and ESBMC")
    set_title(checks, "Verification of generated C obligations", "Combining CROWN and ESBMC")
    set_title(trust, "Verification boundary and trust base", "PreQ-BMC workflow")
    set_title(stages, "Box facts, relational chains and composition", "PreQ-BMC workflow")
    for sh in stages.shapes:      # keep the finding visible inside the slide
        if sh.has_text_frame and sh.text_frame.text.startswith("A_{l}") is False and \
                sh.text_frame.text.startswith("Counts per certified image"):
            rewrite_frame(sh, [P("Per certified image (06267, 04083): independent interval bounds could not "
                                 "establish the 42 strict margins; the relational chains did.")], 10.5)
    set_title(intervals, "Independent interval bounds lose relationships", "Relational bounds")
    # CROWN relaxation notes: the requested phrasing
    n = relax.notes_slide.notes_text_frame.text
    relax.notes_slide.notes_text_frame.text = n.replace(
        "The difficulty is the ReLU.", "ReLU is nonlinear when the pre-activation interval crosses zero. CROWN "
        "constructs conservative linear bounds for this region, so relations can be propagated backward instead "
        "of treating each neuron independently. The difficulty is the ReLU.")

    restyle_rq1(rq1)
    set_title(rq1, "1/80 regions certified in the primary run, 2/80 after the rerun", "Certification")

    import build_deck
    rows = build_deck.read_csv("rq3_board.csv")
    setup = s_setup(prs, tpl)
    cost = s_cost(prs, tpl)
    board = s_board(prs, tpl, rows)
    lat = s_latency(prs, tpl)
    limits = s_limits(prs, tpl)
    concl = s_concl(prs, tpl)
    cert = b_cert(prs, tpl)
    for sl in (setup_o, cost_o, board_o, limits_o, concl_o):
        drop(prs, sl)
    set_title(asm_o, "Backup: Cortex-A73 MAC-loop disassembly (full excerpts)", None, size=19)
    for sh in list(asm_o.shapes):
        if sh.name == "Kicker":
            sh._element.getparent().remove(sh._element)

    main_order = [title, agenda, intro, adv, problem, obj, rob, carith, intervals, relax, back, smt, comb, checks,
                  workflow, stages, trust, setup, rq1, cost, board, lat, limits, concl, refs, ack, thanks]
    backup_order = [cert] + backups[:1] + [asm_o] + backups[1:]
    order = main_order + backup_order
    assert len(order) == len(prs.slides), (len(order), len(prs.slides))
    lst = prs.slides._sldIdLst
    ids = [next(sid for sid in lst if prs.part.related_part(sid.rId) is s.part) for s in order]
    for sid in list(lst):
        lst.remove(sid)
    for sid in ids:
        lst.append(sid)

    for i, s in enumerate(prs.slides, 1):
        text_pass(s)
        if i <= len(main_order) and i not in (25,):
            font_floor(s)
        for sh in s.shapes:
            if sh.has_text_frame and sh.top / E > 5.0 and sh.text_frame.text.strip().isdigit():
                r = sh.text_frame.paragraphs[0].runs
                r[0].text = str(i)
                for extra in r[1:]:
                    extra.text = ""
        if s.has_notes_slide:
            tf = s.notes_slide.notes_text_frame
            t = tf.text.replace("certified int64", "certificate-linked int64").replace(
                "integer CROWN finder", "integer CROWN-style finder")
            if t != tf.text:
                tf.text = t

    sections = [("Title", main_order[:2]), ("Motivation", main_order[2:6]),
                ("Formal verification and CROWN", main_order[6:11]), ("SMT, BMC and ESBMC", main_order[11:14]),
                ("Workflow and trust", main_order[14:17]), ("Evaluation", main_order[17:22]),
                ("Conclusions", main_order[22:24]), ("Closing", main_order[24:27]), ("Backup", backup_order)]
    L.add_sections(prs, sections)
    prs.core_properties.subject = "SBESC 2026 SSV presentation (v9)"
    prs.save(str(OUT))

    rows_md, out, total = [], [], 0
    for i, s in enumerate(prs.slides, 1):
        t = title_shape(s).text_frame.text if title_shape(s) else ("Title" if i == 1 else next(
            (sh.text_frame.text.split("\n")[0] for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()),
            ""))
        ntxt = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        m = re.match(r"\[(\d+) s\]", ntxt)
        if i <= len(main_order):
            tm = int(m.group(1)) if m else 0
            total += tm
            rows_md.append(f"| {i} | {t} | {tm or '—'} | {total // 60}:{total % 60:02d} |")
        out += [f"## {i}. {t}", "", ntxt, ""]
        if i == len(main_order):
            out += ["---", "", "# Backup slides", ""]
    hdr = ["# Speaker notes — SBESC 2026 SSV talk (v9)", "",
           f"Main slides 1–{len(main_order)}; planned {total // 60} min {total % 60:02d} s. References and "
           "acknowledgment are shown, not read.", "", "| # | Slide | Time (s) | Cumulative |", "|---|---|---:|---:|"]
    NOTES_MD.write_text("\n".join(hdr + rows_md + [""] + out), encoding="utf-8")
    print(f"wrote {OUT.name}: {len(prs.slides)} slides, {len(main_order)} main, planned {total} s")


if __name__ == "__main__":
    main()

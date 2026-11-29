"""LADC 2026 talk: Preimage-Guided Bit-Precise Verification of Fixed-Point QNNs (UFAM identity).

    <python with python-pptx, lxml, Pillow> build/build_deck.py      # from docs/ladc2026/presentation/

Reads the GCCE template only for its slide size, theme and blank layout (no logos live there).
Writes LADC2026_PreQ-BMC_UFAM_v1.pptx and SPEAKER_NOTES_LADC2026.md. Every number on the slides
comes from the LADC manuscript (camera-ready text of 2026-11-14) or from data/*.csv, which was copied
from docs/LADC_2026/results_revision/generated/ on the external disk.
"""
from __future__ import annotations

import csv
from pathlib import Path

from pptx import Presentation

import sys

import ladc_lib as L
from eq_notation import EQREF, HEADING as EQ_HEADING
from notes_v4 import NOTES as NOTES_V4
from ladc_lib import (AMBER, AMBER_TINT, CARD, CARD_LINE, GREEN, GREEN_TINT, GREY, LIGHT, MATH, MONO, NAVY,
                      TEXT, WHITE, P)

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]
TEMPLATE = REPO / "docs/ssv2026/Powering_AI_at_the_Edge_GCCE_2026_Original_Template.pptx"
VERSION = "v4_AE"
OUT = ROOT / f"LADC2026_PreQ-BMC_UFAM_{VERSION}.pptx"
EVENT = "15th Latin-American Symposium on Dependable and Secure Computing (LADC 2026)"
NOTES_MD = ROOT / "SPEAKER_NOTES_V4.md"
LOGO = ROOT / "assets/ufam_logo.png"
DATA = ROOT / "data"
NB = dict(time=0)
LOGO_RATIO = 845 / 1100          # width / height of assets/ufam_logo.png
SBC = ROOT / "assets/sbc_logo.png"   # SBC logo, 300 x 387 px (only available version; not upscaled)
SBC_RATIO = 300 / 387


# ---------------------------------------------------------------- small helpers
def bullets(items, size=14, gap=5):
    return [it if isinstance(it, P) else P(it, bullet=True, size=size, space_before=gap if i else 0)
            for i, it in enumerate(items)]


def heading(s, x, y, w, text, size=15, color=NAVY):
    return L.text(s, x, y, w, 0.34, [P(text)], size=size, bold=True, color=color)


def eq(s, x, y, w, h, lines, size=15, align="l", anchor="t"):
    return L.text(s, x, y, w, h, [l if isinstance(l, P) else P(l) for l in lines], size=size, font=MATH,
                  align=align, anchor=anchor)


def box(s, x, y, w, h, paras, kind="ver", size=10, bold_first=False):
    """Diagram node. kind: ana (analysis/synthesis, dashed), ver (ESBMC), con (contract), plain."""
    style = {"ana": (WHITE, GREY, True, TEXT), "ver": (WHITE, NAVY, False, TEXT),
             "con": (GREEN_TINT, GREEN, False, TEXT), "plain": (CARD, CARD_LINE, False, TEXT),
             "navy": (NAVY, NAVY, False, WHITE)}[kind]
    fill, line, dash, col = style
    paras = [p if isinstance(p, P) else P(p) for p in (paras if isinstance(paras, list) else [paras])]
    if bold_first:
        paras[0].bold = True
    return L.shape(s, x, y, w, h, fill=fill, line=line, line_w=1.25, dash=dash, paras=paras, size=size,
                   color=col, radius=0.06, margin=0.05)


def diamond(s, x, y, w, h, text, size=9):
    return L.shape(s, x, y, w, h, fill=WHITE, line=NAVY, line_w=1.25, kind="diamond", paras=[P(text)],
                   size=size, margin=0.02)


def pill(s, x, y, w, h, text, kind):
    fill, line, col = {"ok": (GREEN, GREEN, WHITE), "inc": (AMBER_TINT, AMBER, AMBER),
                       "ne": ("F1F1F1", GREY, GREY)}[kind]
    return L.shape(s, x, y, w, h, fill=fill, line=line, line_w=1.0, kind="pill", paras=[P(text)], size=9,
                   bold=True, color=col, margin=0.02)


def lab(s, x, y, w, text, size=9, color=GREY, align="l", h=0.22, bold=False):
    return L.text(s, x, y, w, h, [P(text)], size=size, color=color, align=align, bold=bold)


def read_csv(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- deck frame
class Deck:
    def __init__(self):
        self.prs = Presentation(str(TEMPLATE))
        L.drop_all_slides(self.prs)
        L.set_theme_fonts(self.prs)
        self.blank = next(l for l in self.prs.slide_layouts if l.name == "Blank")
        self.plain = next(l for l in self.prs.slide_layouts if l.name == "Section Header")
        L.layout_picture(self.prs, self.blank, SBC, 9.55 - 0.42 * SBC_RATIO, 0.3, 0.42, name="SBC logo")
        self.sections: list[tuple[str, list]] = []
        self.notes: list[dict] = []
        self.number = 0
        self.backup = False

    def section(self, name):
        if name == "Backup":
            self.backup = True
        self.sections.append((name, []))

    def new(self, notes: dict, title=None, chrome=True):
        s = self.prs.slides.add_slide(self.blank if chrome else self.plain)
        for ph in list(s.placeholders):
            ph._element.getparent().remove(ph._element)
        self.sections[-1][1].append(s)
        self.number += 1
        if self.backup and title and title != "References":
            title = "Backup: " + title
        if title:
            if chrome and not self.backup and self.sections[-1][0] not in ("Title",):
                L.text(s, 0.45, 0.1, 6.0, 0.2, [P(self.sections[-1][0])], size=9, color=GREY, name="Section")
            L.text(s, 0.45, 0.3, 8.55, 0.66, [P(title)], size=22 if len(title) <= 48 else 18, bold=True,
                   anchor="m", name="Title")
        if chrome:
            L.text(s, 0.45, 5.23, 6.0, 0.22, [P("J. V. L. de Souza et al. · LADC 2026")], size=8, color=GREY,
                   anchor="m", name="Footer")
            L.slide_number(s, 8.95, 5.23, 0.6, 0.22, self.number)
        fn = sys._getframe(1).f_code.co_name
        if fn in NOTES_V4 and not self.backup:
            v = NOTES_V4[fn]
            notes = dict(notes, time=v["time"], objective=v["message"], say=v["say"], remember=None,
                         transition=v.get("transition"), qualify=v.get("qualify"))
        t = notes.get("time", 0) if not self.backup else 0
        if not self.backup:
            parts = [f"[{t} s] Main message: {notes['objective']}", "Script: " + notes["say"]]
            if notes.get("transition"):
                parts.append(f"Transition: {notes['transition']}")
            if notes.get("qualify"):
                parts.append(f"Qualification: {notes['qualify']}")
        else:
            parts = [f"Goal: {notes['objective']}", notes["say"]]
            if notes.get("remember"):
                parts.append(f"Main result: {notes['remember']}")
        if notes.get("deeper"):
            parts.append(f"If asked: {notes['deeper']}")
        eqref = EQREF.get(fn)
        if eqref:   # always the last section of the notes
            parts.append(EQ_HEADING + "\n" + "\n".join(f"- {sym}: {desc}" for sym, _, desc in eqref))
        notes = dict(notes, eqref=eqref, fn=fn)
        L.set_notes(s, "\n\n".join(parts))
        self.notes.append(dict(notes, time=t, number=self.number, title=title or notes.get("title", ""),
                               backup=self.backup))
        return s


# ==================================================================== main slides
def s_title(D):
    D.section("Title")
    s = D.new(dict(time=25, title="Title", objective="", say=""), chrome=False)
    L.picture(s, SBC, 0.55, 0.45, h=1.2).name = "SBC logo"
    L.text(s, 1.65, 0.55, 7.9, 1.0, [P(EVENT)], size=14, bold=True, color=NAVY, anchor="m")
    L.text(s, 0.55, 1.95, 8.9, 1.05, [P("Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized "
                                        "Neural Networks")], size=26, bold=True)
    L.text(s, 0.55, 3.1, 8.9, 0.62, [
        P("João Victor L. de Souza^{1,2}, Janislley O. de Sousa^{1,2}, Iury V. de Bessa^{1}, "
          "Eddie B. L. Filho^{1,3}, Lucas C. Cordeiro^{1,4}")], size=15)
    L.text(s, 0.55, 3.72, 8.9, 0.8, [
        P("^{1} Federal University of Amazonas (UFAM), Manaus, Brazil"),
        P("^{2} Sidia Institute of Science and Technology, Manaus, Brazil   ^{3} TPV Technology, Manaus, Brazil"),
        P("^{4} University of Manchester, Manchester, United Kingdom")], size=11, color=GREY)
    L.picture(s, LOGO, 0.55, 4.62, h=0.6).name = "UFAM logo"
    L.text(s, 1.1, 4.7, 8.0, 0.45, [P("Universidade Federal do Amazonas (UFAM) · Manaus, Amazonas, Brazil")],
           size=12, bold=True, color=NAVY, anchor="m")


def s_agenda(D):
    s = D.new(dict(
        time=15, objective="Show the structure of the talk.",
        say=("I will start with the motivation and the background we need. Then I will position the work against "
             "Quadapter, CEG4N and QNNVerifier, present the methodology and the experimental setup, discuss the "
             "results and what exactly they prove, and finish with conclusions and future work.")),
        title="Agenda")
    items = ["Introduction and motivation", "Background", "Related work and contributions", "Proposed methodology",
             "Experimental setup", "Results and discussion", "Conclusions and future work"]
    for i, it in enumerate(items):
        y = 1.1 + i * 0.55
        L.text(s, 1.2, y, 0.6, 0.45, [P(f"{i + 1}")], size=24, bold=True, color=NAVY, anchor="m", align="r")
        L.text(s, 2.0, y, 6.0, 0.45, [P(it)], size=18, anchor="m")


def s_why_quantize(D):
    D.section("Introduction")
    s = D.new(dict(
        time=50, objective="Explain why networks are quantized and what a fixed-point format does to a value.",
        say=("Why quantize at all? A neural network needs memory for its parameters and arithmetic for every layer, "
             "and embedded targets have little of both. Quantization stores weights and activations as small "
             "integers with a fixed scale. Here is one illustrative format: one integer bit and two fractional bits. "
             "The representable values are spaced by 0.25, from minus 2 to 1.75. The real weight 0.30 becomes 0.25, "
             "and a value of 2.4 does not fit, so it saturates at 1.75. In our method each layer gets its own format; "
             "the selected widths range from 6 to 15 bits. The gains in memory or speed depend on the implementation. "
             "In our C backend, for example, parameters are still stored as 64-bit integers."),
        remember="Quantization maps each value to a grid with a fixed step and range; the gains are implementation-dependent.",
        deeper=("Format I = 1, F = 2: Q = 1 + I + F = 4 bits, step 2^-2 = 0.25, integers -8..7, values -2.00..1.75. "
                "0.30 * 4 = 1.2 rounds to 1 (0.25); 2.40 * 4 = 9.6 rounds to 10, saturated to 7 (1.75). Selected "
                "widths 6-15 bits: Table 2 of the paper. int64 storage and __int128 intermediates: Sec. 5.3.")),
        title="Fixed-point quantization stores every value on a grid with a fixed step and range")
    L.text(s, 0.45, 1.08, 4.3, 3.9, bullets([
        "Inference needs memory for parameters and arithmetic for every layer; embedded targets have little of both.",
        "Fixed-point quantization stores weights and activations as integers with a fixed scale 2^{−F}.",
        "Possible gains: smaller parameters, integer arithmetic on suitable hardware. They depend on the implementation.",
        "Cost: every value is approximated, and the program computes with the approximations.",
    ], size=13, gap=8))
    # number line (illustrative format I = 1, F = 2)
    heading(s, 5.1, 1.05, 4.45, "Illustrative format: I = 1, F = 2 (Q = 4 bits)", size=12)
    lab(s, 5.1, 1.37, 4.45, "Step 2^{−2} = 0.25;  range [−2.00, 1.75];  integer n stands for n · 0.25", size=11,
        color=TEXT, h=0.3)
    X = lambda v: 5.15 + (v + 2.15) * 0.88
    yl = 2.75
    L.arrow(s, X(-2.12), yl, X(1.78), yl, color=NAVY, width=1.5, head=False)
    L.arrow(s, X(1.78), yl, X(2.6), yl, color=LIGHT, width=1.25, dash=True, head=False)
    for k in range(-8, 8):
        v = k * 0.25
        L.arrow(s, X(v), yl - 0.07, X(v), yl + 0.07, color=NAVY, width=1.0, head=False)
    for v, t in ((-2.0, "−2"), (-1.0, "−1"), (0.0, "0"), (1.0, "1"), (1.75, "1.75")):
        lab(s, X(v) - 0.3, yl + 0.1, 0.6, t, size=10, color=TEXT, align="c")
    lab(s, X(2.0), yl + 0.1, 0.9, "out of range", size=9, align="l")
    # 0.30 -> 0.25
    L.shape(s, X(0.30) - 0.05, 2.0, 0.1, 0.1, fill=AMBER, kind="oval")
    lab(s, X(0.30) - 0.25, 1.75, 0.6, "0.30", size=10, color=AMBER, align="c", bold=True)
    L.arrow(s, X(0.30), 2.1, X(0.25), yl - 0.08, color=AMBER, width=1.25)
    # 2.40 -> 1.75
    L.shape(s, X(2.40) - 0.05, 2.0, 0.1, 0.1, fill=AMBER, kind="oval")
    lab(s, X(2.40) - 0.3, 1.75, 0.6, "2.40", size=10, color=AMBER, align="c", bold=True)
    L.arrow(s, X(2.40), 2.1, X(1.75), yl - 0.08, color=AMBER, width=1.25)
    L.text(s, 5.1, 3.2, 4.45, 0.95, [
        P("0.30 → rounds to **0.25** (integer 1)", size=12),
        P("2.40 → saturates to **1.75** (integer 7)", size=12, space_before=3)])
    lab(s, 5.1, 4.1, 4.45, "Illustrative only. PreQ-BMC selects a format per layer; the selected widths are 6–15 bits "
        "(Table 2). Our C stores parameters as int64, so nominal savings are not realized.", size=10, h=0.7)


def s_decision(D):
    s = D.new(dict(time=35, objective="", say=""),
              title="Quantization changed the classification in this illustrative example")
    box(s, 0.45, 1.45, 2.75, 2.2, [P("Floating point", size=13, bold=True),
                                   P("y = 0.30 · 1.00 − 0.20 · 1.40", size=11, space_before=6),
                                   P("+0.02", size=34, bold=True, color=NAVY, space_before=4),
                                   P("Class A", size=16, bold=True, space_before=2)], kind="plain", size=12)
    box(s, 3.65, 1.75, 2.7, 1.6, [P("Fixed-point quantization", size=13, bold=True),
                                  P("I = 1, F = 2: weights and inputs rounded to steps of 0.25", size=11,
                                    space_before=6),
                                  P("integer sum rescaled with RHAZ", size=11, space_before=4)], kind="ana", size=11)
    box(s, 6.8, 1.45, 2.75, 2.2, [P("Quantized computation", size=13, bold=True),
                                  P("same input, integer arithmetic", size=11, space_before=6),
                                  P("−0.25", size=34, bold=True, color=AMBER, space_before=4),
                                  P("Class B", size=16, bold=True, space_before=2)], kind="ver", size=12)
    L.arrow(s, 3.2, 2.55, 3.65, 2.55, color=NAVY, width=2)
    L.arrow(s, 6.35, 2.55, 6.8, 2.55, color=NAVY, width=2)
    L.text(s, 0.45, 4.0, 9.1, 1.0, [
        P("Small numerical differences can change a decision near a classification boundary.", size=15, bold=True,
          color=NAVY),
        P("Hand-made example, not an experimental result. Full derivation and decision boundaries in the backup.",
          size=11, color=GREY, space_before=4)])


def b_decision(D):
    s = D.new(dict(
        time=50, objective="Show that a small numerical difference can change a decision near a boundary.",
        say=("Rounding is small, but it can matter. Take a score with two weights; positive means class A. In floating "
             "point the score is plus 0.02, so class A. With the format from the previous slide, the weights become "
             "plus and minus a quarter and the second input becomes 1.5. The integer accumulator gives minus 2, and "
             "rescaling with round half away from zero gives minus 1, that is minus 0.25: class B. The plot shows "
             "why. Quantizing the weights moves the decision boundary, and our input lies in the wedge between the "
             "two lines. This example is illustrative. It shows that floating-point and fixed-point arithmetic can "
             "disagree near a boundary. It is not a failure we observed in the experiments."),
        remember="Small numerical differences can change a decision near a classification boundary.",
        deeper=("Constructed by hand. Real boundary: 0.30 x1 = 0.20 x2, i.e. x2 = 1.5 x1. Boundary with quantized "
                "weights: 0.25 x1 = 0.25 x2, i.e. x2 = x1. The point (1.00, 1.40) is below the first line (A) and "
                "above the second (B). The wedge ignores input rounding; the full fixed-point computation also "
                "rounds x2 to 1.50. The example does not show a difference between an ideal QNN and its C code.")),
        title="Numerical example of a quantization-induced decision change")
    lab(s, 0.45, 1.05, 4.9, "Illustrative score:  y = w_{1}x_{1} + w_{2}x_{2},  class A if y > 0", size=12,
        color=TEXT, h=0.3)
    heading(s, 0.45, 1.5, 4.9, "Floating point", size=13)
    L.text(s, 0.45, 1.85, 4.9, 0.6, [P("y = 0.30 · 1.00 − 0.20 · 1.40 = **+0.02**   →  class **A**")], size=13)
    heading(s, 0.45, 2.45, 4.9, "Fixed point (I = 1, F = 2)", size=13)
    L.text(s, 0.45, 2.8, 4.9, 1.2, [
        P("w → 1, −1  (0.25, −0.25);   x → 4, 6  (1.00, 1.50)", size=12),
        P("acc = 1 · 4 − 1 · 6 = −2", size=12, space_before=3),
        P("RHAZ(−2 / 4) = −1  →  y = **−0.25**   →  class **B**", size=13, space_before=3)])
    # decision-boundary plot
    O, k = (5.85, 4.2), 1.12
    P_ = lambda a, b: (O[0] + a * k, O[1] - b * k)
    L.polygon(s, [P_(0, 0), P_(1.6, 2.4), P_(2.0, 2.4), P_(2.0, 2.0)], fill=AMBER_TINT)
    L.arrow(s, *P_(0, 0), *P_(2.2, 0), color=GREY, width=1.0)
    L.arrow(s, *P_(0, 0), *P_(0, 2.55), color=GREY, width=1.0)
    lab(s, P_(2.2, 0)[0] - 0.2, O[1] + 0.02, 0.4, "x_{1}", size=10, align="c")
    lab(s, O[0] - 0.4, P_(0, 2.55)[1] - 0.05, 0.35, "x_{2}", size=10, align="r")
    L.arrow(s, *P_(0, 0), *P_(1.6, 2.4), color=NAVY, width=1.75, head=False)
    L.arrow(s, *P_(0, 0), *P_(2.0, 2.0), color=AMBER, width=1.75, head=False, dash=True)
    x0, y0 = P_(1.0, 1.4)
    L.shape(s, x0 - 0.055, y0 - 0.055, 0.11, 0.11, fill=TEXT, kind="oval")
    lab(s, 5.55, 2.36, 1.3, "x = (1.00, 1.40)", size=10, color=TEXT, align="r")
    L.arrow(s, 6.87, 2.47, x0 - 0.06, y0 - 0.02, color=TEXT, width=0.75, head=False)
    lab(s, P_(1.25, 0.45)[0], P_(1.25, 0.45)[1], 1.0, "A in both", size=10, color=GREY)
    lab(s, P_(0.15, 2.35)[0], P_(0.15, 2.35)[1], 1.0, "B in both", size=10, color=GREY)
    L.text(s, 8.25, 1.25, 1.3, 2.6, [
        P("**Real weights:** boundary x_{2} = 1.5 x_{1}", size=10, color=NAVY),
        P("**Quantized weights:** boundary x_{2} = x_{1}", size=10, color=AMBER, space_before=6),
        P("Shaded: class A with real weights, B with quantized weights (input rounding ignored).", size=10,
          color=GREY, space_before=6)])
    L.text(s, 0.45, 4.42, 5.2, 0.7, [
        P("Small numerical differences can change a decision near a classification boundary.", size=13, bold=True,
          color=NAVY),
        P("Illustrative: not a result of our experiments.", size=10, color=GREY, space_before=2)])


def s_robustness(D):
    D.section("Background")
    s = D.new(dict(
        time=60, objective="Define local robustness and separate it from accuracy and correctness.",
        say=("So what property do we want? We take a reference input, here MNIST test image 3, a handwritten zero, and "
             "a box around it: every image whose pixels each differ by at most epsilon. In our MNIST regions epsilon "
             "goes from a quarter of a grey level to four grey levels, on the 0 to 255 scale. Local robustness means "
             "the target class wins for every image in that box: its score is larger than every competitor's. This is "
             "not accuracy, which counts correct answers on a finite test set. It is not correctness either: a "
             "network can be robustly wrong, picking the same wrong class everywhere. In our pipeline the target is "
             "the reference model's prediction, and only correctly classified samples are used. Testing checks some "
             "images in the box; verification must cover all of them."),
        remember="Local robustness: the same class wins for every input of a bounded region; it is not accuracy.",
        deeper=("Image: MNIST test index 3 (label 0) from the Keras MNIST copy; it is the centre of the MNIST 10 and "
                "10x10 regions, raw epsilon 0.25-4 (Sec. 5.1). The pipeline rejects a sample the reference model "
                "misclassifies and sets the target to its prediction. Because epsilon can be a fraction of a grey "
                "level, the region contains real-valued images; this is why input-encoding coverage matters later.")),
        title="Local robustness asks one class to win for every input in a region")
    L.picture(s, ROOT / "assets/mnist_test3.png", 0.55, 1.1, h=1.55).name = "MNIST test sample 3"
    L.shape(s, 0.55, 1.1, 1.55, 1.55, fill=None, line=LIGHT, kind="rect", line_w=0.75)
    lab(s, 0.45, 2.7, 1.9, "MNIST test image 3 (label 0), grey levels inverted", size=9, h=0.42)
    L.text(s, 2.55, 1.05, 7.0, 0.95, [
        P("**Region.** B_{ε}(x_{0}): every image whose pixels each differ from x_{0} by at most ε (clipped to the "
          "valid range). MNIST regions: raw ε from 0.25 to 4 on the 0–255 scale.", size=13),
        P("**Local robustness.** The target class t wins for every image in the region:", size=13, space_before=5)])
    eq(s, 2.55, 2.12, 7.0, 0.45, ["∀ x ∈ B_{ε}(x_{0}):   N̂(q(x))_{t}  >  N̂(q(x))_{j}    for all  j ≠ t"],
       size=17, align="c")
    lab(s, 2.55, 2.62, 7.0, "Testing checks some images of the region; verification must cover all of them.",
        size=11, color=GREY, h=0.3)
    rows = [["Notion", "Defined over", "What it tells you"],
            ["Accuracy", "A finite test set", "Fraction of test inputs classified correctly"],
            ["Local robustness", "One bounded region B_{ε}(x_{0})", "The same class wins everywhere in the region"],
            ["Correctness", "One input and its label", "The winning class is the true label; a network can be "
                                                       "robustly wrong"]]
    L.table(s, 0.45, 3.2, 9.1, rows, [1.7, 2.6, 4.8], row_h=0.38, size=11, header_fill=NAVY, bold_cols=(0,))


def s_bridge(D):
    s = D.new(dict(
        time=55, objective="Bridge to the method: the property must be re-established for the generated C.",
        say=("Now the core question. The same input region goes through two computations. For the floating-point "
             "network, DeepPoly establishes the property first; if it cannot, the region is not eligible. The "
             "generated C program computes with rounded weights, rescaling, finite accumulation and saturation, in a "
             "fixed order. An abstract quantized model may leave some of these details open; the C program fixes "
             "them. Quantization changes the numerical behavior of the network. Even if the original model satisfies "
             "a local classification property, we cannot assume the generated integer implementation preserves it. "
             "This motivates verifying the fixed-point operations themselves, which is the role of PreQ-BMC. One "
             "caveat: we establish the property over the encoded integer input domain, and for C semantics, not for "
             "the compiler or the binary."),
        remember="The float property does not transfer automatically; PreQ-BMC re-establishes it on the generated C.",
        deeper=("Quantization does not always reduce robustness, and the paper does not claim it does. The point is "
                "that the property has to be established again under the implementation's semantics. Source "
                "robustness (DeepPoly, float), encoded-domain contracts (ESBMC, C) and real-input deployed transfer "
                "are three different statements; slide 20 lists what is and is not established.")),
        title="A property proved for the float network must be re-established for the generated C")
    box(s, 0.45, 2.0, 1.75, 0.75, ["Input region B_{ε}(x_{0})"], kind="plain", size=12)
    box(s, 2.75, 1.1, 2.6, 0.6, ["Floating-point network N"], kind="plain", size=12)
    box(s, 5.75, 1.1, 3.8, 0.6, ["Source property established (DeepPoly); otherwise not eligible"], kind="con",
        size=11)
    box(s, 2.75, 2.45, 2.6, 1.05, [P("Generated fixed-point C", bold=True),
                                   P("rounding · rescaling · finite accumulation · saturation · operation order",
                                     size=10)], kind="ver", size=12)
    L.shape(s, 5.75, 2.6, 3.8, 0.75, fill=AMBER_TINT, line=AMBER, line_w=1.25, radius=0.06,
            paras=[P("Does the target class still win for every input of the region?")], size=12, color=TEXT)
    L.poly(s, [(2.2, 2.2), (2.45, 2.2), (2.45, 1.4), (2.75, 1.4)])
    L.poly(s, [(2.2, 2.55), (2.45, 2.55), (2.45, 2.97), (2.75, 2.97)])
    L.arrow(s, 5.35, 1.4, 5.75, 1.4)
    L.arrow(s, 5.35, 2.97, 5.75, 2.97)
    eq(s, 0.45, 3.68, 9.1, 0.42, ["N(x)_{t} > N(x)_{j}      versus      N̂(q(x))_{t} > N̂(q(x))_{j}      "
                                  "for all x ∈ B_{ε}(x_{0}),  j ≠ t"], size=15, align="c")
    L.text(s, 0.45, 4.25, 9.1, 0.85, [
        P("PreQ-BMC synthesizes candidate formats and checks generated C obligations with ESBMC to establish the "
          "classification property over the encoded input domain.", size=13, bold=True, color=NAVY),
        P("Not covered: coverage of every real-valued input by the encoding; the compiler, binary and hardware.",
          size=11, color=GREY, space_before=3)])


def b_notation(D):
    D.section("Backup")
    s = D.new(dict(
        time=0, objective="Notation reference for questions; not presented in the main talk.",
        say=("This slide is a reference for the notation; I will not read it. Three groups: the networks and inputs, "
             "the quantization formats, and the verification objects. Two conventions to keep in mind: j always "
             "means a competitor class and t the target class; inside a layer, i is an output neuron and k an input "
             "neuron. Everything with a hat is integer data of the generated C. The slide stays in the PDF."),
        remember="j is a competitor class, t the target; hats mean integer values of the generated C."),
        title="Mathematical notation")
    cols = [
        (0.45, 2.85, "Networks and inputs", [
            "**N**  floating-point network",
            "**N̂**  quantized network, as computed by the generated C",
            "**x_{0}**  reference input;  **x**  any input in the region",
            "**B_{ε}(x_{0})**  inputs within L∞ distance ε of x_{0} (clipped)",
            "**t**  target class;  **j**  competitor class, j ≠ t",
        ]),
        (3.5, 2.95, "Quantization", [
            "**ζ^{[l]}**  format of layer l: (I^{[l]}, F^{[l]})",
            "**I^{[l]}**  integer bits (sign not counted)",
            "**F^{[l]}**  fractional bits",
            "**Q^{[l]} = 1 + I^{[l]} + F^{[l]}**  word length",
            "integer n stands for **n · 2^{−F}**",
            "**q**  input encoder: clip, scale, round, saturate",
        ]),
        (6.65, 2.9, "Verification and contracts", [
            "**A_{in}^{[l]}**  assumed integer input box of layer l",
            "**G_{pre}^{[l]}**  guarantee on the clamped pre-activation",
            "**G_{act}^{[l]} = ρ(G_{pre}^{[l]})**  after ReLU ρ",
            "**P^{[l]}**  backward preimage (sufficient region)",
            "**δ^{[l]}**  per-neuron error budget (integer units)",
            "**Ψ_{j}**  output margin: t beats j over A_{in}^{[L]}",
        ])]
    for x, w, head, items in cols:
        heading(s, x, 1.05, w, head, size=14)
        L.text(s, x, 1.45, w, 3.2, [P(t, size=12, space_before=5 if i else 0) for i, t in enumerate(items)])
    lab(s, 0.45, 4.6, 9.1, "∀ for all     ∈ belongs to     ⊆ is contained in     ∧ and     ¬ not     "
        "Hats (N̂, ẑ, â, Ŵ, b̂): integer values of the generated C", size=11, color=GREY, h=0.3)


def s_roles(D):
    s = D.new(dict(time=45, objective="", say=""),
              title="DeepPoly checks the source model, MILP guides synthesis, and ESBMC verifies the C")
    cols = [(0.45, "DeepPoly", "ana", "Forward bounds on the float network", "Source property holds?  If not: not eligible"),
            (3.6, "MILP (CBC)", "ana", "Backward preimages P^{[l]}", "Targets for the layer contracts"),
            (6.75, "ESBMC + Z3", "ver", "Bounded model checking of generated C (bit-vectors)",
             "Every certifying obligation")]
    for x, head, kind, what, out in cols:
        box(s, x, 1.25, 2.8, 1.15, [P(head, size=14, bold=True), P(what, size=11, space_before=4)], kind=kind,
            size=11)
        L.arrow(s, x + 1.4, 2.4, x + 1.4, 2.7, color=GREY, width=1.25)
        lab(s, x, 2.72, 2.8, out, size=11, color=TEXT, align="c", h=0.45)
    heading(s, 0.45, 3.35, 9.0, "How ESBMC decides one obligation", size=13)
    box(s, 0.45, 3.75, 2.9, 0.55, ["C harness: assume(A); assert(G)"], kind="plain", size=11)
    box(s, 3.75, 3.75, 1.9, 0.55, ["Formula  A ∧ ¬G"], kind="ver", size=11)
    L.arrow(s, 3.35, 4.02, 3.75, 4.02)
    L.arrow(s, 5.65, 4.02, 6.0, 4.02)
    L.text(s, 6.05, 3.72, 3.5, 0.65, [P("UNSAT → verified;  SAT → counterexample;", size=11),
                                      P("timeout or memory-out → inconclusive", size=11)])
    L.text(s, 0.45, 4.5, 9.1, 0.6, [P("The encoded-domain result rests on the ESBMC checks; DeepPoly and MILP "
                                      "outputs are not assumptions inside that proof.", size=12, bold=True,
                                      color=NAVY)])


def s_related(D):
    D.section("Related work and contributions")
    s = D.new(dict(
        time=60, objective="Separate what is inherited from Quadapter from what PreQ-BMC adds; name guarantee types.",
        say=("Before the method, let me be precise about what is ours. From Quadapter we inherit the analysis side: "
             "DeepPoly as the forward abstraction, the MILP backward preimages, and the idea of a layer-wise, "
             "preimage-guided search over formats. What PreQ-BMC adds is the implementation side: we generate C "
             "harnesses that use the deployed integer arithmetic, ESBMC checks every certifying obligation, layer "
             "contracts are composed with explicit inclusion and output-margin proofs, and dense layers are split "
             "into neuron blocks. The related tools prove different kinds of guarantees. QNNVerifier runs ESBMC on an "
             "existing implementation, as one monolithic query, with no format synthesis. CEG4N synthesizes formats "
             "and proves top-1 equivalence between the float and quantized networks. Quadapter proves preimage "
             "containment on its quantization model. So when I compare with them later, I am comparing guarantee "
             "types, not ranking tools."),
        remember="Analysis is inherited from Quadapter; the C-level checking, contracts and blocks are ours.",
        deeper=("QNNVerifier: ESBMC on a pre-existing quantized implementation under uniform precision, monolithic. "
                "CEG4N: counterexample-guided bit-width refinement at the model level. Quadapter: backward preimages "
                "for layer-wise synthesis at the model level. Full table: backup slide 'Related work in detail'.")),
        title="PreQ-BMC adds C-level verification to Quadapter's preimage-guided synthesis")
    heading(s, 0.45, 1.05, 4.2, "Inherited from Quadapter [27]", size=14, color=GREY)
    L.text(s, 0.45, 1.45, 4.2, 1.9, bullets([
        "DeepPoly forward abstraction",
        "MILP backward preimages",
        "Layer-wise, preimage-guided search over formats",
    ], size=13, gap=5), color=GREY)
    heading(s, 5.0, 1.05, 4.55, "Added in PreQ-BMC", size=14)
    L.text(s, 5.0, 1.45, 4.55, 1.9, bullets([
        "Generated C harnesses with the deployed integer arithmetic",
        "ESBMC checks every certifying obligation",
        "Layer contracts with inclusion and output-margin proofs",
        "Block-wise decomposition of dense layers",
    ], size=13, gap=5))
    heading(s, 0.45, 3.25, 9.0, "Related tools prove different guarantees", size=13)
    pairs = [("QNNVerifier [24]", "ESBMC on an existing QNN implementation; one monolithic query; no format synthesis"),
             ("CEG4N [19]", "Format synthesis; top-1 equivalence of the float and quantized networks"),
             ("Quadapter [27]", "Format synthesis; preimage containment on its quantization model"),
             ("PreQ-BMC", "Format synthesis; layer contracts and output margins on the generated C")]
    for i, (k, v) in enumerate(pairs):
        y = 3.62 + i * 0.33
        L.text(s, 0.45, y, 1.75, 0.3, [P(k)], size=12, bold=True, color=NAVY if k == "PreQ-BMC" else TEXT)
        L.text(s, 2.25, y, 7.3, 0.3, [P(v)], size=12)


def s_contrib(D):
    s = D.new(dict(
        time=50, objective="State the research question, the three RQs and the contributions.",
        say=("Our research question is: how can we synthesize fixed-point formats and, at the same time, obtain "
             "formal guarantees about the arithmetic of the generated C? We break it into three questions. RQ1: how "
             "many of the selected input regions can be verified. RQ2: whether block-wise verification reduces query "
             "time or memory compared with a monolithic baseline. RQ3: what accuracy and memory reduction the "
             "synthesized formats give. The contributions follow from that: the methodology that combines "
             "preimage-guided synthesis with checks on generated C, the layer contracts and their composition, the "
             "block-wise strategy, and an implementation evaluated on five networks and three datasets."),
        remember="Three RQs: how many regions verify, what blocks buy, what accuracy and memory cost.",
        deeper=("The RQs are stated in Sec. 4.9 of the paper. RQ1 is answered at the encoded-domain level "
                "(slide 16); RQ2 by the block-size runs (slide 17); RQ3 by Table 2 (slide 18).")),
        title="Three research questions structure the evaluation")
    L.text(s, 0.45, 1.02, 9.1, 0.62, [P("How can we synthesize fixed-point formats while establishing formal "
                                        "guarantees about the arithmetic of the generated C implementation?",
                                        italic=True)], size=15, color=NAVY)
    heading(s, 0.45, 1.85, 4.2, "Research questions", size=14)
    L.text(s, 0.45, 2.25, 4.2, 2.6, [
        P("**RQ1.** What fraction of the selected input regions is verified?", size=13),
        P("**RQ2.** Does block-wise verification reduce query time or memory compared with a monolithic baseline?",
          size=13, space_before=7),
        P("**RQ3.** What accuracy and memory reduction do the synthesized formats achieve?", size=13,
          space_before=7)])
    heading(s, 5.0, 1.85, 4.55, "Contributions", size=14)
    L.text(s, 5.0, 2.25, 4.55, 2.6, [
        P("Preimage-guided format synthesis combined with bit-precise checks of the generated C", size=13,
          number=True),
        P("Layer assume-guarantee contracts and their composition obligations", size=13, space_before=5,
          number=True),
        P("Fixed-size block-wise verification of dense layers", size=13, space_before=5, number=True),
        P("Implementation, evaluated on 5 networks and 3 datasets", size=13, space_before=5, number=True)])


def s_overview(D):
    D.section("Methodology")
    s = D.new(dict(time=55, objective="", say=""),
              title="PreQ-BMC analyzes the source network, synthesizes formats, and verifies the generated C")
    cols = [(0.45, "1  Analyze (float network)", "ana",
             ["DeepPoly: source property on B_{ε}(x_{0})", "MILP: preimage P^{[l]} per layer"]),
            (3.6, "2  Synthesize (per layer)", "ana",
             ["candidate format ζ^{[l]} ∈ Φ", "budget δ^{[l]}, contract target", "generate C harnesses"]),
            (6.75, "3  Verify (ESBMC on C)", "ver",
             ["every neuron-block contract", "composition into layer l+1", "output margins Ψ_{j}, all j ≠ t"])]
    for x, head, kind, items in cols:
        box(s, x, 1.3, 2.8, 1.9, [P(head, size=13, bold=True)] +
            [P(t, size=11, space_before=5) for t in items], kind=kind, size=11)
    L.arrow(s, 3.25, 2.25, 3.6, 2.25, color=NAVY, width=2)
    L.arrow(s, 6.4, 2.25, 6.75, 2.25, color=NAVY, width=2)
    L.poly(s, [(8.15, 3.2), (8.15, 3.5), (5.0, 3.5), (5.0, 3.2)], color=AMBER)
    lab(s, 5.3, 3.52, 2.6, "a check fails: try the next format", size=10, color=AMBER, align="c")
    pill(s, 0.85, 3.95, 2.0, 0.36, "NOT ELIGIBLE", "ne")
    pill(s, 4.0, 3.95, 2.0, 0.36, "INCONCLUSIVE", "inc")
    pill(s, 7.15, 3.95, 2.0, 0.36, "VERIFIED", "ok")
    L.arrow(s, 1.85, 3.2, 1.85, 3.95, color=GREY, width=1.25)
    L.arrow(s, 5.0, 3.62, 5.0, 3.95, color=GREY, width=1.25, dash=True)
    L.arrow(s, 8.15, 3.5, 8.15, 3.95, color=GREEN, width=1.25)
    lab(s, 0.45, 4.36, 2.8, "source property fails", size=10, align="c")
    lab(s, 3.6, 4.36, 2.8, "no candidate format left", size=10, align="c")
    lab(s, 6.75, 4.36, 2.8, "all obligations hold (encoded domain)", size=10, align="c")
    lab(s, 0.45, 4.8, 9.1, "Full flowchart with every branch (Fig. 1 of the paper): backup slide.", size=10, h=0.25)


def b_workflow(D):
    s = D.new(dict(
        time=75, objective="Walk through Fig. 1: the decision points and the failure outcomes.",
        say=("This is the workflow, redrawn from Figure 1 of the paper. We start from the trained network, the "
             "input, the radius and the target class, together with a set of candidate formats. DeepPoly must first "
             "establish the property for the floating-point source; otherwise the region is not eligible. The MILP "
             "preimages give one admissible region per layer. Layer by layer, we pick a candidate format, derive an "
             "error budget, build an integer contract from the preimage, and ask ESBMC to verify every neuron "
             "block. If all blocks verify, the post-activation guarantee becomes the assumption of the next layer. "
             "If not, we try the next candidate; when none is left, the outcome is inconclusive. After the hidden "
             "layers, the output layer has its own proof: the target logit must exceed every competitor. Only then "
             "is the region reported as verified, over the encoded input box. Notice that every failure path "
             "ends in inconclusive or not eligible; the workflow never turns a solver failure into a refutation."),
        remember="A region is verified only when every block, inclusion and output obligation holds.",
        deeper=("Algorithm 1 in the paper is the same loop. Candidates are tried in the order of the format set "
                "Phi; the first format that verifies is kept for that layer. Vacuity: each accepted assumption is "
                "checked for satisfiability (Sec. 4.8).")),
        title="Detailed PreQ-BMC workflow (Fig. 1)")
    yA, yB, yC = 1.7, 2.85, 4.5
    # row A
    box(s, 0.45, yA - 0.28, 1.35, 0.56, ["Inputs: N, x_{0}, ε, t, Φ"], kind="plain")
    box(s, 2.05, yA - 0.28, 1.45, 0.56, ["DeepPoly forward bounds; source robustness"], kind="ana")
    diamond(s, 3.75, yA - 0.41, 1.45, 0.82, "source property holds?")
    box(s, 5.45, yA - 0.28, 1.5, 0.56, ["MILP backward preimages P^{[l]}"], kind="ana")
    box(s, 7.2, yA - 0.28, 1.6, 0.56, ["Initialize A_{in}^{[1]} ← q(B_{ε}(x_{0}))"], kind="con")
    pill(s, 3.95, 0.98, 1.05, 0.24, "NOT ELIGIBLE", "ne")
    L.arrow(s, 1.8, yA, 2.05, yA)
    L.arrow(s, 3.5, yA, 3.75, yA)
    L.arrow(s, 5.2, yA, 5.45, yA)
    lab(s, 5.1, yA - 0.3, 0.45, "YES", size=8, align="c")
    L.arrow(s, 6.95, yA, 7.2, yA)
    L.arrow(s, 4.475, yA - 0.41, 4.475, 1.22)
    lab(s, 4.55, 1.27, 0.4, "NO", size=8)
    L.arrow(s, 8.0, yA + 0.28, 8.0, yB - 0.28)
    # row B (right to left)
    box(s, 7.2, yB - 0.28, 1.6, 0.56, ["Hidden layer l: assume A_{in}^{[l]}"], kind="con")
    box(s, 5.25, yB - 0.35, 1.65, 0.7, ["Candidate ζ^{[l]} ∈ Φ: budget δ^{[l]}, integer contract from P^{[l]}"],
        kind="ana")
    diamond(s, 3.3, yB - 0.475, 1.65, 0.95, "ESBMC: all neuron blocks verified?")
    box(s, 1.6, yB - 0.35, 1.45, 0.7, ["Propagate guarantee to A_{in}^{[l+1]}"], kind="con")
    diamond(s, 0.4, yB - 0.375, 0.95, 0.75, "l < L−1?")
    L.arrow(s, 7.2, yB, 6.9, yB)
    L.arrow(s, 5.25, yB, 4.95, yB)
    L.arrow(s, 3.3, yB, 3.05, yB)
    lab(s, 3.0, yB - 0.3, 0.4, "YES", size=8, align="c")
    L.arrow(s, 1.6, yB, 1.35, yB)
    # loop: next hidden layer
    L.poly(s, [(0.875, yB - 0.375), (0.875, 2.25), (7.55, 2.25), (7.55, yB - 0.28)])
    lab(s, 0.95, 2.03, 1.6, "YES: l ← l + 1", size=8)
    # try next candidate
    box(s, 5.3, 3.55, 1.6, 0.45, ["Try next candidate"], kind="ana")
    L.poly(s, [(4.125, yB + 0.475), (4.125, 3.775), (5.3, 3.775)])
    lab(s, 4.18, 3.36, 0.4, "NO", size=8)
    L.arrow(s, 6.1, 3.55, 6.1, yB + 0.35)
    lab(s, 6.15, 3.27, 1.1, "candidate left", size=8)
    pill(s, 7.3, 3.6, 1.4, 0.34, "INCONCLUSIVE", "inc")
    L.arrow(s, 6.9, 3.775, 7.3, 3.775)
    lab(s, 6.9, 3.53, 0.5, "none", size=8)
    # row C
    L.arrow(s, 0.875, yB + 0.375, 0.875, yC - 0.3)
    lab(s, 0.93, 3.55, 0.4, "NO", size=8)
    box(s, 0.4, yC - 0.3, 1.55, 0.6, ["Output-layer proof: Ψ_{j} for each j ≠ t"], kind="ver")
    diamond(s, 2.2, yC - 0.425, 1.45, 0.85, "all competitors verified?")
    box(s, 3.95, yC - 0.3, 1.75, 0.6, ["Verified fixed-point QNN + certificate"], kind="con")
    pill(s, 6.0, yC - 0.17, 1.1, 0.34, "VERIFIED", "ok")
    pill(s, 2.35, 3.55, 1.15, 0.32, "INCONCLUSIVE", "inc")
    L.arrow(s, 1.95, yC, 2.2, yC)
    L.arrow(s, 3.65, yC, 3.95, yC)
    lab(s, 3.6, yC - 0.3, 0.4, "YES", size=8, align="c")
    L.arrow(s, 5.7, yC, 6.0, yC)
    L.arrow(s, 2.925, yC - 0.425, 2.925, 3.87)
    lab(s, 3.0, 3.9, 0.4, "NO", size=8)
    # legend
    lx, ly = 7.35, 4.2
    box(s, lx, ly, 0.32, 0.17, [""], kind="ana")
    lab(s, lx + 0.4, ly - 0.03, 1.9, "analysis / synthesis (proposes)", size=8)
    box(s, lx, ly + 0.26, 0.32, 0.17, [""], kind="ver")
    lab(s, lx + 0.4, ly + 0.23, 1.9, "ESBMC verification", size=8)
    box(s, lx, ly + 0.52, 0.32, 0.17, [""], kind="con")
    lab(s, lx + 0.4, ly + 0.49, 1.9, "contract / propagation", size=8)
    lab(s, lx, ly + 0.76, 2.2, "Redrawn from Fig. 1 of the paper.", size=8)


def s_semantics(D):
    s = D.new(dict(
        time=55, objective="Explain the deployed affine computation and a layer contract.",
        say=("Each layer uses the kind of format we saw at the start, with its own I and F. The deployed affine computation multiplies integer weights and activations, rescales "
             "with round-half-away-from-zero, adds the bias, and saturates to Q bits; hidden layers then apply ReLU. "
             "A layer contract is a pair: an integer input box and an admissible box for the clamped "
             "pre-activation. The obligation is that every input in the box produces an output inside the "
             "guarantee. Why verify the C? Because the harness and the deployment backend use the same arithmetic "
             "kernel: 128-bit multiply-accumulate, the same rounding, clamp and ReLU, in the same order. So what "
             "ESBMC checks is the arithmetic that is actually exported. One assumption remains: every 128-bit "
             "intermediate must be representable, which a static bound checks for the exported widths."),
        remember="ESBMC checks the same integer kernel that the backend exports.",
        deeper=("Weights and biases are quantized at scale S^[l] = 2^F[l], activations at S^[l-1]; the product has "
                "scale S^[l]S^[l-1], and dividing by 2^F[l-1] restores S^[l] before the bias. The equivalence "
                "argument requires every __int128 intermediate to be representable (Sec. 4.4).")),
        title="The generated C fixes rounding, saturation and operation order, and ESBMC checks it")
    lab(s, 0.45, 1.02, 5.1, "Each layer l has its own format ζ^{[l]} = (I^{[l]}, F^{[l]}); an integer n stands for n · 2^{−F}, "
        "so values lie in [−2^{I}, 2^{I} − 2^{−F}].", size=12, color=TEXT, h=0.5)
    heading(s, 0.45, 1.7, 5.0, "Deployed affine layer (Eq. 5)", size=13)
    eq(s, 0.45, 2.08, 5.1, 0.75, [
        "ẑ_{i}^{[l]} = sat_{Q}( RHAZ( Σ_{k} Ŵ_{ik}^{[l]} â_{k}^{[l−1]},  2^{F[l−1]} ) + b̂_{i}^{[l]} )",
        "â_{i}^{[l]} = max(0, ẑ_{i}^{[l]})      (hidden layers)"], size=14)
    heading(s, 0.45, 3.0, 5.0, "Layer contract (A_{in}^{[l]}, G_{pre}^{[l]}), Eqs. 6–7", size=13)
    eq(s, 0.45, 3.38, 5.1, 0.45, ["∀ â^{[l−1]} ∈ A_{in}^{[l]} :   ẑ^{[l]} ∈ G_{pre}^{[l]}"], size=15)
    lab(s, 0.45, 3.95, 5.1, "RHAZ(n, d): n / d rounded half away from zero.  sat_{Q}(v): clamp v to [−2^{Q−1}, 2^{Q−1} − 1].",
        size=10, h=0.3)
    # right column
    heading(s, 5.85, 1.02, 3.7, "Why verify the C program?", size=14)
    L.text(s, 5.85, 1.42, 3.7, 3.6, bullets([
        "Harness and backend instantiate the **same C kernel**: __int128 multiply–accumulate, RHAZ rescaling, "
        "bias, signed clamp, ReLU, in the same order.",
        "Rounding direction, clamp before ReLU and operation order are part of what is checked.",
        "ESBMC shows Assum^{[l]} ∧ ¬Guar^{[l]} is unsatisfiable (Eq. 12).",
        "Assumption: every __int128 intermediate is representable.",
    ], size=12, gap=7))


def s_synthesis(D):
    s = D.new(dict(
        time=60, objective="Show what forward and backward analyses provide and why composition is needed.",
        say=("The forward and backward analyses play different roles. Forward, DeepPoly tells us which activations "
             "are reachable. Backward, the MILP preimage tells us which activations are good enough: any state "
             "inside it keeps the floating-point suffix safe. We cannot use the preimage directly as a contract, "
             "because quantization moves the computation. So we derive a per-neuron error budget delta and shrink "
             "the preimage by delta on both sides; if a coordinate becomes empty, the candidate is rejected before "
             "ESBMC runs. The bottom of the slide is composition. ESBMC checks each layer from its assumption to its "
             "guarantee, and the guarantee must be contained in the next assumption. A verified layer contract on "
             "its own says nothing about the class; we need the whole chain, including the output-margin proof."),
        remember="Layer contracts become a robustness result only through the inclusions and the output proof.",
        deeper=("By construction T ⊕ [-δ, δ] ⊆ P whenever T is nonempty (Sec. 4.3). The budget covers weight "
                "quantization, rescaling and bias rounding, and error inherited from earlier layers; ReLU does not "
                "increase it because it is 1-Lipschitz.")),
        title="Backward preimages give each layer a contract target")
    # forward/backward diagram
    bx, bw = 1.5, 2.15
    box(s, bx, 1.1, bw, 0.46, ["Input region B_{ε}(x_{0})"], kind="plain", size=11)
    box(s, bx, 1.9, bw, 0.46, ["Hidden-layer region"], kind="plain", size=11)
    box(s, bx, 2.7, bw, 0.46, ["Safe output region O"], kind="plain", size=11)
    for y0, y1 in ((1.33, 2.13), (2.13, 2.93)):
        L.poly(s, [(bx + bw, y0), (bx + bw + 0.35, y0), (bx + bw + 0.35, y1), (bx + bw, y1)], color=GREEN, width=1.5)
        L.poly(s, [(bx, y1), (bx - 0.35, y1), (bx - 0.35, y0), (bx, y0)], color=NAVY, width=1.5)
    lab(s, bx + bw + 0.42, 1.55, 0.85, "Forward DeepPoly", size=10, color=GREEN, bold=True, h=0.4)
    lab(s, 0.3, 1.55, 0.78, "Backward MILP", size=10, color=NAVY, bold=True, h=0.4, align="r")
    L.text(s, 5.0, 1.05, 4.55, 2.3, [
        P("**Forward:** DeepPoly over-approximates the activations reachable from B_{ε}(x_{0}) and checks the float "
          "source property.", size=12),
        P("**Backward:** MILP gives P^{[l]} ⊆ (f^{[l+1:L]})^{−1}(O): any state in P^{[l]} keeps the float suffix safe.",
          size=12, space_before=6),
        P("**Contract target:** shrink P^{[l]} = [p^{−}, p^{+}] by the error budget δ^{[l]}:", size=12, space_before=6)])
    eq(s, 5.0, 2.55, 4.55, 0.4, ["T^{[l]} = [ p^{−} + δ^{[l]},  p^{+} − δ^{[l]} ]   (empty ⇒ reject)"], size=13)
    lab(s, 5.0, 2.95, 4.55, "p^{±} and δ^{[l]} in integer units of scale 2^{F[l]}", size=10, h=0.25)
    lab(s, 0.45, 3.45, 9.1, "ESBMC then checks  ẑ^{[l]} ∈ T^{[l]} ⊕ [−δ^{[l]}, δ^{[l]}],  i.e. the integer preimage box; "
        "an empty T^{[l]} rejects the format before any query.", size=12, color=TEXT, h=0.5)
    lab(s, 0.45, 4.15, 9.1, "The preimage only guides the search: soundness comes from the ESBMC checks of the next "
        "slide, not from the MILP solution.", size=11, color=GREY, h=0.5)
def s_composition(D):
    s = D.new(dict(time=55, objective="", say=""),
              title="Layer contracts compose because each verified output box is the next layer's assumption")
    xs = [0.45, 2.35, 4.25, 6.15, 8.05]
    labels = [("A_{in}^{[1]}", "con"), ("layer 1: ESBMC", "ver"), ("A_{in}^{[2]}", "con"), ("… layer L−1", "ver"),
              ("output: Ψ_{j}", "ver")]
    for x, (t_, k) in zip(xs, labels):
        box(s, x, 1.2, 1.5, 0.55, [t_], kind=k, size=12)
    for a_, b_ in zip(xs[:-1], xs[1:]):
        L.arrow(s, a_ + 1.5, 1.475, b_, 1.475, color=NAVY)
    rows = [("Checked by ESBMC, per neuron:", "ẑ^{[l]}(A_{in}^{[l]}) ⊆ G_{pre}^{[l]} ∩ E^{[l]}"),
            ("Next assumption (built from it):", "A_{in}^{[l+1]} = ρ(G_{pre}^{[l]} ∩ E^{[l]}) ⊇ ρ(ẑ^{[l]}(A_{in}^{[l]}))"),
            ("Output margins, then:", "Ψ_{j} for all j ≠ t   ⇒   ∀ â ∈ A_{in}^{[1]}:  N̂(â)_{t} > N̂(â)_{j}")]
    for k_, (lead, formula) in enumerate(rows):
        y = 2.15 + k_ * 0.62
        L.text(s, 0.45, y, 2.85, 0.45, [P(lead)], size=12, bold=True, color=NAVY, anchor="m")
        eq(s, 3.3, y, 6.25, 0.45, [formula], size=15, anchor="m")
    L.text(s, 0.45, 4.15, 9.1, 0.95, [
        P("E^{[l]}: affine enclosure proposed in Python and asserted in the same harness; the next harness is "
          "generated with exactly A_{in}^{[l+1]}.", size=11, color=TEXT),
        P("Paper Eq. 8 (G_{act}^{[l]} ⊆ A_{in}^{[l+1]}) is the rule without tightening; with tightening the "
          "next box is this smaller intersection.", size=10, color=GREY, space_before=3)])


def s_blocks(D):
    s = D.new(dict(
        time=60, objective="Explain block-wise verification and why it keeps the full obligation.",
        say=("Dense layers can make a single query large, so we split the output neurons of a layer into disjoint "
             "blocks of at most beta neurons. With ten neurons, beta equal to five gives two queries, two gives five, "
             "and one gives ten. Every block uses the complete layer assumption and the same fixed-point format. "
             "Because the blocks partition the outputs and share the same quantified input domain, verifying all "
             "blocks is equivalent to verifying the whole layer obligation. No neuron is dropped, and no block gets "
             "its own format. The trade-off: smaller blocks give smaller formulas but more solver calls. Each "
             "block query in the first MNIST layer still sees all 784 inputs, so the block size bounds the number of "
             "output neurons per query, not its fan-in."),
        remember="Blocks split the query, not the obligation.",
        deeper=("Universal quantification distributes over conjunction, so the equivalence in Eq. (13) needs only "
                "that the blocks cover every output index and share the input domain. β = 0 means one query for "
                "the whole hidden layer; for a 10-neuron layer β = 10 has the same cardinality.")),
        title="Block-wise decomposition preserves the layer obligation while reducing query size")
    L.text(s, 0.45, 1.08, 4.15, 3.0, bullets([
        "Split the m output neurons of a hidden layer into disjoint blocks of at most β neurons.",
        "Each block is one ESBMC query with the **complete** assumption A_{in}^{[l]} and the **same** format ζ^{[l]}.",
        "The blocks cover every output neuron: the layer obligation is split, not weakened.",
        "Smaller blocks: smaller formulas, more calls.",
    ], size=13, gap=7))
    rows = [(5, "β = 5:  2 queries"), (2, "β = 2:  5 queries"), (1, "β = 1:  10 queries")]
    d, step, gg = 0.24, 0.3, 0.09
    for k, (beta, text_) in enumerate(rows):
        y = 1.15 + k * 0.95
        lab(s, 4.85, y, 4.0, text_, size=12, color=NAVY, bold=True, h=0.26)
        x = 4.95
        for g in range(10 // beta):
            gx = x
            for _ in range(beta):
                L.shape(s, x, y + 0.38, d, d, fill=WHITE, line=NAVY, kind="oval", line_w=1.0)
                x += step
            L.shape(s, gx - 0.05, y + 0.32, beta * step - (step - d) + 0.1, d + 0.12, fill=None, line=GREEN,
                    line_w=1.25, dash=True, radius=0.06)
            x += gg
    lab(s, 4.85, 4.0, 4.7, "Example: a 10-neuron hidden layer. Every query assumes the same A_{in}^{[l]}.",
        size=10, h=0.3)
    heading(s, 0.45, 4.12, 4.0, "Equivalence (Eq. 13)", size=12)
    eq(s, 0.45, 4.42, 9.1, 0.5, ["∀ â ∈ A_{in}^{[l]}: ⋀_{i=1..m} G_{i}^{[l]}(â)   ⇔   ⋀_{r=1..K} ∀ â ∈ A_{in}^{[l]}: ⋀_{i∈B}_{r} G_{i}^{[l]}(â)"],
       size=15, align="c")


def s_setup(D):
    D.section("Experimental setup")
    s = D.new(dict(
        time=45, objective="Give the benchmark, tools and limits; keep MNIST 100 outside the denominator.",
        say=("We evaluated five fully connected ReLU networks on Iris, Seeds and MNIST, with 26 local regions around "
             "16 model and sample centres. ESBMC 7.11 runs with Z3 in bit-vector mode, full loop unwinding and "
             "unwinding assertions; CBC computes the MILP preimages and relational cuts. Each ESBMC query had 300 "
             "seconds and 20 gibibytes, on an Intel Core Ultra 7 155H machine. The main results use block size two. "
             "A 100-neuron MNIST network was run once as an exploratory case, and I keep it outside the 26 regions. "
             "Longer limits, up to 1800 seconds, were used only to study timeouts."),
        remember="26 regions, 16 centres, 5 networks; MNIST 100 is a separate exploratory run.",
        deeper=("Longer limits of 900–1800 s were used only to study timeout escalation. MNIST radii are in raw "
                "pixel units. Shared models, samples and radii reduce confounding in the tool comparison.")),
        title="The evaluation covers 26 regions on five small fully connected ReLU networks")
    rows = [["Network", "Shape", "Regions", "Samples and L∞ radii"],
            ["Iris 10x10", "4→10→10→3", "10", "samples 0–9, ε = 0.01"],
            ["Seeds 15", "7→15→3", "3", "sample 13, ε ∈ {0.001, 0.005, 0.01}"],
            ["MNIST 10", "784→10→10", "5", "sample 3, raw ε ∈ {0.25, 0.5, 1, 2, 4}"],
            ["MNIST 10x10", "784→10→10→10", "5", "sample 3, same five radii"],
            ["MNIST 25", "784→25→10", "3", "samples 3, 2228, 9389; ε = 0.25"],
            ["Total", "5 networks", "**26**", "16 model/sample centres"]]
    L.table(s, 0.45, 1.1, 6.05, rows, [1.15, 1.35, 0.85, 2.7], row_h=0.4, size=11, header_fill=NAVY,
            align=["l", "l", "c", "l"], bold_cols=(0,))
    lab(s, 0.45, 4.0, 6.05, "Exploratory, reported separately: MNIST 100 (784→100→10), one region, sample 3, ε = 0.25.",
        size=11, color=GREY, h=0.45)
    heading(s, 6.75, 1.05, 2.8, "Tools and limits", size=14)
    L.text(s, 6.75, 1.45, 2.8, 3.4, bullets([
        "ESBMC 7.11.0, Z3 in bit-vector mode, full unwinding with unwinding assertions",
        "CBC for MILP preimages and relational cuts",
        "Intel Core Ultra 7 155H",
        "Per query: 300 s, 20 GiB",
        "Block size β = 2 in the main table",
    ], size=12, gap=6))


def s_outcomes(D):
    D.section("Results")
    s = D.new(dict(
        time=60, objective="State the 26/26 result and exactly what it covers.",
        say=("For all 26 regions, ESBMC discharged every hidden-layer block, every inclusion between layers and every "
             "output-margin obligation: ten Iris, three Seeds and thirteen MNIST regions. What these proofs cover is "
             "the encoded integer input box. The generated C takes integer inputs; the real input region is encoded "
             "into that box before the C runs. Showing that the box contains the encoding of every real-valued input "
             "in the region is a separate step that we have not yet validated. Formally, we prove that for every "
             "integer input in the box, the target logit beats every competitor; the missing step is that the box "
             "contains the encoding of every real input. So I read 26 out of 26 as verified "
             "contracts over the encoded domain, not as robustness for every real input. I will come back to "
             "exactly what is and is not established in a moment."),
        remember="26/26 regions: all contract, inclusion and output-margin obligations hold over the encoded integer input box.",
        deeper=("The denominator is the 26 regions, not the 156 block-size and ablation executions derived from them. "
                "If asked about the paper's 1/10: backup slide 'The earlier 1/10 deployed-transfer result'. It is the earlier MNIST sample-3 campaign: MNIST 10 and 10x10, five radii each; "
                "1 certified, 9 inconclusive, none refuted. The same ten model/sample/radius regions are among the 26 "
                "in the current campaign, so the two numbers are different pipeline revisions, not a paired result.")),
        title="All 26 encoded-domain contract sets were verified (RQ1)")
    L.shape(s, 0.45, 1.08, 4.4, 2.15, fill=WHITE, line=CARD_LINE, kind="rect")
    L.text(s, 0.65, 1.17, 4.0, 0.32, [P("Encoded-domain contracts")], size=14, bold=True, color=NAVY)
    L.text(s, 0.65, 1.55, 4.0, 0.85, [P("26 / 26")], size=44, bold=True, color=GREEN, anchor="m")
    L.text(s, 0.65, 2.45, 4.0, 0.7, [P("regions verified: Iris 10/10, Seeds 3/3, MNIST 13/13 (16 centres)")],
           size=12)
    L.shape(s, 5.15, 1.08, 4.4, 2.15, fill=WHITE, line=CARD_LINE, kind="rect")
    L.text(s, 5.35, 1.17, 4.0, 0.32, [P("What the 26 proofs cover")], size=14, bold=True, color=NAVY)
    L.text(s, 5.35, 1.55, 4.05, 1.65, [
        P("**Proved,** by the composed contracts:", size=12),
        P("∀ â ∈ A_{in}^{[1]}:  N̂(â)_{t} > N̂(â)_{j},  j ≠ t", size=13, font=MATH, space_before=2),
        P("A_{in}^{[1]}: integer box from the quantized endpoints of B_{ε}(x_{0}).", size=11, space_before=2),
        P("**Not yet shown:** q(B_{ε}(x_{0})) ⊆ A_{in}^{[1]} for the deployed encoder q.", size=12,
          space_before=5)])
    L.text(s, 0.45, 3.42, 9.1, 1.7, bullets([
        "Denominator: 26 regions (16 model/sample centres), not the 156 block-size and ablation executions.",
        "Every counted obligation is an ESBMC result on generated C; DeepPoly and MILP outputs are never counted "
        "as proofs.",
    ], size=13, gap=6))


def s_blocksize(D):
    s = D.new(dict(
        time=65, objective="Present the block-size evidence and its limits.",
        say=("These plots are our scalability evidence. For MNIST sample 3 at raw epsilon 0.25, reducing the block "
             "size from five to one lowered the maximum hidden-query time from 68.5 to 2.6 seconds, and the sampled "
             "memory of the solver process tree from 610 to 190 mebibytes. The same trend appears for the 25- and "
             "100-neuron networks. Two cautions: these are the largest individual queries, not total runtime, and "
             "each point is a single run. For MNIST 10 the whole pipeline went from about 209 to 101 seconds, while "
             "the number of ESBMC calls grew from 14 to 22. The monolithic controls ran under longer limits, so we "
             "do not report a controlled speed-up against them. What the data support is narrower and still useful: "
             "on these fully connected networks, smaller blocks keep every individual solver query small."),
        remember="β 5 → 1 on MNIST 10: largest hidden query 68.5 s → 2.6 s and 610 → 190 MiB; whole pipeline 209.2 s → 100.8 s.",
        deeper=("Monolithic control (β = 0): 454.1 s max query under a 1200 s limit; β = 10: 378.3 s under 900 s "
                "(Table 4). MNIST 100: 109.6 s → 3.9 s and 611 → 191 MiB. RSS is a sampled process-tree maximum "
                "per ESBMC query, in MiB = 2^20 bytes.")),
        title="Smaller blocks reduced the largest hidden query in the evaluated networks (RQ2)")
    rows = read_csv("figure_block_cost.csv")
    series_t, series_m = [], []
    for model in ("MNIST 10", "MNIST 25", "MNIST 100"):
        pts = sorted((int(r["beta"]), float(r["max_hidden_query_s"]), float(r["peak_hidden_query_mib"]))
                     for r in rows if r["model"] == model)
        name = model + (" (exploratory)" if model == "MNIST 100" else "")
        series_t.append((name, [(b, t) for b, t, _ in pts]))
        series_m.append((name, [(b, m) for b, _, m in pts]))
    cols, mk = [NAVY, GREEN, AMBER], ["circle", "square", "triangle"]
    lab(s, 0.45, 1.1, 4.5, "(a) Maximum hidden-query time (s, log scale)", size=11, color=TEXT, bold=True)
    L.xy_chart(s, 0.4, 1.35, 4.55, 2.85, series_t, cols, mk, "Block size β", "seconds", 0, 6, 1, 200,
               log_y=True, y_major=10, labels_for=(0,), label_pos="b", y_format="0")
    lab(s, 5.05, 1.1, 4.5, "(b) Sampled process-tree RSS (MiB)", size=11, color=TEXT, bold=True)
    L.xy_chart(s, 5.0, 1.35, 4.55, 2.85, series_m, cols, mk, "Block size β", "MiB", 0, 6, 0, 700,
               y_major=100, labels_for=(0,), label_pos="a", label_fmt="0")
    L.text(s, 0.45, 4.3, 9.1, 0.85, [
        P("**Per query (charts):** largest hidden-contract query of each run; one run per point, 300 s limit, "
          "MNIST sample 3, raw ε = 0.25. In (b) the three curves coincide.", size=12),
        P("**Whole pipeline (Table 4, MNIST 10, β 5 → 1):** 209.2 s → 100.8 s, while ESBMC calls rose 14 → 22.",
          size=12, space_before=4)])


def s_accuracy(D):
    s = D.new(dict(
        time=50, objective="Report accuracy and keep nominal savings separate from real memory.",
        say=("On accuracy, the generated C reached between 89.00 and 91.31 percent on the full test sets of the five "
             "networks. The selected widths would correspond to 59.6 to 78.4 percent fewer bits than float32 if the "
             "parameters were packed at those widths. That is a nominal estimate: the current C backend stores "
             "parameters in int64 arrays and computes with 128-bit intermediates, so it does not realize these "
             "savings. And the memory on the previous slide is the verifier's memory, not the model's. Packing "
             "parameters at the selected widths would be a different C artifact, and it would need its own checks."),
        remember="Accuracy 89.00–91.31 %; 59.6–78.4 % is a nominal packed estimate, not a measured saving.",
        deeper=("Accuracy is mean ± sample SD across the region-specific QNN configurations, not across training "
                "runs. Per-network reductions are the means in data/cohort_summary.csv; the paper reports only the "
                "range. The generated C matched the Python fixed-point reference on all full test splits.")),
        title="Selected formats kept 89–91 % C accuracy; the memory savings are nominal (RQ3)")
    cs = {r["model"]: r for r in read_csv("cohort_summary.csv")}
    import json
    red = {m: json.loads(cs[m]["nominal_packed_saving_pct"])["mean"] for m in cs}
    rows = [["Network", "Selected Q^{[l]} per layer", "C accuracy (%)", "Nominal reduction*"],
            ["Iris 10x10", "7–10 / 11–15 / 6–8", "89.00 ± 3.16", f"{red['Iris 10x10']:.1f} %"],
            ["Seeds 15", "7 / 6–7", "90.48 ± 0.00", f"{red['Seeds 15']:.1f} %"],
            ["MNIST 10", "12–13 / 8", "89.72 ± 0.03", f"{red['MNIST 10']:.1f} %"],
            ["MNIST 10x10", "13 / 13–14 / 8", "89.90 ± 0.01", f"{red['MNIST 10x10']:.1f} %"],
            ["MNIST 25", "10–13 / 7–8", "91.31 ± 0.36", f"{red['MNIST 25']:.1f} %"]]
    L.table(s, 0.45, 1.1, 5.7, rows, [1.2, 1.75, 1.35, 1.4], row_h=0.42, size=11, header_fill=NAVY,
            align=["l", "l", "r", "r"], bold_cols=(0,))
    lab(s, 0.45, 3.7, 5.7, "Full test split; mean ± sample SD over the region-specific configurations.  "
        "*Mean nominal packed-parameter reduction vs. float32.", size=10, h=0.5)
    items = [("Nominal packed parameters", "59.6–78.4 % fewer bits than float32: an estimate from the selected widths."),
             ("Generated C representation", "Parameters in int64_t arrays, intermediates in __int128: these savings "
                                            "are not realized by the current backend."),
             ("Verification RSS (RQ2)", "Memory of the ESBMC process tree, unrelated to deployed model size.")]
    y = 1.1
    for head, body in items:
        L.text(s, 6.45, y, 3.1, 0.3, [P(head)], size=13, bold=True, color=NAVY)
        L.text(s, 6.45, y + 0.32, 3.1, 0.85, [P(body)], size=12)
        y += 1.28


def s_comparison(D):
    s = D.new(dict(
        time=55, objective="Position against Quadapter and CEG4N fairly; mention the cut ablation.",
        say=("For four MNIST cases we ran all three tools. PreQ-BMC verified its encoded C contracts, Quadapter "
             "verified preimage containment in about seven seconds, and CEG4N timed out on top-1 equivalence. These "
             "tools prove different things: PreQ-BMC targets the integer C semantics, Quadapter its quantization "
             "model, and CEG4N equivalence between the float and quantized networks. Budgets differ, and the Keras "
             "and ONNX models were not checked tensor by tensor. So this table supports positioning, not a ranking. "
             "We also ran a relational-cut ablation: with cuts disabled, the same 26 contracts and the same formats "
             "were obtained, and cut validation took 82.3 percent of ESBMC time. In this evaluation, cuts did not "
             "increase the number of certified regions."),
        remember="Different properties, different budgets: positioning, not ranking.",
        deeper=("Compatibility adapters change only each tool's interface and output format. Median cuts-on/off "
                "runtime ratios: 4.87 (MNIST 10), 5.79 (MNIST 25), 7.73 (MNIST 10x10). Twenty pairs share a "
                "source revision and six do not, so timing differences are not attributed only to cuts.")),
        title="Quadapter, CEG4N and PreQ-BMC prove different properties, so times do not rank them")
    rows = [["Network", "Sample", "PreQ-BMC: encoded C contract", "Quadapter: preimage", "CEG4N: top-1 equivalence"],
            ["MNIST 10", "3", "Verified / 117.4 s", "Verified / 6.9 s", "Timeout / 1209.9 s"],
            ["MNIST 25", "2228", "Verified / 571.1 s", "Verified / 6.9 s", "Timeout / 1209.5 s"],
            ["MNIST 25", "3", "Verified / 1174.3 s", "Verified / 6.9 s", "Timeout / 1208.8 s"],
            ["MNIST 25", "9389", "Verified / 1702.4 s", "Verified / 8.0 s", "Timeout / 1222.3 s"]]
    L.table(s, 0.45, 1.08, 9.1, rows, [1.2, 0.8, 2.6, 2.1, 2.4], row_h=0.36, size=11, header_fill=NAVY,
            align=["l", "c", "l", "l", "l"], bold_cols=(0,))
    lab(s, 0.45, 2.92, 9.1, "Raw ε = 0.25. Tool-native outcome / elapsed wall time. Different proof obligations, "
        "budgets and precision searches; Keras/ONNX tensor identity not established.", size=10, h=0.45)
    heading(s, 0.45, 3.45, 4.4, "What the comparison supports", size=13)
    L.text(s, 0.45, 3.8, 4.4, 1.3, bullets([
        "A capability claim: PreQ-BMC checks the generated integer C.",
        "Not a ranking by time: each tool proves a different property.",
    ], size=12, gap=4))
    heading(s, 5.1, 3.45, 4.45, "Relational-cut ablation (26 pairs, β = 2)", size=13)
    L.text(s, 5.1, 3.8, 4.45, 1.3, bullets([
        "Cuts off: same 26 contracts, same formats ζ^{[l]}.",
        "Cut validation: 82.3 % of recorded ESBMC time.",
        "No increase in certified regions from cuts.",
    ], size=12, gap=4))


def s_scope(D):
    s = D.new(dict(
        time=70, objective="State precisely what the 26 proofs establish, what they do not, and what is trusted.",
        say=("Let me put the proof boundary on one slide. What is established, for all 26 regions: every hidden-layer "
             "block maps its encoded input box into its contract; every guarantee lies inside the next layer's "
             "assumption; and the target logit beats every competitor over the encoded input box. Each of these is "
             "an ESBMC result on generated C that uses the same integer kernel as the exported backend. What is not "
             "yet established: first, that the encoded box contains the encoding of every real-valued input in the "
             "region; the input quantizer runs before the C, and that coverage needs its own validation. Second, "
             "anything about larger or convolutional networks. Third, the compiled binary: we verify C semantics, "
             "not the compiler or the hardware. And so there is no end-to-end guarantee for a deployed system yet. "
             "Finally, what we trust: ESBMC and Z3, the harness generator, and the 128-bit range bound."),
        remember="Established: encoded-domain contracts, composition and output margins on generated C. Not yet: real-input coverage.",
        deeper=("The exported C entry point is qnn_forward_fixed(const int64_t* input, int64_t* output): it takes "
                "integer-encoded inputs. DeepPoly, MILP and CBC are untrusted proposers; a bad proposal can make a "
                "check fail, not make a false VERIFIED. Backup: 'Limitations and trusted assumptions'.")),
        title="The 26 results hold over the encoded input box, not yet for every real input")
    heading(s, 0.45, 1.05, 4.3, "Established for all 26 regions", size=14, color=GREEN)
    L.text(s, 0.45, 1.45, 4.3, 2.6, bullets([
        "Hidden-layer contracts: every neuron block maps the encoded input box into its guarantee.",
        "Composition: each guarantee lies inside the next layer's assumption.",
        "Output: the target logit exceeds every competitor over the encoded input box.",
        "All checked by ESBMC on generated C that uses the backend's integer kernel.",
    ], size=13, gap=6))
    L.arrow(s, 4.95, 1.1, 4.95, 3.95, color=CARD_LINE, width=1.0, head=False)
    heading(s, 5.2, 1.05, 4.35, "Not yet established", size=14, color=AMBER)
    L.text(s, 5.2, 1.45, 4.35, 2.6, bullets([
        "Input-encoding coverage: q(B_{ε}(x_{0})) ⊆ A_{in}^{[1]} for the deployed encoder (box endpoints are computed in float32).",
        "Scalability beyond small fully connected ReLU networks.",
        "Correctness of the compiled binary, compiler and hardware.",
        "An end-to-end guarantee for a deployed system.",
    ], size=13, gap=6))
    L.text(s, 0.45, 4.25, 9.1, 0.75, [
        P("**Trusted, not proved by ESBMC:** ESBMC 7.11.0 and Z3; the harness generator (harness and backend share "
          "the kernel helpers); every __int128 intermediate is representable. DeepPoly and MILP only propose.",
          size=12)], color=GREY)


def s_conclusion(D):
    D.section("Conclusions")
    s = D.new(dict(
        time=55, objective="Close with three takeaways, the main limitations and the next steps.",
        say=("Three takeaways. First, bit-precise checking of generated fixed-point C contracts with ESBMC was "
             "feasible for the networks we evaluated: all 26 regions, over the encoded input box. Second, layer "
             "contracts become a region-level result only through the composition and output-margin proofs; that "
             "structure is what lets us check one layer, and one block, at a time. Third, smaller neuron blocks "
             "reduced the largest hidden query from 68.5 to 2.6 seconds on MNIST 10. The limitations are the ones on "
             "the previous slide: the encoded input box, small fully connected networks with single timing runs, and "
             "memory savings that the current C does not realize. Next, we want to validate the input encoding, "
             "make relational cuts cheaper and more useful, move to larger networks and CNNs, and repeat the timing "
             "measurements on the exported code."),
        remember="Encoded-domain contracts verified on small FC ReLU networks; smaller blocks cut the largest queries."),
        title="Conclusions: what the evidence supports")
    cols = [(0.45, 3.0, "Key takeaways", NAVY, [
                P("ESBMC-checked fixed-point C contracts were feasible for the evaluated networks: 26/26 regions over "
                  "the encoded input box.", size=13, number=True),
                P("Contracts give a region-level result only through composition and output-margin proofs.", size=13,
                  number=True, space_before=6),
                P("Smaller neuron blocks cut the largest hidden query: 68.5 s → 2.6 s, 610 → 190 MiB (MNIST 10).",
                  size=13, number=True, space_before=6)]),
            (3.7, 2.75, "Limitations", AMBER, bullets([
                "Encoded input box only; real-input coverage not validated.",
                "Small fully connected ReLU networks; single timing runs.",
                "Nominal memory savings not realized by the int64 C backend.",
            ], size=13, gap=7)),
            (6.75, 2.8, "Future work", NAVY, bullets([
                "Validate the deployed input-encoding coverage.",
                "Cheaper relational cuts that add coverage.",
                "Larger networks and CNN architectures.",
                "Repeated timing runs on the exported C.",
            ], size=13, gap=7))]
    for x, w, head, col, paras in cols:
        heading(s, x, 1.05, w, head, size=15, color=col)
        L.text(s, x, 1.47, w, 3.5, paras)


def s_questions(D):
    s = D.new(dict(time=10, objective="", say=""), chrome=False)
    L.picture(s, SBC, 0.55, 0.6, h=1.6).name = "SBC logo"
    L.text(s, 2.2, 0.75, 7.3, 0.7, [P("Thank you. Questions?")], size=32, bold=True, color=NAVY)
    L.text(s, 2.2, 1.5, 7.3, 0.85, [P("Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural "
                                      "Networks")], size=15)
    L.text(s, 2.2, 2.35, 7.3, 0.7, [P("João Victor L. de Souza · souza.joao@ufam.edu.br", size=14),
                                    P("Co-author addresses: backup slide “Author contacts”", size=11, color=GREY,
                                      space_before=3)])
    L.text(s, 0.55, 3.55, 8.2, 1.4, [
        P("Acknowledgements", size=12, bold=True, color=NAVY),
        P("CETELI and the Department of Electrical Engineering, Federal University of Amazonas (UFAM). Financed in part "
          "by CAPES, Brazil (Finance Code 001), and by Instituto Serrapilheira (Grant R-2401-46686).", size=11,
          space_before=3)], color=GREY)
    L.picture(s, LOGO, 9.55 - 0.65 * LOGO_RATIO, 4.45, h=0.65).name = "UFAM logo"
    L.text(s, 0.55, 5.0, 6.0, 0.3, [P(EVENT)], size=9, color=GREY)


def b_earlier(D):
    s = D.new(dict(NB, objective="Provenance of the paper's 1/10 deployed-transfer result.",
                   say=("The 1/10 in Sec. 5.3 of the paper comes from the earlier MNIST campaign on sample 3, run with an "
                        "earlier pipeline revision. It is reported separately and is not a subset of the 26-region cohort."),
                   deeper=("Documented in the earlier manuscript version and in the results-revision notes "
                           "(reviewer map: 'previous MNIST 1/10'). The raw run reports of that campaign were not found on "
                           "the external disk on 2026-11-22. The current campaign covers the same ten model/sample/radius "
                           "regions and records encoded-domain contract evidence for all of them; the two are not a "
                           "paired comparison.")),
              title="The earlier 1/10 deployed-transfer result")
    rows = [["Earlier campaign (MNIST sample 3)", "Radii (raw ε)", "Outcome"],
            ["MNIST 10 (784→10→10)", "0.25", "Certified (deployed-transfer)"],
            ["MNIST 10 (784→10→10)", "0.5, 1, 2, 4", "Margin-inconclusive (4)"],
            ["MNIST 10x10 (784→10→10→10)", "0.25, 0.5, 1, 2, 4", "Layer-inconclusive (5)"],
            ["Total", "10 regions", "**1 certified, 9 inconclusive, 0 refuted**"]]
    L.table(s, 0.45, 1.08, 9.1, rows, [3.4, 2.3, 3.4], row_h=0.42, size=12, header_fill=NAVY, bold_cols=(0,))
    L.text(s, 0.45, 3.35, 9.1, 1.7, bullets([
        "Earlier pipeline revision than the 26-region cohort (Table 2); reported in Sec. 5.3 of the paper.",
        "The same ten model/sample/radius regions are in the current cohort, where their encoded-domain contracts "
        "verified; the two results are not a paired comparison.",
        "Inconclusive means no compositional certificate within the configured bounds, not a counterexample.",
    ], size=13, gap=6))


def b_related(D):
    s = D.new(dict(NB, objective="Full related-work table (Table 1 of the paper).",
                   say="Use only if asked about related work; this is Table 1 of the paper."),
              title="Related work in detail")
    rows = [["Work", "Primary focus", "Analysis level", "Main contribution"],
            ["Cordeiro et al. [6]", "Verification semantics", "Model and program", "NN verification as a programming-language challenge"],
            ["Hashemi et al. [12]", "Bit precision", "Empirical", "Compares floating-point, fixed-point and binary representations"],
            ["Baranowski et al. [2]", "Fixed-point verification", "Bit-precise arithmetic", "SMT theory of fixed-point arithmetic (rounding, overflow)"],
            ["QNNVerifier [24]", "Implementation verification", "Quantized program", "ESBMC on a pre-existing QNN implementation"],
            ["CEG4N [19]", "Quantization synthesis", "Model", "Counterexample-guided bit-width synthesis"],
            ["Quadapter [27]", "Preimage-guided synthesis", "Layer-wise model", "Backward preimages for scalable synthesis"],
            ["QNNRepair [25]", "Post-quantization repair", "Quantized model", "Repairs violations in a quantized network"],
            ["QA-IBP [16]", "Robust QNN training", "Abstract model", "Quantization-aware interval bound propagation"],
            ["PreQ-BMC", "Deployment-aware synthesis + verification", "Bit-precise C", "Preimage synthesis, contract composition, block-wise BMC"]]
    L.table(s, 0.45, 1.05, 9.1, rows, [1.7, 2.2, 1.6, 3.6], row_h=0.38, size=10, header_fill=NAVY, bold_cols=(0,))


def b_algorithm(D):
    s = D.new(dict(NB, objective="Algorithm 1 and the role of the preimage step.",
                   say=("Algorithm 1 is the workflow of slide 11. Lines 1–2 are inherited from Quadapter; lines 4–15 "
                        "are the bit-precise part. MILP output is never a certificate on its own."),
                   deeper=("DeepPoly and MILP encodings are those of Zhang et al. [27]; the paper does not restate them. "
                           "If DeepPoly cannot establish the source property, the region is NOT_ELIGIBLE.")),
              title="Algorithm 1 and the preimage step")
    code = ["Require: N, x0, ε, t, Φ",
            " 1: DeepPoly bounds; if source robustness fails → Not_Eligible",
            " 2: {P^[l]} ← MILP backward preimages",
            " 3: A_in^[1] ← q(B_ε(x0))",
            " 4: for l = 1 .. L−1:",
            " 5:   for ζ^[l] ∈ Φ:",
            " 6:     δ^[l] ← error budget; integer contract from P^[l]",
            " 7:     verify all neuron blocks with ESBMC",
            " 8:     if verified: propagate guarantee to A_in^[l+1]; break",
            "10:   if no format verifies → Inconclusive",
            "12: for j ≠ t: verify Ψ_j : ŷ_t > ŷ_j with ESBMC",
            "14:   if not established → Inconclusive",
            "16: return Verified"]
    L.shape(s, 0.45, 1.05, 6.0, 3.95, fill="F7F8FA", line=CARD_LINE, kind="rect")
    L.text(s, 0.6, 1.15, 5.8, 3.8, [P(c) for c in code], size=10, font=MONO)
    heading(s, 6.7, 1.05, 2.85, "Preimage (inherited)", size=13)
    L.text(s, 6.7, 1.42, 2.85, 3.6, bullets([
        "DeepPoly: forward over-approximation; source-property prerequisite.",
        "MILP: from the safe output region O, a region P^{[l]} ⊆ (f^{[l+1:L]})^{−1}(O) per layer.",
        "Forward = reachable; backward = sufficient.",
        "DeepPoly checks the source prerequisite; MILP guides synthesis; ESBMC verifies the C obligations.",
    ], size=12, gap=5))


def b_budget(D):
    s = D.new(dict(NB, objective="Error-budget equations (Eqs. 9–11).",
                   say=("The budget bounds how far the fixed-point computation can move from the float computation "
                        "at each neuron, so that a guarantee proved around the deflated target stays inside the "
                        "preimage."),
                   deeper=("Term 1: weight quantization. Term 2 (+1): rescaling and bias quantization in output "
                           "units. Term 3: error inherited from the previous layer. ReLU is 1-Lipschitz, so it does "
                           "not increase the bound.")),
              title="Derived implementation-error budget")
    eq(s, 0.45, 1.15, 9.1, 0.55, ["δ_{i}^{[l]} = ⌈ Σ_{k} M_{k} / (2 S^{[l−1]}) ⌉ + 1 + ⌈ (S^{[l]} / S^{[l−1]}) Σ_{k} "
                                  "|W_{ik}^{[l]}| δ_{k}^{[l−1]} ⌉        (Eq. 9)"], size=16, align="c")
    eq(s, 0.45, 1.85, 9.1, 0.45, ["S^{[l]} = 2^{F[l]},    M_{k} = max | â_{k}^{[l−1]} | over A_{in}^{[l]}        (Eq. 10)"],
       size=15, align="c")
    eq(s, 0.45, 2.45, 9.1, 0.45, ["T^{[l]} = [ p^{−} + δ^{[l]},  p^{+} − δ^{[l]} ]        (Eq. 11)"], size=16, align="c")
    L.text(s, 0.45, 3.2, 9.1, 1.9, bullets([
        "First term: weight quantization. Second (+1): rescaling and bias quantization. Third: error inherited from "
        "the previous layer.",
        "By construction T^{[l]} ⊕ [−δ^{[l]}, δ^{[l]}] ⊆ P^{[l]} whenever T^{[l]} is nonempty; empty in any "
        "coordinate ⇒ reject the candidate.",
        "The harness asserts ẑ^{[l]} ∈ T^{[l]} ⊕ [−δ^{[l]}, δ^{[l]}], which equals the integer box P^{[l]} = [⌊S^{[l]}p^{−}⌋, ⌈S^{[l]}p^{+}⌉] when T^{[l]} is nonempty.",
    ], size=13, gap=6))


def b_harness(D):
    s = D.new(dict(NB, objective="Show what a generated hidden-layer harness checks.",
                   say=("This is a simplified excerpt of a generated block harness for MNIST 10, layer 0, two "
                        "neurons, format Q = 13, F = 8. It computes sign-aware interval endpoints with the deployed "
                        "kernel and asserts the contract."),
                   deeper=("For an affine map over a box the sign-aware endpoints are attained; RHAZ division by a "
                           "positive denominator, bias addition and clamp are monotone, so checking the endpoints "
                           "covers the whole box (Sec. 4.4). Output-competitor harnesses quantify nondeterministic "
                           "inputs. Full harnesses are in the artifact.")),
              title="A generated block harness (excerpt)")
    code = [
        "for (int i = 0; i < LAYER_SIZE; ++i) {        /* neurons of this block */",
        "  __int128 s_lb = 0, s_ub = 0;",
        "  for (int j = 0; j < INPUT_SIZE; ++j) {      /* sign-aware interval MAC */",
        "    long long w = weights[i][j];",
        "    s_lb = mac_i128(s_lb, w, (w >= 0) ? in_lo[j] : in_hi[j]);",
        "    s_ub = mac_i128(s_ub, w, (w >= 0) ? in_hi[j] : in_lo[j]);",
        "  }",
        "  __int128 lb = div_round_half_away_from_zero_i128(s_lb, 256) + biases[i];",
        "  __int128 ub = div_round_half_away_from_zero_i128(s_ub, 256) + biases[i];",
        "  clamp_bounds_to_signed_range(&lb, &ub, TOTAL_BITS);   /* Q = 13 */",
        "  __ESBMC_assert(lb >= target_lo[i] - delta[i] &&",
        "                 ub <= target_hi[i] + delta[i], \"layer contract\");",
        "}"]
    L.shape(s, 0.45, 1.05, 9.1, 3.25, fill="F7F8FA", line=CARD_LINE, kind="rect")
    L.text(s, 0.6, 1.13, 8.9, 3.15, [P(c) for c in code], size=11, font=MONO)
    lab(s, 0.45, 4.38, 9.1, "Simplified from layers/blocks/layer_0_block_0_n0_2_Q13_F8.c (MNIST 10, β = 2, raw ε = 0.25). "
        "Checked with ESBMC 7.11.0, Z3 bit-vectors, full unwinding and unwinding assertions.", size=10, h=0.45)
    lab(s, 0.45, 4.8, 9.1, "The deployment backend uses the same helpers: mac_i128, div_round_half_away_from_zero_i128, "
        "clamp_to_signed_range_i128.", size=10, h=0.3)


def b_block_proof(D):
    s = D.new(dict(NB, objective="Formal justification of block-wise decomposition.",
                   say="The equivalence only uses that the blocks partition the outputs and share the input domain.",
                   deeper=("What would break it: a block with its own, smaller input domain, a missing output index, "
                           "or a different format per block. None of these is allowed.")),
              title="Why block-wise verification is sound")
    eq(s, 0.45, 1.15, 9.1, 0.5, ["∀ â ∈ A_{in}^{[l]}: ⋀_{i=1..m} G_{i}^{[l]}(â)  ⇔  ⋀_{r=1..K} ∀ â ∈ A_{in}^{[l]}: ⋀_{i∈B}_{r} G_{i}^{[l]}(â)   (Eq. 13)"],
       size=14, align="c")
    L.text(s, 0.45, 1.9, 9.1, 3.1, bullets([
        "B_{1}, …, B_{K} are disjoint and cover {1, …, m}: every output neuron is in exactly one block.",
        "Every block uses the same quantified domain A_{in}^{[l]} and the same format ζ^{[l]}.",
        "∀ distributes over ∧, so the conjunction of the block proofs is the layer proof.",
        "Each neuron's output depends only on the layer input, not on other outputs of the same layer.",
        "Not allowed: a smaller domain per block, a missing neuron, a different format per block.",
    ], size=14, gap=7))


def b_cuts(D):
    s = D.new(dict(NB, objective="Relational refinement and validated cuts (Eqs. 14–15).",
                   say=("Boxes forget correlations between neurons. A cut is a linear inequality over the previous "
                        "layer's activations, validated over the quantized input domain before it is used."),
                   deeper="A cut enters an assumption only after its prefix harness returns VERIFIED (Sec. 4.6)."),
              title="Relational refinement and validated cuts")
    L.text(s, 0.45, 1.05, 9.1, 0.9, bullets([
        "Cartesian activation boxes may contain combinations no input can reach; a query can then fail spuriously.",
        "PreQ-BMC may add directional cuts and verifies each over the quantized input domain first:",
    ], size=13, gap=5))
    eq(s, 0.45, 2.05, 9.1, 0.45, ["C_{h}^{−} ≤ D_{h}^{⊤} â^{[l−1]} ≤ C_{h}^{+}        (Eq. 14)"], size=16, align="c")
    eq(s, 0.45, 2.6, 9.1, 0.45, ["∀ x̂ ∈ X̂ :   C_{h}^{−} ≤ D_{h}^{⊤} â^{[l−1]}(x̂) ≤ C_{h}^{+}        (Eq. 15)"],
       size=16, align="c")
    L.text(s, 0.45, 3.3, 9.1, 1.7, bullets([
        "A validated cut excludes no reachable deployed hidden state, so it does not weaken the verified property.",
        "Cost: cut validation took 82.3 % of recorded ESBMC time in the completed matrix.",
        "Effect here: no extra certified regions (see the ablation slide).",
    ], size=13, gap=6))


def b_output(D):
    s = D.new(dict(NB, objective="Output-layer obligations (Eqs. 16–17).",
                   say=("The last hidden contract does not establish the class. A cheap interval check may settle a "
                        "competitor; otherwise ESBMC proves the margin directly."),
                   deeper=("Failure of Eq. (16) is not a violation: the two extrema may come from different hidden "
                           "vectors. Only Eq. (17) decides.")),
              title="Output-layer verification obligations")
    heading(s, 0.45, 1.05, 9.0, "Interval check per competitor j ≠ t (sufficient, not necessary)", size=13)
    eq(s, 0.45, 1.42, 9.1, 0.45, ["G_{t}^{−} − δ_{t}  >  G_{j}^{+} + δ_{j}        (Eq. 16)"], size=16, align="c")
    heading(s, 0.45, 2.05, 9.0, "ESBMC obligation for every unresolved competitor", size=13)
    eq(s, 0.45, 2.42, 9.1, 0.45, ["Ψ_{j} ≡ ∀ â^{[L−1]} ∈ A_{in}^{[L]} ∩ C_{cuts} :   ŷ_{t}(â^{[L−1]}) > ŷ_{j}(â^{[L−1]})"
                                  "        (Eq. 17)"], size=16, align="c")
    L.text(s, 0.45, 3.15, 9.1, 1.9, bullets([
        "Eq. 16 can fail without a violation: the two extrema may come from different hidden vectors.",
        "Verifying Ψ_{j} for every j ≠ t closes the assume-guarantee chain.",
        "C_{cuts}: conjunction of formally validated relational cuts only.",
    ], size=13, gap=6))


def b_table2(D):
    s = D.new(dict(NB, objective="Full Table 2 of the paper.",
                   say="Table 2 of the paper, with MNIST 100 separated as the exploratory run.",
                   deeper=("Runtime brackets are [Q1, Q3]. MNIST 100: one run in the timeout-escalation campaign; "
                           "its 9 relational-cut validation queries timed out, which the paper does not report.")),
              title="Benchmarks, formats and runtimes (Table 2)")
    rows = [["Network", "Shape", "Contracts", "Selected Q^{[l]}", "C acc. (%)", "Runtime (s) [Q1, Q3]"],
            ["Iris 10x10", "4→10→10→3", "10/10", "7–10 / 11–15 / 6–8", "89.00 ± 3.16", "8.1 [7.4, 8.8]"],
            ["Seeds 15", "7→15→3", "3/3", "7 / 6–7", "90.48 ± 0.00", "3.8 [3.8, 4.0]"],
            ["MNIST 10", "784→10→10", "5/5", "12–13 / 8", "89.72 ± 0.03", "411 [390, 1899]"],
            ["MNIST 10x10", "784→10→10→10", "5/5", "13 / 13–14 / 8", "89.90 ± 0.01", "2763 [2756, 2764]"],
            ["MNIST 25", "784→25→10", "3/3", "10–13 / 7–8", "91.31 ± 0.36", "1174 [873, 1438]"],
            ["MNIST 100 (exploratory)", "784→100→10", "1/1", "12 / 8", "97.70", "3637.7"]]
    L.table(s, 0.45, 1.08, 9.1, rows, [1.85, 1.45, 0.9, 1.6, 1.25, 2.05], row_h=0.42, size=11, header_fill=NAVY,
            align=["l", "l", "c", "l", "r", "r"], bold_cols=(0,), group_rows=())
    lab(s, 0.45, 4.15, 9.1, "β = 2 and 300 s per query. Contracts: verified encoded-domain contracts / configured "
        "regions. MNIST 100 is a single exploratory run and is not part of the 26-region denominator.", size=10, h=0.5)


def b_table4(D):
    s = D.new(dict(NB, objective="Full block-size comparison including monolithic controls (Table 4).",
                   say=("Smaller blocks lowered the maximum hidden-query time and memory. The two controls ran under "
                        "longer limits, so their runtime ratio is not a controlled speed-up."),
                   deeper=("β = 0 is one query for the whole hidden layer (monolithic per layer, not whole-network). "
                           "For this 10-neuron layer β = 10 has the same cardinality.")),
              title="Block-size controls (Table 4)")
    rows = [["Decomposition", "β", "Limit (s)", "Pipeline (s)", "Max query (s)", "RSS (MiB)", "Calls"],
            ["1-neuron blocks", "1", "300", "100.8", "2.6", "190", "22"],
            ["2-neuron blocks", "2", "300", "117.4", "8.9", "332", "17"],
            ["5-neuron blocks", "5", "300", "209.2", "68.5", "610", "14"],
            ["One 10-neuron block", "10", "900", "447.8", "378.3", "1091", "13"],
            ["Full hidden layer", "0", "1200", "529.0", "454.1", "1089", "13"]]
    L.table(s, 0.45, 1.08, 9.1, rows, [2.2, 0.6, 1.05, 1.3, 1.45, 1.3, 1.2], row_h=0.42, size=12, header_fill=NAVY,
            align=["l", "c", "r", "r", "r", "r", "r"], bold_cols=(0,))
    lab(s, 0.45, 3.75, 9.1, "MNIST 10, sample 3, raw ε = 0.25; all rows have verified encoded contracts. Single runs. "
        "Max query and RSS: largest hidden-contract query and sampled process-tree memory. Calls: all ESBMC "
        "invocations.", size=11, h=0.7)
    lab(s, 0.45, 4.5, 9.1, "The 900 s and 1200 s controls come from a different campaign: their runtime ratio to "
        "the matrix runs is not a controlled speed-up.", size=11, color=TEXT, h=0.5)


def b_ablation(D):
    s = D.new(dict(NB, objective="Relational-cut ablation in numbers.",
                   say="The cuts did not change the outcome and dominated solver time.",
                   deeper=("Query counts come from the artifact query ledger (data/query_stages.csv), not from the "
                           "paper text. A cut whose validation timed out is not used as an assumption.")),
              title="Relational-cut ablation")
    stages = {r["property"]: r for r in read_csv("query_stages.csv")}
    import json

    def st(k):
        d = json.loads(stages[k]["statuses"])
        return ", ".join(f"{v} {s_}" for s_, v in d.items())
    rows = [["Query family (completed matrix)", "Calls", "Statuses", "ESBMC time"],
            ["Relational-cut validation", stages["relational_cut_validation"]["calls"], st("relational_cut_validation"),
             f"{float(stages['relational_cut_validation']['esbmc_time_pct']):.1f} %"],
            ["Hidden-layer contracts (blocks)", stages["preimage"]["calls"], st("preimage"),
             f"{float(stages['preimage']['esbmc_time_pct']):.1f} %"],
            ["Output-margin competitors", stages["output_margin_competitor"]["calls"], st("output_margin_competitor"),
             f"{float(stages['output_margin_competitor']['esbmc_time_pct']):.1f} %"],
            ["Vacuity sentinels (expected to fail)", stages["vacuity_sentinel"]["calls"], st("vacuity_sentinel"),
             f"{float(stages['vacuity_sentinel']['esbmc_time_pct']):.1f} %"]]
    L.table(s, 0.45, 1.08, 9.1, rows, [3.0, 0.9, 3.7, 1.5], row_h=0.4, size=11, header_fill=NAVY,
            align=["l", "r", "l", "r"], bold_cols=(0,))
    L.text(s, 0.45, 3.25, 9.1, 1.8, bullets([
        "26 region-matched pairs at β = 2: same encoded-contract count, identical formats ζ^{[l]} with cuts on and off.",
        "Median cuts-on / cuts-off runtime ratio: 4.87 (MNIST 10), 5.79 (MNIST 25), 7.73 (MNIST 10x10).",
        "20 pairs share a source revision, 6 do not; no CEGAR refinement round was recorded.",
    ], size=13, gap=6))


def b_baselines(D):
    s = D.new(dict(NB, objective="Details of the Quadapter and CEG4N comparison.",
                   say="Each tool's Verified means something different; the table names the property.",
                   deeper=("Adapters change only the interface and output format. The export did not establish "
                           "tensor-by-tensor identity between the Keras and ONNX models.")),
              title="Quadapter and CEG4N: what each result means")
    rows = [["Tool", "Verified means", "Object analysed", "In the 4 MNIST cases"],
            ["PreQ-BMC", "Encoded C contracts and output margins hold (integer C semantics)", "Generated C harnesses",
             "4 Verified, 117–1702 s"],
            ["Quadapter [27]", "Abstract reachable sets lie within MILP preimages", "Quantization model",
             "4 Verified, 6.9–8.0 s"],
            ["CEG4N [19]", "Top-1 equivalence of float and quantized networks over the region", "Network pair (ONNX)",
             "4 Timeout, 1208.8–1222.3 s"]]
    L.table(s, 0.45, 1.08, 9.1, rows, [1.45, 3.5, 1.85, 2.3], row_h=0.55, size=11, header_fill=NAVY, bold_cols=(0,))
    L.text(s, 0.45, 3.45, 9.1, 1.6, bullets([
        "Same models, samples and L∞ radii; different proof obligations, budgets and precision searches.",
        "Keras/ONNX tensor identity was not established by the export.",
        "Supports positioning and capability claims, not general comparative superiority.",
    ], size=13, gap=6))


def b_limits(D):
    s = D.new(dict(NB, objective="Limitations and what remains trusted.",
                   say="These are the assumptions behind a VERIFIED result and the scope of the evaluation.",
                   deeper=("The equivalence between harness and backend relies on shared kernel helpers and on every "
                           "__int128 intermediate being representable. The proof is about C semantics, not the "
                           "compiled binary.")),
              title="Limitations and trusted assumptions")
    heading(s, 0.45, 1.05, 4.4, "Scope of the evidence", size=14)
    L.text(s, 0.45, 1.42, 4.4, 3.6, bullets([
        "Small fully connected ReLU networks; no CNNs, larger networks or other activations.",
        "Encoded integer input box; real-input encoding coverage not validated.",
        "One timing observation per configuration.",
        "Nominal packed savings are estimates; the C stores int64_t.",
    ], size=12, gap=6))
    heading(s, 5.1, 1.05, 4.45, "Trusted, not proved by ESBMC", size=14)
    L.text(s, 5.1, 1.42, 4.45, 3.6, bullets([
        "ESBMC 7.11.0 and Z3 (bit-vector mode).",
        "The harness generator: harness and backend share the kernel helpers.",
        "Every __int128 intermediate is representable.",
        "C compiler and hardware are outside the guarantee.",
        "The Python construction of the first input box (float32 endpoints).",
        "DeepPoly checks the source prerequisite; MILP only guides synthesis.",
    ], size=12, gap=6))


def b_contacts(D):
    s = D.new(dict(NB, objective="Author contact addresses as printed in the paper.", say="Reference only."),
              title="Author contacts")
    rows = [["Author", "Affiliation (paper)", "E-mail (paper)"],
            ["João Victor L. de Souza", "UFAM; Sidia Institute", "souza.joao@ufam.edu.br"],
            ["Janislley O. de Sousa", "UFAM; Sidia Institute", "janislley.sousa@ufam.edu.br"],
            ["Iury V. de Bessa", "UFAM", "iurybessa@ufam.edu.br"],
            ["Eddie B. L. Filho", "UFAM; TPV Technology", "eddie.filho@tpv-tech.com"],
            ["Lucas C. Cordeiro", "UFAM; University of Manchester", "lucascordeiro@ufam.edu.br"]]
    L.table(s, 0.45, 1.1, 9.1, rows, [2.6, 3.0, 3.5], row_h=0.45, size=13, header_fill=NAVY, bold_cols=(0,))


def b_refs(D):
    D.section("References")
    s = D.new(dict(NB, objective="References cited on the slides.", say="Reference list."), title="References")
    refs = [
        "[2] M. Baranowski et al. An SMT theory of fixed-point arithmetic. IJCAR 2020.",
        "[6] L. C. Cordeiro et al. Neural network verification is a programming language challenge. ESOP 2025.",
        "[12] S. Hashemi et al. Understanding the impact of precision quantization on the accuracy and energy of NNs. DATE 2017.",
        "[16] M. Lechner et al. Quantization-aware interval bound propagation for certifiably robust QNNs. AAAI 2023.",
        "[19] J. B. P. Matos Jr. et al. CEG4N: counter-example guided neural network quantization refinement. FoMLAS/NSV 2022.",
        "[22] D. Schumacher et al. rcbc: COIN CBC MILP solver bindings. R package, 2024.",
        "[23] G. Singh et al. An abstract domain for certifying neural networks (DeepPoly). POPL 2019.",
        "[24] X. Song et al. QNNVerifier: verifying neural networks using SMT-based model checking. arXiv:2111.13110, 2021.",
        "[25] X. Song et al. QNNRepair: quantized neural network repair. SEFM 2023.",
        "[27] Y. Zhang et al. Certified quantization strategy synthesis for neural networks (Quadapter). FM 2024.",
        "M. R. Gadelha et al. ESBMC v6.0: verifying C programs using k-induction and invariant inference. TACAS 2019.",
    ]
    L.text(s, 0.45, 1.05, 9.1, 4.0, [P(r, space_before=4 if i else 0) for i, r in enumerate(refs)], size=11)


# ==================================================================== build
def notes_markdown(D) -> str:
    main = [n for n in D.notes if not n["backup"]]
    total = sum(n["time"] for n in main)
    out = ["# LADC 2026: speaker notes (v4, Assertion–Evidence)", "",
           f"Deck: `{OUT.name}`. Main slides: {len(main)}; planned narration {total // 60} min {total % 60:02d} s, "
           "for the 20-minute main-track slot (plus 5 minutes of questions). Backup slides have no planned time.",
           "", "Durations are estimates at roughly 135–145 words per minute, plus time to point at figures. "
           "On slides with equations, the last section is a presenter reference for the notation; it is not "
           "meant to be read aloud.", ""]
    for n in D.notes:
        head = f"## Slide {n['number']}: {n['title']}" + (" (backup)" if n["backup"] else f" ({n['time']} s)")
        out += [head, "", (f"**Main message.** {n['objective']}" if not n["backup"] else f"**Goal.** {n['objective']}"),
                "", n["say"], ""]
        if not n["backup"]:
            out += [f"_Narration: {len(n['say'].split())} words._", ""]
            if n.get("transition"):
                out += [f"**Transition.** {n['transition']}", ""]
            if n.get("qualify"):
                out += [f"**Qualification.** {n['qualify']}", ""]
        if n.get("remember"):
            out += [f"**Main result.** {n['remember']}", ""]
        if n.get("deeper"):
            out += [f"**If asked.** {n['deeper']}", ""]
        if n.get("eqref"):
            out += [f"**{EQ_HEADING}**", ""] + [f"- {sym}: {desc}" for sym, _, desc in n["eqref"]] + [""]
    return "\n".join(out)


def clean_package(path, n_slides):
    """Replace template leftovers: app.xml (fonts, slide titles, company), theme names."""
    import re, shutil, tempfile, zipfile
    app = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
           '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
           'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
           '<Application>Microsoft Office PowerPoint</Application><PresentationFormat>On-screen Show (16:9)'
           f'</PresentationFormat><Slides>{n_slides}</Slides><Notes>{n_slides}</Notes><HiddenSlides>0</HiddenSlides>'
           '<ScaleCrop>false</ScaleCrop><LinksUpToDate>false</LinksUpToDate><SharedDoc>false</SharedDoc>'
           '<HyperlinksChanged>false</HyperlinksChanged><AppVersion>16.0000</AppVersion></Properties>')
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pptx").name
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "docProps/app.xml":
                data = app.encode()
            elif item.filename.startswith("ppt/theme/") and item.filename.endswith(".xml"):
                data = re.sub(rb'(<a:(?:theme|clrScheme|fontScheme|fmtScheme)\b[^>]*?\bname=")[^"]*(")',
                              rb'\1LADC 2026\2', data)
            zout.writestr(item, data)
    shutil.move(tmp, path)


def main():
    D = Deck()
    for f in (s_title, s_agenda, s_why_quantize, s_decision, s_robustness, s_bridge, s_roles, s_related, s_contrib,
              s_overview, s_semantics, s_synthesis, s_composition, s_blocks, s_setup, s_outcomes, s_blocksize,
              s_accuracy, s_comparison, s_scope, s_conclusion, s_questions,
              b_notation, b_decision, b_workflow, b_earlier, b_related, b_algorithm, b_budget, b_harness,
              b_block_proof, b_cuts, b_output, b_table2, b_table4, b_ablation, b_baselines, b_limits, b_contacts,
              b_refs):
        f(D)
    L.add_sections(D.prs, D.sections)
    D.prs.core_properties.title = "Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural Networks"
    D.prs.core_properties.author = "João Victor L. de Souza et al."
    D.prs.core_properties.subject = "LADC 2026"
    cp = D.prs.core_properties
    cp.keywords = "LADC 2026; quantized neural networks; formal verification; ESBMC"
    cp.last_modified_by = "João Victor L. de Souza"
    cp.revision = 1
    cp.category = ""
    cp.comments = ""
    import datetime as _dt
    cp.created = cp.modified = _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0, tzinfo=None)
    D.prs.save(str(OUT))
    clean_package(OUT, D.number)
    NOTES_MD.write_text(notes_markdown(D), encoding="utf-8")
    main_ = [n for n in D.notes if not n["backup"]]
    print(f"wrote {OUT.name}: {D.number} slides, {len(main_)} main, "
          f"{sum(n['time'] for n in main_)} s planned")
    for n in main_:
        w = len(n["say"].split())
        print(f"  {n['number']:2d} {n['time']:3d}s {w:4d}w ~{w / 2.3:4.0f}s  {n['title']}")


if __name__ == "__main__":
    main()

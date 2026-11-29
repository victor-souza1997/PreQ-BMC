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

import ladc_lib as L
from ladc_lib import (AMBER, AMBER_TINT, CARD, CARD_LINE, GREEN, GREEN_TINT, GREY, LIGHT, MATH, MONO, NAVY,
                      TEXT, WHITE, P)

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]
TEMPLATE = REPO / "docs/ssv2026/Powering_AI_at_the_Edge_GCCE_2026_Original_Template.pptx"
VERSION = "final"
OUT = ROOT / f"LADC2026_PreQ-BMC_UFAM_{VERSION}.pptx"
NOTES_MD = ROOT / "SPEAKER_NOTES_LADC2026.md"
LOGO = ROOT / "assets/ufam_logo.png"
DATA = ROOT / "data"
LOGO_RATIO = 845 / 1100          # width / height of assets/ufam_logo.png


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
        self.sections: list[tuple[str, list]] = []
        self.notes: list[dict] = []
        self.number = 0
        self.backup = False

    def section(self, name):
        if name == "Backup":
            self.backup = True
        self.sections.append((name, []))

    def new(self, notes: dict, title=None, chrome=True):
        s = self.prs.slides.add_slide(self.blank)
        self.sections[-1][1].append(s)
        self.number += 1
        if self.backup and title and title != "References":
            title = "Backup: " + title
        if title:
            L.text(s, 0.45, 0.26, 8.45, 0.62, [P(title)], size=22 if len(title) <= 50 else 19, bold=True,
                   anchor="m", name="Title")
        if chrome:
            L.picture(s, LOGO, 9.55 - 0.5 * LOGO_RATIO, 0.27, h=0.5).name = "UFAM logo"
            L.text(s, 0.45, 5.23, 6.0, 0.22, [P("J. V. L. de Souza et al. · LADC 2026")], size=8, color=GREY,
                   anchor="m", name="Footer")
            L.slide_number(s, 8.95, 5.23, 0.6, 0.22, self.number)
        t = notes.get("time", 0) if not self.backup else 0
        parts = [f"[{t} s] Goal: {notes['objective']}" if t else f"Goal: {notes['objective']}",
                 notes["say"]]
        if notes.get("remember"):
            parts.append(f"Main result: {notes['remember']}")
        if notes.get("deeper"):
            parts.append(f"If asked: {notes['deeper']}")
        L.set_notes(s, "\n\n".join(parts))
        self.notes.append(dict(notes, time=t, number=self.number, title=title or notes.get("title", ""),
                               backup=self.backup))
        return s


# ==================================================================== main slides
def s_title(D):
    D.section("Title")
    s = D.new(dict(
        time=25, title="Title",
        objective="Introduce the work, the group and the question.",
        say=("Hello, everyone. I am João Victor de Souza, from the Federal University of Amazonas. This is joint "
             "work with Janislley de Sousa, Iury Bessa, Eddie Filho and Lucas Cordeiro. Our question: when we quantize "
             "a neural network and generate C code for it, can we prove properties of that C code, and not only of "
             "the model we started from?"),
        remember="We verify the generated fixed-point C, not only the trained model."), chrome=False)
    L.picture(s, LOGO, 7.85, 0.55, h=2.0).name = "UFAM logo"
    L.text(s, 0.55, 0.62, 6.6, 0.3, [P("LADC 2026")], size=13, bold=True, color=NAVY)
    L.text(s, 0.55, 1.05, 6.9, 1.55, [P("Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized "
                                        "Neural Networks")], size=26, bold=True, anchor="t")
    L.text(s, 0.55, 2.9, 8.9, 0.62, [
        P("João Victor L. de Souza^{1,2}, Janislley O. de Sousa^{1,2}, Iury V. de Bessa^{1}, "
          "Eddie B. L. Filho^{1,3}, Lucas C. Cordeiro^{1,4}")], size=15)
    L.text(s, 0.55, 3.55, 8.9, 0.95, [
        P("^{1} Federal University of Amazonas (UFAM), Manaus, Brazil"),
        P("^{2} Sidia Institute of Science and Technology, Manaus, Brazil   ^{3} TPV Technology, Manaus, Brazil"),
        P("^{4} University of Manchester, Manchester, United Kingdom")], size=11, color=GREY)
    L.text(s, 0.55, 4.75, 8.9, 0.3, [P("Universidade Federal do Amazonas · Manaus, Amazonas, Brazil")],
           size=12, bold=True, color=NAVY)


def s_agenda(D):
    s = D.new(dict(
        time=15, objective="Show the structure of the talk.",
        say=("I will start with the motivation and the background we need, then present the methodology and the "
             "experimental setup, discuss the results, and finish with conclusions and future work.")),
        title="Agenda")
    items = ["Introduction and motivation", "Background", "Proposed methodology", "Experimental setup",
             "Results and discussion", "Conclusions and future work"]
    for i, it in enumerate(items):
        y = 1.2 + i * 0.6
        L.text(s, 1.2, y, 0.6, 0.45, [P(f"{i + 1}")], size=24, bold=True, color=NAVY, anchor="m", align="r")
        L.text(s, 2.0, y, 6.0, 0.45, [P(it)], size=18, anchor="m")


def s_motivation(D):
    D.section("Introduction")
    s = D.new(dict(
        time=55, objective="Show that quantization changes what the program computes.",
        say=("Quantization replaces floating-point values with fixed-point integers. That reduces memory and "
             "arithmetic cost, which is why it is common in embedded inference. But it is not a neutral change: "
             "rounding, rescaling, saturation and finite-width accumulation change what the program computes. "
             "Here is a small illustrative example with two fractional bits. In floating point the score is plus "
             "0.02, so the input goes to class A. After quantization, the integer accumulator gives minus 2, and "
             "rescaling with round-half-away-from-zero gives minus 1, which is minus 0.25. The sign flips, and so "
             "does the decision. So a guarantee proved for the floating-point network, or for an idealized "
             "quantized model, does not automatically hold for the deployed program."),
        remember="A guarantee for the model is not a guarantee for the generated C.",
        deeper=("The example is constructed by hand for the slide; it is not taken from the experiments. Format "
                "<I, F> = <1, 2>, so Q = 4 bits, resolution 0.25, range [-2.0, 1.75]. Weights and inputs are "
                "rounded with RHAZ; the product carries scale 2^4 and is rescaled by 2^2 as in Eq. (5).")),
        title="1. Motivation: quantization changes the program")
    L.text(s, 0.45, 1.1, 4.45, 3.9, bullets([
        "Embedded inference is limited by memory, energy and arithmetic; quantization helps with all three.",
        "But rounding, rescaling, saturation, finite-width accumulation and operation order change the computation.",
        "The deployed QNN may differ from the float network **and** from the idealized quantized model.",
        "A robustness guarantee for the model does not automatically carry over to the generated program.",
    ], size=14, gap=8))
    heading(s, 5.2, 1.08, 4.3, "Illustrative example (not from the experiments)", size=12)
    lab(s, 5.2, 1.4, 4.3, "Score y = w_{1}x_{1} + w_{2}x_{2};  class A if y > 0.  I = 1 integer bit, F = 2 fractional bits (step 0.25).",
        size=11, color=TEXT, h=0.42)
    rows = [["", "Real value", "Fixed-point integer (value)"],
            ["w_{1}", "0.30", "1   (0.25)"],
            ["w_{2}", "−0.20", "−1   (−0.25)"],
            ["x_{1}", "1.00", "4   (1.00)"],
            ["x_{2}", "1.40", "6   (1.50)"],
            ["y", "0.30·1.00 − 0.20·1.40 = **+0.02**", "1·4 − 1·6 = −2;  RHAZ(−2 / 4) = **−1**  (−0.25)"],
            ["Class", "**A**", "**B**"]]
    L.table(s, 5.2, 1.9, 4.35, rows, [0.62, 1.55, 2.18], row_h=0.34, size=11, header_fill=NAVY,
            align=["l", "l", "l"])
    lab(s, 5.2, 4.42, 4.35, "RHAZ: round half away from zero, so −0.5 → −1. The sign of y flips.", size=11,
        color=GREY, h=0.42)


def s_background_fv(D):
    D.section("Background")
    s = D.new(dict(
        time=40, objective="Contrast testing with formal verification over a region.",
        say=("Testing runs selected inputs and checks the outputs. It is very useful, but it covers only the points "
             "we tried. Formal verification asks a different question: does a property hold for every input in a "
             "specified region? Here the region is an L-infinity ball of radius epsilon around an input, and the "
             "property is local robustness: the target class keeps the largest score for every input in the ball. "
             "The answer is only as good as the model of the program and the stated assumptions. That is why, in "
             "this work, the model is the generated C code itself."),
        remember="Verification covers the whole region, under a stated program model and assumptions.",
        deeper=("The ball is clipped to the valid input domain (Sec. 2.3); q(·) includes input clipping and "
                "quantization, so the property is stated on the quantized network applied to q(x).")),
        title="2. Background: testing vs. formal verification")
    # left: testing
    heading(s, 0.45, 1.05, 4.3, "Testing")
    reg = L.shape(s, 0.55, 1.5, 1.9, 1.6, fill=WHITE, line=LIGHT, kind="rect")
    for (dx, dy) in [(0.35, 0.3), (1.2, 0.45), (0.7, 0.95), (1.5, 1.2), (0.3, 1.25), (1.05, 0.75)]:
        L.shape(s, 0.55 + dx, 1.5 + dy, 0.1, 0.1, fill=NAVY, kind="oval")
    lab(s, 0.55, 3.15, 1.9, "selected inputs only", size=10, align="c")
    L.text(s, 2.65, 1.5, 2.1, 1.9, bullets([
        "Runs chosen inputs and checks the outputs.",
        "Finds errors; cannot show their absence.",
    ], size=13), )
    # right: verification
    heading(s, 5.1, 1.05, 4.4, "Formal verification")
    L.shape(s, 5.2, 1.5, 1.9, 1.6, fill=CARD, line=NAVY, kind="rect")
    L.shape(s, 6.1, 2.25, 0.1, 0.1, fill=NAVY, kind="oval")
    lab(s, 5.2, 1.52, 1.9, "B_{ε}(x_{0})", size=11, color=NAVY, align="c")
    lab(s, 5.2, 3.15, 1.9, "every input in the region", size=10, align="c")
    L.text(s, 7.3, 1.5, 2.25, 1.9, bullets([
        "Proves a property for **all** inputs of a region.",
        "Relative to a program model and stated assumptions.",
    ], size=13))
    heading(s, 0.45, 3.6, 9.0, "Target property: local robustness of the quantized network N̂ (Eq. 4)", size=13)
    eq(s, 0.45, 3.98, 9.1, 0.5, ["∀ x ∈ B_{ε}(x_{0}):   N̂(q(x))_{t}  >  N̂(q(x))_{j}    for all  j ≠ t"],
       size=18, align="c")
    lab(s, 0.45, 4.55, 9.1, "B_{ε}(x_{0}) = {x : ‖x − x_{0}‖_{∞} ≤ ε};  q includes input clipping and quantization;  "
        "t is the target class.", size=11, align="c", h=0.3)


def s_background_tools(D):
    s = D.new(dict(
        time=50, objective="Give each tool a clear role before the method.",
        say=("Five ingredients appear in the method. DeepPoly propagates the input region forward through the "
             "floating-point network and over-approximates the reachable activations. MILP preimages go backward "
             "from the safe output region and describe intermediate regions that are sufficient for the property. "
             "Both of these come from the Quadapter methodology, and we use them to guide synthesis. Bounded model "
             "checking turns a C program and the negation of its property into a logical formula, and an SMT "
             "solver decides it: unsatisfiable means the property holds within the bound; satisfiable gives a "
             "counterexample. ESBMC is the model checker that discharges our C obligations."),
        remember="DeepPoly and MILP propose; ESBMC decides on the C code.",
        deeper=("MILP results alone are not certificates (Sec. 4.9). ESBMC 7.11.0 runs Z3 in bit-vector mode with "
                "full loop unwinding and unwinding assertions, so the bound covers every loop iteration.")),
        title="2. Background: preimages, BMC, SMT and ESBMC")
    rows = [["Technique", "What it gives", "Role in PreQ-BMC"],
            ["DeepPoly", "Forward over-approximation of reachable activations", "Source-property check; bounds (from Quadapter)"],
            ["MILP preimage", "Backward region P^{[l]} sufficient for the output property", "Guides contracts (from Quadapter)"],
            ["BMC", "Program + ¬property as a formula, all loops unwound", "Encodes each C harness"],
            ["SMT (bit-vectors)", "Decides that formula exactly, bit by bit", "Z3 back end"],
            ["ESBMC", "Model checker for C programs", "Discharges every certifying obligation"]]
    L.table(s, 0.45, 1.12, 5.55, rows, [1.25, 2.3, 2.0], row_h=0.5, size=11, header_fill=NAVY,
            bold_cols=(0,))
    # right: BMC decision flow
    box(s, 6.45, 1.15, 2.9, 0.62, ["C harness: assume(A);  assert(G)"], kind="plain", size=11)
    box(s, 6.45, 2.1, 2.9, 0.62, ["Formula:  A ∧ ¬G"], kind="ver", size=11)
    L.arrow(s, 7.9, 1.77, 7.9, 2.1)
    lab(s, 7.98, 1.82, 1.3, "ESBMC", size=9)
    L.arrow(s, 7.9, 2.72, 7.0, 3.2)
    L.arrow(s, 7.9, 2.72, 8.8, 3.2)
    lab(s, 7.9, 2.78, 1.3, "Z3", size=9)
    pill(s, 6.2, 3.2, 1.55, 0.4, "UNSAT → VERIFIED", "ok")
    pill(s, 8.05, 3.2, 1.55, 0.4, "SAT → counterexample", "inc")
    lab(s, 6.2, 3.7, 3.4, "Timeout, memory-out or unknown → inconclusive, never a refutation.", size=10, h=0.45)
    L.text(s, 0.45, 4.45, 9.1, 0.45, [P("DeepPoly and MILP propose regions; only ESBMC results certify.")], size=13,
           color=NAVY, bold=True)


def s_contrib(D):
    D.section("Methodology")
    s = D.new(dict(
        time=45, objective="State the research question; separate inherited parts from our contribution.",
        say=("The research question is: how can we synthesize fixed-point formats and, at the same time, obtain "
             "formal guarantees about the arithmetic of the generated C? We reuse Quadapter's preimage-guided, "
             "layer-wise synthesis structure. What we add is the deployment side: a C backend with bit-precise "
             "harnesses checked by ESBMC, layer assume-guarantee contracts with explicit composition and output "
             "obligations, and a block-wise decomposition of dense layers. Quadapter and CEG4N reason at the model "
             "level; QNNVerifier verifies an existing implementation monolithically. The difference is the level at "
             "which the guarantee is stated. We do not claim to be faster or better in general."),
        remember="The contribution is the C-level integration, not DeepPoly, MILP or BMC themselves.",
        deeper=("QNNVerifier uses ESBMC on a pre-existing implementation under uniform precision, monolithically. "
                "CEG4N uses counterexample-guided refinement for bit-widths with top-1 equivalence. Quadapter uses "
                "backward preimages for layer-wise synthesis at the model level.")),
        title="3. Research question and contributions")
    L.text(s, 0.45, 1.02, 9.1, 0.62, [P("How can we synthesize fixed-point formats while establishing formal "
                                        "guarantees about the arithmetic of the generated C implementation?",
                                        italic=True)], size=15, color=NAVY)
    heading(s, 0.45, 1.78, 4.0, "Inherited from Quadapter [27]", size=14, color=GREY)
    L.text(s, 0.45, 2.15, 3.9, 2.0, bullets([
        "DeepPoly forward bounds",
        "MILP backward preimages",
        "Preimage-guided, layer-wise synthesis structure",
    ], size=13), color=GREY)
    heading(s, 4.6, 1.78, 5.0, "Added in PreQ-BMC", size=14)
    L.text(s, 4.6, 2.15, 4.95, 2.2, [
        P("C backend and bit-precise harnesses checked by ESBMC", size=13, number=True),
        P("Layer assume-guarantee contracts, composition and output-margin obligations", size=13, space_before=5,
          number=True),
        P("Fixed-size block-wise verification of dense layers", size=13, space_before=5, number=True),
        P("Implementation, evaluated on 5 networks and 3 datasets", size=13, space_before=5, number=True)])
    rows = [["Closest work", "Level of the guarantee"],
            ["Quadapter [27], CEG4N [19]", "Quantization model (preimage containment; top-1 equivalence)"],
            ["QNNVerifier [24]", "Existing QNN implementation, monolithic, uniform precision, no synthesis"],
            ["PreQ-BMC", "Generated fixed-point C, layer by layer, with format synthesis"]]
    L.table(s, 0.45, 4.1, 9.1, rows, [2.4, 6.7], row_h=0.25, size=10, header_fill=NAVY, bold_cols=(0,))


def s_workflow(D):
    s = D.new(dict(
        time=65, objective="Walk through Fig. 1: the decision points and the failure outcomes.",
        say=("This is the workflow, redrawn from Figure 1 of the paper. We start from the trained network, the "
             "input, the radius and the target class, together with a set of candidate formats. DeepPoly must first "
             "establish the property for the floating-point source; otherwise the region is not eligible. The MILP "
             "preimages give one admissible region per layer. Layer by layer, we pick a candidate format, derive an "
             "error budget, build an integer contract from the preimage, and ask ESBMC to verify every neuron "
             "block. If all blocks verify, the post-activation guarantee becomes the assumption of the next layer. "
             "If not, we try the next candidate; when none is left, the outcome is inconclusive. After the hidden "
             "layers, the output layer has its own proof: the target logit must exceed every competitor. Only then "
             "is the region reported as verified, over the encoded input box."),
        remember="A region is verified only when every block, inclusion and output obligation holds.",
        deeper=("Algorithm 1 in the paper is the same loop. Candidates are tried in the order of the format set "
                "Phi; the first format that verifies is kept for that layer. Vacuity: each accepted assumption is "
                "checked for satisfiability (Sec. 4.8).")),
        title="3. PreQ-BMC workflow")
    yA, yB, yC = 1.7, 2.85, 4.5
    # row A
    box(s, 0.45, yA - 0.28, 1.35, 0.56, ["Inputs: N, x, ε, t, Φ"], kind="plain")
    box(s, 2.05, yA - 0.28, 1.45, 0.56, ["DeepPoly forward bounds; source robustness"], kind="ana")
    diamond(s, 3.75, yA - 0.41, 1.45, 0.82, "source property holds?")
    box(s, 5.45, yA - 0.28, 1.5, 0.56, ["MILP backward preimages P^{[l]}"], kind="ana")
    box(s, 7.2, yA - 0.28, 1.6, 0.56, ["Initialize A_{in}^{[1]} = q(B_{ε}(x))"], kind="con")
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
        time=55, objective="Explain the fixed-point format, the deployed affine computation and a layer contract.",
        say=("Each layer has a signed fixed-point format with I integer bits and F fractional bits, so Q equals one "
             "plus I plus F. The deployed affine computation multiplies integer weights and activations, rescales "
             "with round-half-away-from-zero, adds the bias, and saturates to Q bits; hidden layers then apply ReLU. "
             "A layer contract is a pair: an integer input box and an admissible box for the clamped "
             "pre-activation. The obligation is that every input in the box produces an output inside the "
             "guarantee. Why verify the C? Because the harness and the deployment backend use the same arithmetic "
             "kernel: 128-bit multiply-accumulate, the same rounding, clamp and ReLU, in the same order. So what "
             "ESBMC checks is the arithmetic that is actually exported."),
        remember="ESBMC checks the same integer kernel that the backend exports.",
        deeper=("Weights and biases are quantized at scale S^[l] = 2^F[l], activations at S^[l-1]; the product has "
                "scale S^[l]S^[l-1], and dividing by 2^F[l-1] restores S^[l] before the bias. The equivalence "
                "argument requires every __int128 intermediate to be representable (Sec. 4.4).")),
        title="3. Fixed-point semantics and layer contracts")
    # format bar
    heading(s, 0.45, 1.02, 5.0, "Per-layer format ζ^{[l]}:  Q^{[l]} = 1 + I^{[l]} + F^{[l]} bits", size=13)
    L.shape(s, 0.5, 1.45, 0.55, 0.42, fill=CARD, line=NAVY, kind="rect", paras=[P("sign")], size=10)
    L.shape(s, 1.05, 1.45, 1.75, 0.42, fill=GREEN_TINT, line=NAVY, kind="rect", paras=[P("I integer bits")], size=11)
    L.shape(s, 2.8, 1.45, 1.75, 0.42, fill=WHITE, line=NAVY, kind="rect", paras=[P("F fractional bits")], size=11)
    lab(s, 0.5, 1.92, 4.6, "Integer n represents n · 2^{−F};  values saturate to [−2^{Q−1}, 2^{Q−1} − 1].",
        size=11, color=TEXT, h=0.3)
    heading(s, 0.45, 2.35, 5.0, "Deployed affine layer (Eq. 5)", size=13)
    eq(s, 0.45, 2.7, 5.1, 0.75, [
        "ẑ_{i}^{[l]} = sat_{Q}( RHAZ( Σ_{j} Ŵ_{ij}^{[l]} â_{j}^{[l−1]},  2^{F[l−1]} ) + b̂_{i}^{[l]} )",
        "â_{i}^{[l]} = max(0, ẑ_{i}^{[l]})      (hidden layers)"], size=14)
    heading(s, 0.45, 3.55, 5.0, "Layer contract (A_{in}^{[l]}, G_{pre}^{[l]}), Eqs. 6–7", size=13)
    eq(s, 0.45, 3.9, 5.1, 0.45, ["∀ â^{[l−1]} ∈ A_{in}^{[l]} :   ẑ^{[l]} ∈ G_{pre}^{[l]}"], size=15)
    lab(s, 0.45, 4.4, 5.1, "RHAZ: integer division rounding half away from zero.  sat_{Q}: signed saturation.",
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
        time=55, objective="Show what forward and backward analyses provide and why composition is needed.",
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
        title="3. Preimage-guided synthesis and composition")
    # forward/backward diagram
    bx, bw = 1.5, 2.15
    box(s, bx, 1.1, bw, 0.46, ["Input region B_{ε}(x)"], kind="plain", size=11)
    box(s, bx, 1.9, bw, 0.46, ["Hidden-layer region"], kind="plain", size=11)
    box(s, bx, 2.7, bw, 0.46, ["Safe output region O"], kind="plain", size=11)
    for y0, y1 in ((1.33, 2.13), (2.13, 2.93)):
        L.poly(s, [(bx + bw, y0), (bx + bw + 0.35, y0), (bx + bw + 0.35, y1), (bx + bw, y1)], color=GREEN, width=1.5)
        L.poly(s, [(bx, y1), (bx - 0.35, y1), (bx - 0.35, y0), (bx, y0)], color=NAVY, width=1.5)
    lab(s, bx + bw + 0.42, 1.55, 0.85, "Forward DeepPoly", size=10, color=GREEN, bold=True, h=0.4)
    lab(s, 0.3, 1.55, 0.78, "Backward MILP", size=10, color=NAVY, bold=True, h=0.4, align="r")
    L.text(s, 5.0, 1.05, 4.55, 2.3, [
        P("**Forward:** DeepPoly over-approximates the activations reachable from B_{ε}(x) and checks the float "
          "source property.", size=12),
        P("**Backward:** MILP gives P^{[l]} ⊆ (f^{[l+1:L]})^{−1}(O): any state in P^{[l]} keeps the float suffix safe.",
          size=12, space_before=6),
        P("**Contract target:** shrink P^{[l]} = [p^{−}, p^{+}] by the error budget δ^{[l]}:", size=12, space_before=6)])
    eq(s, 5.0, 2.55, 4.55, 0.4, ["T^{[l]} = [ p^{−} + δ^{[l]},  p^{+} − δ^{[l]} ]   (empty ⇒ reject)"], size=13)
    # composition chain
    heading(s, 0.45, 3.42, 9.0, "Composition", size=13)
    y = 3.82
    box(s, 0.45, y, 1.65, 0.5, ["A_{in}^{[l]}"], kind="con", size=11)
    box(s, 2.85, y, 2.05, 0.5, ["G_{act}^{[l]} = ρ(G_{pre}^{[l]})"], kind="con", size=11)
    box(s, 5.65, y, 1.65, 0.5, ["A_{in}^{[l+1]}"], kind="con", size=11)
    box(s, 7.85, y, 1.7, 0.5, ["Output: Ψ_{j}, ∀ j ≠ t"], kind="ver", size=11)
    L.arrow(s, 2.1, y + 0.25, 2.85, y + 0.25, color=NAVY)
    lab(s, 2.05, y - 0.2, 0.85, "ESBMC", size=9, color=NAVY, align="c")
    L.arrow(s, 4.9, y + 0.25, 5.65, y + 0.25, color=GREEN)
    lab(s, 4.85, y - 0.2, 0.85, "⊆ (Eq. 8)", size=9, color=GREEN, align="c")
    L.arrow(s, 7.3, y + 0.25, 7.85, y + 0.25, color=GREY, dash=True)
    lab(s, 0.45, 4.45, 9.1, "A verified layer contract alone is not a proof of the property: the chain also needs "
        "every inclusion and the output-margin proof.", size=12, color=TEXT, h=0.45)


def s_blocks(D):
    s = D.new(dict(
        time=55, objective="Explain block-wise verification and why it keeps the full obligation.",
        say=("Dense layers can make a single query large, so we split the output neurons of a layer into disjoint "
             "blocks of at most beta neurons. With ten neurons, beta equal to five gives two queries, two gives five, "
             "and one gives ten. Every block uses the complete layer assumption and the same fixed-point format. "
             "Because the blocks partition the outputs and share the same quantified input domain, verifying all "
             "blocks is equivalent to verifying the whole layer obligation. No neuron is dropped, and no block gets "
             "its own format. The trade-off: smaller blocks give smaller formulas but more solver calls."),
        remember="Blocks split the query, not the obligation.",
        deeper=("Universal quantification distributes over conjunction, so the equivalence in Eq. (13) needs only "
                "that the blocks cover every output index and share the input domain. β = 0 means one query for "
                "the whole hidden layer; for a 10-neuron layer β = 10 has the same cardinality.")),
        title="3. Block-wise verification")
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
    eq(s, 0.45, 4.42, 9.1, 0.5, ["∀x ⋀_{i=1..m} G_{i}^{[l]}(x)   ⇔   ⋀_{r=1..k} ∀x ⋀_{i∈B}_{r} G_{i}^{[l]}(x)"],
       size=16, align="c")


def s_setup(D):
    D.section("Experimental setup")
    s = D.new(dict(
        time=40, objective="Give the benchmark, tools and limits; keep MNIST 100 outside the denominator.",
        say=("We evaluated five fully connected ReLU networks on Iris, Seeds and MNIST, with 26 local regions around "
             "16 model and sample centres. ESBMC 7.11 runs with Z3 in bit-vector mode, full loop unwinding and "
             "unwinding assertions; CBC computes the MILP preimages and relational cuts. Each ESBMC query had 300 "
             "seconds and 20 gibibytes, on an Intel Core Ultra 7 155H machine. The main results use block size two. "
             "A 100-neuron MNIST network was run once as an exploratory case, and I keep it outside the 26 regions."),
        remember="26 regions, 16 centres, 5 networks; MNIST 100 is a separate exploratory run.",
        deeper=("Longer limits of 900–1800 s were used only to study timeout escalation. MNIST radii are in raw "
                "pixel units. Shared models, samples and radii reduce confounding in the tool comparison.")),
        title="4. Experimental setup")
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
             "in the region is a separate step that we have not yet validated. So I read 26 out of 26 as verified "
             "contracts over the encoded domain, not as robustness for every real input. The paper also reports one "
             "of ten MNIST regions under a stricter deployed-transfer criterion. That number comes from an earlier "
             "campaign with an earlier pipeline revision, so it is not a subset of these 26; it is in the backup."),
        remember="26/26 regions: all contract, inclusion and output-margin obligations hold over the encoded integer input box.",
        deeper=("The denominator is the 26 regions, not the 156 block-size and ablation executions derived from them. "
                "The 1/10 (backup slide) is the earlier MNIST sample-3 campaign: MNIST 10 and 10x10, five radii each; "
                "1 certified, 9 inconclusive, none refuted. The same ten model/sample/radius regions are among the 26 "
                "in the current campaign, so the two numbers are different pipeline revisions, not a paired result.")),
        title="5. Verification outcomes (RQ1)")
    L.shape(s, 0.45, 1.08, 4.4, 2.15, fill=WHITE, line=CARD_LINE, kind="rect")
    L.text(s, 0.65, 1.17, 4.0, 0.32, [P("Encoded-domain contracts")], size=14, bold=True, color=NAVY)
    L.text(s, 0.65, 1.55, 4.0, 0.85, [P("26 / 26")], size=44, bold=True, color=GREEN, anchor="m")
    L.text(s, 0.65, 2.45, 4.0, 0.7, [P("regions verified: Iris 10/10, Seeds 3/3, MNIST 13/13 (16 centres)")],
           size=12)
    L.shape(s, 5.15, 1.08, 4.4, 2.15, fill=WHITE, line=CARD_LINE, kind="rect")
    L.text(s, 5.35, 1.17, 4.0, 0.32, [P("What the 26 proofs cover")], size=14, bold=True, color=NAVY)
    L.text(s, 5.35, 1.55, 4.05, 1.65, [
        P("**Proved:** every hidden-layer block, inclusion and output margin, for all integer inputs in the "
          "encoded box A_{in}^{[1]} = q(B_{ε}(x)).", size=12),
        P("**Not proved:** that this box contains the encoding of every real-valued input in B_{ε}(x).", size=12,
          space_before=6)])
    L.text(s, 0.45, 3.42, 9.1, 1.7, bullets([
        "The generated C consumes integer-encoded inputs; the real input region is encoded before the C. "
        "Input-encoding coverage needs separate validation.",
        "Denominator: 26 regions, not the 156 block-size and ablation executions derived from them.",
        "The paper's 1/10 MNIST deployed-transfer result comes from an earlier campaign and pipeline revision; "
        "it is not part of this cohort (backup).",
    ], size=13, gap=6))


def s_blocksize(D):
    s = D.new(dict(
        time=55, objective="Present the block-size evidence and its limits.",
        say=("These plots are our scalability evidence. For MNIST sample 3 at raw epsilon 0.25, reducing the block "
             "size from five to one lowered the maximum hidden-query time from 68.5 to 2.6 seconds, and the sampled "
             "memory of the solver process tree from 610 to 190 mebibytes. The same trend appears for the 25- and "
             "100-neuron networks. Two cautions: these are the largest individual queries, not total runtime, and "
             "each point is a single run. For MNIST 10 the whole pipeline went from about 209 to 101 seconds, while "
             "the number of ESBMC calls grew from 14 to 22. The monolithic controls ran under longer limits, so we "
             "do not report a controlled speed-up against them."),
        remember="β 5 → 1 on MNIST 10: largest hidden query 68.5 s → 2.6 s and 610 → 190 MiB; whole pipeline 209.2 s → 100.8 s.",
        deeper=("Monolithic control (β = 0): 454.1 s max query under a 1200 s limit; β = 10: 378.3 s under 900 s "
                "(Table 4). MNIST 100: 109.6 s → 3.9 s and 611 → 191 MiB. RSS is a sampled process-tree maximum "
                "per ESBMC query, in MiB = 2^20 bytes.")),
        title="5. Impact of block size (RQ2)")
    rows = read_csv("figure_block_cost.csv")
    series_t, series_m = [], []
    for model in ("MNIST 10", "MNIST 25", "MNIST 100"):
        pts = sorted((int(r["beta"]), float(r["max_hidden_query_s"]), float(r["peak_hidden_query_mib"]))
                     for r in rows if r["model"] == model)
        name = model + (" (exploratory)" if model == "MNIST 100" else "")
        series_t.append((name, [(b, t) for b, t, _ in pts]))
        series_m.append((name, [(b, m) for b, _, m in pts]))
    cols, mk = [NAVY, GREEN, AMBER], ["circle", "square", "triangle"]
    lab(s, 0.45, 1.0, 4.5, "(a) Maximum hidden-query time (s, log scale)", size=11, color=TEXT, bold=True)
    L.xy_chart(s, 0.4, 1.25, 4.55, 2.95, series_t, cols, mk, "Block size β", "seconds", 0, 6, 1, 200,
               log_y=True, y_major=10, labels_for=(0,), label_pos="b", y_format="0")
    lab(s, 5.05, 1.0, 4.5, "(b) Sampled process-tree RSS (MiB)", size=11, color=TEXT, bold=True)
    L.xy_chart(s, 5.0, 1.25, 4.55, 2.95, series_m, cols, mk, "Block size β", "MiB", 0, 6, 0, 700,
               y_major=100, labels_for=(0,), label_pos="a", label_fmt="0")
    L.text(s, 0.45, 4.3, 9.1, 0.85, [
        P("**Per query (charts):** largest hidden-contract query of each run; one run per point, 300 s limit, "
          "MNIST sample 3, raw ε = 0.25. In (b) the three curves coincide.", size=12),
        P("**Whole pipeline (Table 4, MNIST 10, β 5 → 1):** 209.2 s → 100.8 s, while ESBMC calls rose 14 → 22.",
          size=12, space_before=4)])


def s_accuracy(D):
    s = D.new(dict(
        time=45, objective="Report accuracy and keep nominal savings separate from real memory.",
        say=("On accuracy, the generated C reached between 89.00 and 91.31 percent on the full test sets of the five "
             "networks. The selected widths would correspond to 59.6 to 78.4 percent fewer bits than float32 if the "
             "parameters were packed at those widths. That is a nominal estimate: the current C backend stores "
             "parameters in int64 arrays and computes with 128-bit intermediates, so it does not realize these "
             "savings. And the memory on the previous slide is the verifier's memory, not the model's."),
        remember="Accuracy 89.00–91.31 %; 59.6–78.4 % is a nominal packed estimate, not a measured saving.",
        deeper=("Accuracy is mean ± sample SD across the region-specific QNN configurations, not across training "
                "runs. Per-network reductions are the means in data/cohort_summary.csv; the paper reports only the "
                "range. The generated C matched the Python fixed-point reference on all full test splits.")),
        title="5. Accuracy and quantization (RQ3)")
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
        time=50, objective="Position against Quadapter and CEG4N fairly; mention the cut ablation.",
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
        title="5. Comparison with Quadapter and CEG4N")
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


def s_conclusion(D):
    D.section("Conclusions")
    s = D.new(dict(
        time=40, objective="Close with what the evidence supports and what remains open.",
        say=("To conclude: bit-precise verification of generated fixed-point C contracts was feasible for the "
             "networks we evaluated, and block-wise decomposition reduced the cost of the largest individual "
             "queries. These results hold over the encoded integer input box; robustness for every real-valued "
             "input also needs a validated input encoding, which we have not done yet. The evidence is limited to "
             "small fully connected ReLU networks. Next steps are validating the input encoding, "
             "cheaper and more useful relational cuts, larger networks including CNNs, and repeated "
             "timing measurements."),
        remember="Encoded-domain contracts verified on small FC ReLU networks; smaller blocks cut the largest queries."),
        title="6. Conclusions and future work")
    heading(s, 0.45, 1.05, 4.4, "Conclusions", size=15)
    L.text(s, 0.45, 1.45, 4.4, 3.6, bullets([
        "Bit-precise verification of generated fixed-point C contracts was feasible for the evaluated networks: "
        "26/26 regions over the encoded integer input box.",
        "Smaller neuron blocks reduced the maximum hidden-query cost (68.5 s → 2.6 s on MNIST 10).",
        "Evidence is limited to small fully connected ReLU networks.",
        "Robustness for every real-valued input also needs a validated input encoding; not yet shown.",
    ], size=13, gap=7))
    heading(s, 5.15, 1.05, 4.4, "Future work", size=15)
    L.text(s, 5.15, 1.45, 4.4, 3.6, bullets([
        "Validate the deployed input-encoding coverage.",
        "Select relational cuts that help, at lower validation cost.",
        "Larger networks and CNN architectures.",
        "Repeated timing runs; a deployment-aware evaluation of the exported C.",
    ], size=13, gap=7))


def s_questions(D):
    s = D.new(dict(
        time=10, objective="Open the floor.",
        say="Thank you. I am happy to take questions."), chrome=False)
    L.picture(s, LOGO, 0.55, 0.85, h=2.0).name = "UFAM logo"
    L.text(s, 2.55, 0.95, 7.0, 0.7, [P("Thank you. Questions?")], size=32, bold=True, color=NAVY)
    L.text(s, 2.55, 1.7, 7.0, 0.9, [P("Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural "
                                      "Networks")], size=15)
    L.text(s, 2.55, 2.5, 7.0, 0.35, [P("João Victor L. de Souza · souza.joao@ufam.edu.br")], size=13, color=TEXT)
    L.text(s, 0.55, 3.55, 9.0, 1.4, [
        P("Acknowledgements", size=12, bold=True, color=NAVY),
        P("CETELI and the Department of Electrical Engineering, Federal University of Amazonas (UFAM). Financed in part "
          "by CAPES, Brazil (Finance Code 001), and by Instituto Serrapilheira (Grant R-2401-46686).", size=11,
          space_before=3)], color=GREY)


# ==================================================================== backup slides
NB = dict(time=0)


def b_earlier(D):
    D.section("Backup")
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
                   say=("Algorithm 1 is the workflow of slide 7. Lines 1–2 are inherited from Quadapter; lines 4–15 "
                        "are the bit-precise part. MILP output is never a certificate on its own."),
                   deeper=("DeepPoly and MILP encodings are those of Zhang et al. [27]; the paper does not restate them. "
                           "If DeepPoly cannot establish the source property, the region is NOT_ELIGIBLE.")),
              title="Algorithm 1 and the preimage step")
    code = ["Require: N, x, ε, t, Φ",
            " 1: DeepPoly bounds; if source robustness fails → Not_Eligible",
            " 2: {P^[l]} ← MILP backward preimages",
            " 3: A_in^[1] ← q(B_ε(x))",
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
        "Both guide synthesis; only ESBMC results certify.",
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
    eq(s, 0.45, 1.15, 9.1, 0.55, ["δ_{i}^{[l]} = ⌈ Σ_{j} M_{j} / (2 S^{[l−1]}) ⌉ + 1 + ⌈ (S^{[l]} / S^{[l−1]}) Σ_{j} "
                                  "|W_{ij}^{[l]}| δ_{j}^{[l−1]} ⌉        (Eq. 9)"], size=16, align="c")
    eq(s, 0.45, 1.85, 9.1, 0.45, ["S^{[l]} = 2^{F[l]},    M_{j} = max | â_{j}^{[l−1]} | over the input box        (Eq. 10)"],
       size=15, align="c")
    eq(s, 0.45, 2.45, 9.1, 0.45, ["T^{[l]} = [ p^{−} + δ^{[l]},  p^{+} − δ^{[l]} ]        (Eq. 11)"], size=16, align="c")
    L.text(s, 0.45, 3.2, 9.1, 1.9, bullets([
        "First term: weight quantization. Second (+1): rescaling and bias quantization. Third: error inherited from "
        "the previous layer.",
        "By construction T^{[l]} ⊕ [−δ^{[l]}, δ^{[l]}] ⊆ P^{[l]} whenever T^{[l]} is nonempty; empty in any "
        "coordinate ⇒ reject the candidate.",
        "The harness asserts the output lies in T^{[l]} widened by δ^{[l]}, i.e. inside P^{[l]}.",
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
    eq(s, 0.45, 1.15, 9.1, 0.5, ["∀x ⋀_{i=1..m} G_{i}^{[l]}(x)   ⇔   ⋀_{r=1..k} ∀x ⋀_{i∈B}_{r} G_{i}^{[l]}(x)        (Eq. 13)"],
       size=16, align="c")
    L.text(s, 0.45, 1.9, 9.1, 3.1, bullets([
        "B_{1}, …, B_{k} are disjoint and cover {1, …, m}: every output neuron is in exactly one block.",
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
    eq(s, 0.45, 2.05, 9.1, 0.45, ["C_{k}^{−} ≤ D_{k}^{⊤} â^{[l−1]} ≤ C_{k}^{+}        (Eq. 14)"], size=16, align="c")
    eq(s, 0.45, 2.6, 9.1, 0.45, ["∀ x̂ ∈ X̂ :   C_{k}^{−} ≤ D_{k}^{⊤} â^{[l−1]}(x̂) ≤ C_{k}^{+}        (Eq. 15)"],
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
        "DeepPoly and MILP are untrusted proposers: never certificates.",
    ], size=12, gap=6))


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
    out = ["# LADC 2026: speaker notes", "",
           f"Deck: `{OUT.name}`. Main slides: {len(main)}; planned narration {total // 60} min {total % 60:02d} s "
           f"(about {total / 60:.1f} min), inside a provisional 15-minute slot. Backup slides have no planned time.",
           "", "Durations are estimates at roughly 135–145 words per minute, plus time to point at figures.", ""]
    for n in D.notes:
        head = f"## Slide {n['number']}: {n['title']}" + (" (backup)" if n["backup"] else f" ({n['time']} s)")
        out += [head, "", f"**Goal.** {n['objective']}", "", n["say"], ""]
        if n.get("remember"):
            out += [f"**Main result.** {n['remember']}", ""]
        if n.get("deeper"):
            out += [f"**If asked.** {n['deeper']}", ""]
        words = len(n["say"].split())
        if not n["backup"]:
            out += [f"_Narration: {words} words._", ""]
    return "\n".join(out)


def main():
    D = Deck()
    for f in (s_title, s_agenda, s_motivation, s_background_fv, s_background_tools, s_contrib, s_workflow,
              s_semantics, s_synthesis, s_blocks, s_setup, s_outcomes, s_blocksize, s_accuracy, s_comparison,
              s_conclusion, s_questions,
              b_earlier, b_related, b_algorithm, b_budget, b_harness, b_block_proof, b_cuts, b_output, b_table2, b_table4,
              b_ablation, b_baselines, b_limits, b_refs):
        f(D)
    L.add_sections(D.prs, D.sections)
    D.prs.core_properties.title = "Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural Networks"
    D.prs.core_properties.author = "João Victor L. de Souza et al."
    D.prs.core_properties.subject = "LADC 2026"
    D.prs.save(str(OUT))
    NOTES_MD.write_text(notes_markdown(D), encoding="utf-8")
    main_ = [n for n in D.notes if not n["backup"]]
    print(f"wrote {OUT.name}: {D.number} slides, {len(main_)} main, "
          f"{sum(n['time'] for n in main_)} s planned")
    for n in main_:
        w = len(n["say"].split())
        print(f"  {n['number']:2d} {n['time']:3d}s {w:4d}w ~{w / 2.3:4.0f}s  {n['title']}")


if __name__ == "__main__":
    main()

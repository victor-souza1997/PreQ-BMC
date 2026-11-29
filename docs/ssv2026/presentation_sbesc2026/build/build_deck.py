"""Build the SBESC 2026 SSV talk as an editable PowerPoint deck.

    python build/build_deck.py            # from presentation_sbesc2026/

Inputs : the GCCE template (read only), assets/ (logos cropped from it), data/*.csv
Outputs: SBESC2026_SSV_PreQ-BMC.pptx, diagrams/*.drawio, notes/speaker_notes.md
Every number on a slide is listed with its source in slide_evidence.md.
"""
from __future__ import annotations

import csv
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt

import deck_lib as L
from deck_lib import BLUE, CARD, CARD_LINE, GREY, INDIGO, LIGHT, TEXT, WHITE, P, Diagram

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT.parents[0] / "Powering_AI_at_the_Edge_GCCE_2026_Original_Template.pptx"
ASSETS = ROOT / "assets"
DATA = ROOT / "data"
VERSION = "v5"
OUT = ROOT / f"SBESC2026_SSV_PreQ-BMC_{VERSION}.pptx"

NAVY = "1E2A78"
FLOAT_C, INT64_C, INT16_C = "A9AEC2", NAVY, BLUE
# paper Fig. 2 palette (docs/ssv2026/plot_images.py)
FIG_FLOAT, FIG_INT64, FIG_INT16, FIG_P95 = "4C78A8", "E45756", "72B7B2", "F2CF5B"

VENUE = "SBESC 2026 · SSV"


def read_csv(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


# ==================================================================== frame helpers
class Deck:
    def __init__(self):
        self.prs = Presentation(str(TEMPLATE))
        L.drop_all_slides(self.prs)
        L.set_theme_fonts(self.prs)
        self.blank = next(l for l in self.prs.slide_layouts if l.name == "Blank")
        self.sections: list[tuple[str, list]] = []
        self.notes: list[dict] = []
        self.diagrams: list[Diagram] = []
        self.number = 0

    def section(self, name):
        self.sections.append((name, []))

    def new(self, notes: dict, kicker=None, title=None, footer=True):
        s = self.prs.slides.add_slide(self.blank)
        self.sections[-1][1].append(s)
        self.number += 1
        if title:
            if kicker:
                L.text(s, 0.45, 0.2, 7.8, 0.24, [P(kicker.upper())], size=10, color=INDIGO, bold=True)
            L.text(s, 0.45, 0.42, 8.0, 0.55, [P(title)], size=20, bold=True, anchor="m", name="Title")
            L.picture(s, ASSETS / "watermark_sidia.png", 8.62, 0.3, h=0.3)
        if footer:
            L.text(s, 0.45, 5.23, 3.0, 0.22, [P(VENUE)], size=9, color=GREY, anchor="m")
            L.picture(s, ASSETS / "logo_samsung.png", 3.98, 5.27, h=0.13)
            L.picture(s, ASSETS / "logo_sidia.png", 5.02, 5.17, h=0.32)
            L.text(s, 8.95, 5.23, 0.6, 0.22, [P(str(self.number))], size=9, color=GREY, align="r", anchor="m")
        body = "\n\n".join([
            f"[{notes['time']} s] {notes['message']}",
            notes["say"],
            *( [f"Transition: {notes['next']}"] if notes.get("next") else [] ),
            *( [f"Background (not on the slide): {notes['detail']}"] if notes.get("detail") else [] ),
        ])
        L.set_notes(s, body)
        self.notes.append(dict(notes, number=self.number, title=title or notes.get("title", "")))
        return s

    def diagram(self, d: Diagram, slide, ox=0.0, oy=0.0):
        self.diagrams.append(d)
        return d.render(slide, ox, oy)


def takeaway(s, y, msg, h=0.5, x=0.45, w=9.1):
    L.shape(s, x, y, w, h, fill=CARD, line=CARD_LINE, paras=[P(msg)], size=14, color=TEXT, align="l",
            margin=0.15, radius=0.06)


def card(s, x, y, w, h, head, lines, size=13, head_size=14, fill=CARD, line=CARD_LINE, head_color=INDIGO):
    L.shape(s, x, y, w, h, fill=fill, line=line, radius=0.08)
    L.text(s, x + 0.15, y + 0.1, w - 0.3, 0.3, [P(head)], size=head_size, bold=True, color=head_color)
    L.text(s, x + 0.15, y + 0.45, w - 0.3, h - 0.55,
           [P(t, bullet=True, space_before=3 if i else 0) if isinstance(t, str) else t for i, t in enumerate(lines)],
           size=size)


def number_badge(s, x, y, n, d=0.42, fill=BLUE):
    L.shape(s, x, y, d, d, fill=fill, kind="oval", paras=[P(str(n))], size=14, bold=True, color=WHITE, margin=0)


# ==================================================================== main slides
def s_title(D: Deck):
    D.section("Title")
    s = D.new(dict(
        time=20, message="Who we are and what the talk is about.",
        say=("Good morning. I am presenting joint work from the Sidia Institute of Science and Technology. "
             "The question behind it is simple: when a neural network is deployed as fixed-point C on an embedded "
             "board, can we prove a robustness property for that exact program, and what does it cost?"),
        next="Start with why this matters for automotive software.", title="Title"), footer=False)
    L.picture(s, ASSETS / "title_photo.jpg", 0, 0, w=10.0)
    L.shape(s, 0, 0, 10.0, 5.625, fill=WHITE, line=None, kind="rect")       # veil, made translucent below
    veil = s.shapes[-1]
    sf = veil.fill._xPr.find(L.qn("a:solidFill"))
    clr = sf[0]
    alpha = L.etree.SubElement(clr, L.qn("a:alpha"))
    alpha.set("val", "55000")
    L.shape(s, 0.6, 0.55, 2.3, 0.36, fill=INDIGO, paras=[P(VENUE)], size=12, bold=True, color=WHITE, radius=0.18)
    L.text(s, 0.6, 1.15, 8.8, 1.35, [
        P("Verified Edge AI for Android Automotive:", size=28, bold=True),
        P("Deployment-Aware Verification of Fixed-Point Neural Networks", size=20, bold=True, color=BLUE)],
        size=28, anchor="t")
    L.text(s, 0.6, 2.35, 8.8, 0.75, [
        P("João Victor Lima De Souza, Gustavo Modesto Torres, Wesley Borges Conde,"),
        P("David Alan De Oliveira Ferreira, Janislley Oliveira De Sousa")], size=15)
    L.text(s, 0.6, 3.2, 8.8, 0.35, [P("Sidia Institute of Science and Technology · Manaus, Brazil")],
           size=15, bold=True, color=INDIGO)
    L.picture(s, ASSETS / "logo_samsung.png", 6.55, 4.88, h=0.2)
    L.picture(s, ASSETS / "logo_sidia.png", 8.25, 4.7, h=0.52)


def s_motivation(D: Deck):
    D.section("Motivation")
    s = D.new(dict(
        time=35, message="Perception networks are moving into embedded vehicle software, usually quantized.",
        say=("Vehicles are software-intensive cyber-physical systems, and perception tasks such as traffic-sign "
             "recognition are part of driver assistance. On embedded targets, these networks are usually quantized: "
             "integer weights and activations can reduce model size and memory traffic and allow integer arithmetic. "
             "At the same time, neural classifiers are known to change their decision under small input changes. "
             "So it is natural to ask for a formal robustness guarantee. The question is: a guarantee for what?"),
        next="The answer is not obvious, because the program that runs is not the model that was verified.",
        detail="References: Kukkala et al. 2018 (ADAS); Jacob et al. 2018 (integer-only inference); "
               "Lazzaroni et al. 2026 (StabilEdge)."),
        "Motivation", "Perception networks move into vehicle software")
    items = [
        ("Perception in ADAS", "Traffic-sign recognition is one of the perception tasks of driver assistance [1]."),
        ("Quantized inference", "Integer weights and activations can reduce model size and memory traffic on embedded targets [2]."),
        ("Fragile decisions", "A classifier's prediction can change under small variations of image or sensor values [3]."),
    ]
    for i, (h, t) in enumerate(items):
        x = 0.45 + i * 3.08
        L.shape(s, x, 1.2, 2.86, 1.95, fill=CARD, line=CARD_LINE, radius=0.08)
        number_badge(s, x + 0.2, 1.38, i + 1)
        L.text(s, x + 0.75, 1.38, 2.0, 0.42, [P(h)], size=15, bold=True, color=INDIGO, anchor="m")
        L.text(s, x + 0.2, 1.95, 2.5, 1.4, [P(t)], size=14)
    takeaway(s, 3.5, "Formal local-robustness analysis can complement accuracy testing — but a guarantee "
                      "established for which artifact: the trained model, or the program that runs on the board?",
             h=0.75)


def s_gap(D: Deck):
    s = D.new(dict(
        time=55, message="A property proved for the real-valued model can fail for the fixed-point program.",
        say="A deliberately tiny example, not data. Two output neurons with real weights 0.3010 and 0.2995: class c wins by 0.0015. Quantize to Q7.8, multiply by 256 and round, and both weights become 77. The two logits are now equal, and our property needs a strict win, so it fails. This tie already appears in a quantized model; the deployed C adds more: rescaling after every layer, a 16-bit clamp, finite accumulators and a fixed evaluation order. A guarantee should be about the code that runs.",
        next="Before related work, two ideas from formal methods that the rest of the talk relies on.",
        detail="0.3010·256 = 77.056 → 77; 0.2995·256 = 76.672 → 77 (round half away from zero). "
               "With a = 1.0 (integer 256): 77·256 / 256 = 77 for both logits, margin 0."),
        "Motivation", "A guarantee for the model is not one for the C code")
    d = Diagram("implementation_gap", "Implementation gap: real-valued model vs fixed-point C")
    d.node("real", 0.45, 1.15, 3.55, 2.05, [
        P("Real-valued model"),
        P("w_{c} = 0.3010,   w_{k} = 0.2995,   a = 1.0", size=13, bold=False),
        P("z_{c} − z_{k} = **+0.0015**", size=15, bold=False, space_before=6),
        P("class c strictly wins", size=13, bold=False, color=GREY)], style="soft", size=15)
    d.node("q", 4.3, 1.75, 1.4, 0.85, [P("Q7.8"), P("× 256, round", size=11, bold=False)], style="key", size=14)
    d.node("fx", 6.0, 1.15, 3.55, 2.05, [
        P("Fixed-point C"),
        P("w_{c} → 77,   w_{k} → 77,   a → 256", size=13, bold=False),
        P("g_{c} − g_{k} = **0**", size=15, bold=False, space_before=6),
        P("tie: property (2) fails", size=13, bold=False, color=BLUE)], style="box", size=15)
    d.edge("real", "q").edge("q", "fx")
    D.diagram(d, s)
    L.text(s, 0.45, 3.28, 9.1, 0.25, [P("Illustrative arithmetic, not measured data: 0.3010·256 = 77.056 → 77;  "
                                        "0.2995·256 = 76.672 → 77.")], size=10, color=GREY, align="c")
    L.text(s, 0.45, 3.68, 9.1, 0.3, [P("Other sources of divergence in deployed code")], size=13, bold=True,
           color=INDIGO)
    chips = ["layer rescaling", "rounding mode", "16-bit clamp",
             "finite accumulators", "evaluation order"]
    x = 0.45
    widths = [1.72, 1.72, 2.0, 1.92, 1.72]
    for c, w in zip(chips, widths):
        L.shape(s, x, 4.08, w - 0.1, 0.42, fill=WHITE, line=INDIGO, paras=[P(c)], size=12, color=TEXT,
                radius=0.21)
        x += w + 0.02
    L.text(s, 0.45, 4.58, 9.1, 0.5, [P("This tie already appears in the quantized model; the deployed C adds the items "
                                        "above. Guarantees for a quantized model may not transfer to its implementation [4].")],
           size=12, color=GREY)


def s_bmc_primer(D: Deck):
    D.section("Background")
    s = D.new(dict(
        time=50, message="Formal verification checks every allowed input, and answers VERIFIED, FAILED with a "
                         "counterexample, or nothing within the budget.",
        say="A quick primer. Testing runs some inputs; formal verification asks whether a property holds for every input our assumptions allow. ESBMC takes a C program with an assertion, unrolls its loops, turns it into one formula over exact machine integers, and asks an SMT solver whether any input breaks the assertion. Here x is any byte: ESBMC proves y at most 77 for all 256 values at once. Ask for y at most 76 and it returns FAILED with x equals 255. If the solver runs out of time or memory, the answer is unknown.",
        next="The catch is size: a whole network is far too big for one such query, so we need bounds.",
        detail="Both runs were executed with ESBMC 7.11 on 2026-11-22 (data/esbmc_demo/demo_77.c, demo_76.c). "
               "Primer adapted from H. Zhang's ECE598HZ lecture on models and satisfiability (formal method = "
               "model + requirement + algorithm → proof or counterexample) and L. Cordeiro et al., ESBMC "
               "(ASE 2023 talk)."),
        "Background · formal verification", "Formal verification in one slide")
    d = Diagram("bmc_primer", "SMT-based bounded model checking in one picture")
    d.node("prog", 0.45, 1.1, 1.55, 0.78, [P("C program"), P("+ assumptions", size=11, bold=False)], size=13)
    d.node("prop", 0.45, 2.1, 1.55, 0.78, [P("Property"), P("assertion", size=11, bold=False)], size=13)
    d.node("bmc", 2.35, 1.1, 2.05, 1.78, [P("ESBMC"), P("unroll loops", size=11, bold=False),
                                          P("→ one formula over", size=11, bold=False),
                                          P("exact bit-vectors", size=11, bold=False),
                                          P("→ SMT solver", size=11, bold=False)], style="key", size=14)
    d.node("ok", 4.75, 1.1, 2.0, 0.5, [P("VERIFIED: holds for all inputs")], style="box", size=11)
    d.node("bad", 4.75, 1.74, 2.0, 0.5, [P("FAILED: concrete counterexample")], style="box", size=11)
    d.node("unk", 4.75, 2.38, 2.0, 0.5, [P("TIMEOUT / MEMOUT: unknown")], style="muted", size=11)
    d.edge("prog", "bmc").edge("prop", "bmc").edge("bmc", "ok").edge("bmc", "bad").edge("bmc", "unk")
    D.diagram(d, s)
    code = [
        "int32_t x = nondet_uchar();          // any byte 0..255",
        "int32_t y = (77 * x + 128) / 256;    // Q7.8 product, rounded",
        "__ESBMC_assert(y <= 77, \"bound\");",
    ]
    L.shape(s, 0.45, 3.1, 6.3, 1.05, fill="F4F5FB", line=CARD_LINE, radius=0.06)
    L.text(s, 0.6, 3.17, 6.05, 0.95, [P(c) for c in code], size=11.5, font=L.MONO, line_spacing=1.05)
    L.shape(s, 7.0, 1.1, 2.55, 3.05, fill=CARD, line=CARD_LINE, radius=0.08)
    L.text(s, 7.15, 1.18, 2.3, 0.3, [P("ESBMC on this code")], size=13, bold=True, color=INDIGO)
    L.text(s, 7.15, 1.55, 2.3, 2.55, [
        P("assert y ≤ 77", bold=True), P("**VERIFIED** for all 256 bytes", color=BLUE),
        P("assert y ≤ 76", bold=True, space_before=8), P("**FAILED**, counterexample x = 255", color=BLUE),
        P("Testing would need every input; the solver reasons about all of them at once.", size=11,
          color=GREY, space_before=8)], size=12)
    takeaway(s, 4.35, "Only VERIFIED is a proof. Unknown is not a failure, and a FAILED needs a real input to be a "
                      "counterexample.", h=0.6)


def s_bound_primer(D: Deck):
    s = D.new(dict(
        time=45, message="Intervals lose the correlations between neurons; linear bounds keep them, which is why we "
                         "need CROWN-style bounds.",
        say="A whole network is too big for one query, so we first bound every neuron. Intervals are cheapest: with x1 in minus 1 to 2 and x2 in minus 2 to 1, z1 lies in minus 2 to 4, z2 in minus 3 to 6, and y in minus 8 to 7. But y is really minus x1, so its true range is minus 2 to 1. Intervals forget that z1 and z2 move together. Linear bound propagation, the idea behind CROWN, keeps each neuron as a linear function of the input and gets minus 2 to 1; with ReLUs it relaxes, so it is sound but not exact.",
        next="With these two tools in mind, here is what existing work does with them.",
        detail="Example adapted from H. Zhang, ECE598HZ Lecture 7 (bound propagation; IBP vs. linear bounds). "
               "In our study, interval boxes alone left all 42 output margins open for the certified images; the "
               "exact-integer CROWN chains closed them."),
        "Background · bounds", "Intervals forget correlations; linear bounds keep them")
    d = Diagram("bound_primer", "Interval vs. linear bound propagation on a toy network")
    d.node("x1", 0.45, 1.15, 1.25, 0.55, [P("x_{1} ∈ [−1, 2]")], style="soft", size=12)
    d.node("x2", 0.45, 2.05, 1.25, 0.55, [P("x_{2} ∈ [−2, 1]")], style="soft", size=12)
    d.node("z1", 2.35, 1.15, 1.55, 0.55, [P("z_{1} = x_{1} − x_{2}")], size=12)
    d.node("z2", 2.35, 2.05, 1.55, 0.55, [P("z_{2} = 2x_{1} − x_{2}")], size=12)
    d.node("y", 4.4, 1.6, 1.3, 0.55, [P("y = z_{1} − z_{2}")], style="key", size=12)
    d.edge("x1", "z1").edge("x2", "z2").edge("z1", "y").edge("z2", "y")
    D.diagram(d, s)
    # number line comparison
    x0, x1_, y0 = 6.1, 9.4, 1.0
    L.text(s, x0, y0, x1_ - x0, 0.3, [P("Range of y")], size=13, bold=True, color=INDIGO)
    lo, hi = -8, 7
    def X(v): return x0 + (v - lo) / (hi - lo) * (x1_ - x0)
    for (label, a, b, col, yy) in [("Intervals: [−8, 7]", -8, 7, LIGHT, 1.55), ("Linear (CROWN): [−2, 1]", -2, 1, BLUE, 2.25),
                                   ("True range: y = −x_{1} ∈ [−2, 1]", -2, 1, INDIGO, 2.95)]:
        L.text(s, x0, yy - 0.3, x1_ - x0 + 0.2, 0.28, [P(label)], size=11)
        L.shape(s, X(a), yy, X(b) - X(a), 0.16, fill=col, kind="rect")
    for v in (-8, -2, 0, 1, 7):
        L.text(s, X(v) - 0.2, 3.2, 0.4, 0.22, [P(str(v).replace("-", "−"))], size=9, color=GREY, align="c")
    L.text(s, 0.45, 2.85, 5.4, 0.9, [
        P("Intervals: z_{1} ∈ [−2, 4], z_{2} ∈ [−3, 6], so y ∈ [−8, 7]", bullet=True),
        P("Linear: substitute back to the input, y = −x_{1}, so y ∈ [−2, 1]", bullet=True, space_before=3)], size=12)
    takeaway(s, 4.0, "In our study, interval boxes alone could not prove the 42 output margins of the certified "
                     "images; integer CROWN chains could. ReLUs make the linear bounds approximate, but still sound.",
             h=0.75)
    L.text(s, 0.45, 4.8, 9.1, 0.25, [P("Toy example adapted from H. Zhang, ECE598HZ lecture notes [16].")],
           size=9, color=GREY)


def s_related(D: Deck):
    D.section("Related work and contribution")
    s = D.new(dict(
        time=45, message="Existing work verifies real-valued models, quantized models, or synthesizes formats; "
                         "few check the generated program.",
        say="I group related work by what it reasons about. Reluplex, Marabou, DeepPoly and CROWN reason about real-valued networks, without finite-width arithmetic. Mistry and colleagues, and QEBVerif, reason about a quantized model, not the generated code. QNNVerifier is closest: SMT-based model checking of a C implementation, as one query. CEG4N and Quadapter synthesize quantization formats. We take a given C file and ask for local robustness of exactly its arithmetic.",
        next="So what is reused, and what is new?",
        detail="We did not run QNNVerifier, CEG4N or Quadapter. The monolithic ESBMC baseline in RQ2 is the "
               "QNNVerifier-style C-level comparison, run on our own artifact."),
        "Related work", "What each line of work verifies")
    rows = [
        ["Approach", "Object analysed", "What is established", "Limit w.r.t. deployed C"],
        ["Reluplex, Marabou [5, 6]; DeepPoly [7]; CROWN [8]", "Real-valued network",
         "Exact search or sound linear bounds", "No finite-width arithmetic"],
        ["Mistry et al. [9]; QEBVerif [10]", "Quantized network model",
         "MILP fixed-point encoding; quantization-error bounds", "Model, not the generated program"],
        ["QNNVerifier [11]", "C implementation", "SMT-based model checking of the program",
         "One monolithic query"],
        ["CEG4N [12]; Quadapter [13]", "Quantization synthesis",
         "Formats chosen with verification in the loop", "Different goal: synthesis"],
        ["This study", "Given fixed-point C file", "Local robustness of the deployed arithmetic, by composed "
         "ESBMC-checked obligations", "Cost; finder precision limits coverage"],
    ]
    L.table(s, 0.45, 1.12, 9.1, rows, [2.55, 1.75, 2.75, 2.05], row_h=0.58, size=12, bold_cols=(0,))
    last = s.shapes[-1].table
    for j in range(4):
        c = last.cell(5, j)
        c.fill.solid()
        c.fill.fore_color.rgb = L.rgb("E8EAFE")
    L.text(s, 0.45, 4.85, 9.1, 0.3, [P("Grouped by the artifact each method reasons about; tools other than ESBMC "
                                       "were not run in this study.")], size=11, color=GREY)


def s_contribution(D: Deck):
    s = D.new(dict(
        time=35, message="We reuse known techniques; the contribution is checking them against the deployed C "
                         "and evaluating the result end to end.",
        say="None of the ingredients is new: not CROWN, not SMT-based model checking, not fixed-point formats, not decomposition. What we add is the combination: an untrusted integer CROWN finder whose steps are re-checked by ESBMC against the C arithmetic, a certification criterion around it, and a pre-registered evaluation plus a native run on Android Automotive. Unlike our earlier work, the Q7.8 format is fixed before verification.",
        next="Here is the workflow at a glance."),
        "Contribution", "What this study reuses, and what it adds")
    L.text(s, 0.45, 1.1, 3.0, 0.3, [P("Reused")], size=15, bold=True, color=GREY)
    reused = ["CROWN back-substitution [8]", "SMT-based BMC with ESBMC [14]", "Layer contracts and decomposition",
              "Fixed-point formats ⟨Q, I, F⟩"]
    for i, r in enumerate(reused):
        L.shape(s, 0.45, 1.5 + i * 0.62, 2.85, 0.48, fill=WHITE, line=LIGHT, dash=True, paras=[P(r)], size=13,
                color=TEXT, radius=0.1)
    L.text(s, 3.75, 1.1, 5.8, 0.3, [P("Contributions")], size=15, bold=True, color=INDIGO)
    contrib = [
        ("Compositional workflow", "Candidate bounds are checked against explicit fixed-point C arithmetic."),
        ("Certification criterion", "Input encoding, verified layer obligations, contract composition and "
                                    "output margins must all hold."),
        ("Pre-registered evaluation", "80 test pairs fixed in advance, plus native AAOS measurements of "
                                      "latency, memory and integer-output parity."),
    ]
    for i, (h, t) in enumerate(contrib):
        y = 1.5 + i * 0.86
        number_badge(s, 3.75, y + 0.08, i + 1)
        L.text(s, 4.3, y, 5.25, 0.3, [P(h)], size=14, bold=True)
        L.text(s, 4.3, y + 0.3, 5.25, 0.5, [P(t)], size=13, color=GREY)
    takeaway(s, 4.25, "Unlike our earlier per-layer format synthesis for small dense networks, the Q7.8 format "
                      "is fixed before verification: we verify a given CNN implementation.", h=0.62)


def s_workflow(D: Deck):
    D.section("Method")
    s = D.new(dict(
        time=60, message="One C source feeds two paths: off-line formal verification and native execution on the board.",
        say="This is Figure 1 of the paper. A float32 CNN is quantized to one global Q7.8 format, fixed before verification, and the generator emits one C file identified by its hash, plus harnesses and the parameter binding. On the left, off-line, ESBMC checks the harnesses; the strip below opens that box: untrusted finders, about 50 thousand harnesses per image, ESBMC on each one, and a trusted composition step. On the right, the same source is compiled and run on the VIM3 under Android Automotive. The formal claim ends at the C source.",
        next="First, what exactly does the C program compute?",
        detail="Figure: paper Fig. 1 (figures/paper_fig1_pipeline.pdf), rasterised at 300 dpi for the slide."),
        "Method", "Workflow: one C source, two evaluation paths")
    L.picture(s, ASSETS / "paper_fig1_pipeline.png", 0.45, 1.0, w=9.1)
    L.text(s, 0.45, 3.3, 9.1, 0.22, [P("Paper Fig. 1. The arrow to the board means the same int64 C source is compiled "
                                      "and run; the proof covers that source, not the binary or the int16 build.")],
           size=9.5, color=GREY)
    L.text(s, 0.45, 3.56, 9.1, 0.26, [P("Inside the ESBMC block")], size=12, bold=True, color=INDIGO)
    d = Diagram("verification_steps", "Inside the ESBMC block: from untrusted bounds to a certified pair")
    steps = [("finder", [P("Untrusted finders"), P("interval boxes, integer CROWN", size=10.5, bold=False)], "finder"),
             ("harn", [P("C harnesses"), P("≈49k–51k per image", size=10.5, bold=False)], "box"),
             ("esbmc", [P("ESBMC + Z3"), P("each harness VERIFIED?", size=10.5, bold=False)], "key"),
             ("comp", [P("Composition (trusted)"), P("closure + binding", size=10.5, bold=False)], "box"),
             ("out", [P("Certified"), P("or inconclusive", size=10.5, bold=False)], "soft")]
    w, gap = 1.62, 0.25
    for i, (nid, paras, st) in enumerate(steps):
        d.node(nid, 0.45 + i * (w + gap), 3.84, w, 0.62, paras, style=st, size=12)
    for a, b in zip(steps, steps[1:]):
        d.edge(a[0], b[0])
    D.diagram(d, s)
    takeaway(s, 4.6, "The formal claim ends at the C source; on the board we compare all 43 integer outputs with the host.",
             h=0.42)


def s_semantics(D: Deck):
    s = D.new(dict(
        time=55, message="We verify the integer program, including encoding, rounding and saturation, against an "
                         "L∞ ball of one raw byte.",
        say="The input byte b becomes the Q7.8 code b, which represents b over 256. Every neuron then accumulates in a signed 128-bit C integer, divides by 256 rounding half away from zero, adds the bias, clamps to 16 bits, and applies ReLU in hidden layers. The property is local robustness: for every image whose channels each move by at most one level, the true class's logit is strictly larger than every other. That is up to 3 to the 3,072 images. It models small pixel or sensor variation, not physical attacks.",
        next="How do we prove this for a network with 14 thousand neurons?",
        detail="Q7.8 = ⟨16,7,8⟩: integer n represents n·2^-8, range [−128, 128 − 2^-8]. The certified C stores "
               "parameters as int64_t; the compact build uses int16_t; the arithmetic is identical. A Python-"
               "computed static bound excludes accumulator overflow (trusted)."),
        "Method", "What is verified: the deployed integer arithmetic")
    d = Diagram("fixed_point_semantics", "Fixed-point neuron semantics in the deployed C")
    steps = [("enc", "Encode input", "input layer: byte b → code b"),
             ("mac", "Accumulate", "Σ w·a in signed __int128"),
             ("rnd", "Rescale", "÷ 2^{8}, round half away from 0"),
             ("clp", "Bias, clamp", "+ b, clamp to 16-bit range"),
             ("relu", "ReLU", "hidden layers only")]
    for i, (nid, h, t) in enumerate(steps):
        d.node(nid, 0.45 + i * 1.86, 1.12, 1.6, 0.85, [P(h), P(t, size=11, bold=False)],
               style="key" if nid in ("mac", "rnd", "clp") else "box", size=13)
    for a, b in zip(steps, steps[1:]):
        d.edge(a[0], b[0])
    D.diagram(d, s)
    L.text(s, 0.45, 2.05, 9.1, 0.28, [P("Q7.8 = ⟨16, 7, 8⟩: integer n represents n·2^{−8}, range [−128, 128 − 2^{−8}]; same arithmetic "
                                        "in the int64_t and int16_t builds; accumulator overflow excluded by a static bound (trusted).")],
           size=11, color=GREY)
    L.shape(s, 0.45, 2.55, 5.0, 1.55, fill=CARD, line=CARD_LINE, radius=0.08)
    L.text(s, 0.65, 2.65, 4.6, 0.3, [P("Local robustness of the program g")], size=14, bold=True, color=INDIGO)
    L.text(s, 0.65, 3.05, 4.6, 1.4, [
        P("B_{ε}(x) = { x′ ∈ X : ‖x′ − x‖_{∞} ≤ ε }"),
        P("∀x′ ∈ B_{ε}(x):  g_{c}(Q_{in}(x′)) > g_{k}(Q_{in}(x′))   ∀k ≠ c", space_before=10)],
        size=15, font="Cambria")
    bullets = [
        "**ε = 1**: every channel of the resized 32×32 RGB crop may change by one level, simultaneously (up to 3^{3072} images)",
        "Strict inequality: a tie counts as a failure",
        "Models bounded pixel or sensor variation — not physical attacks, blur or occlusion",
    ]
    L.text(s, 5.75, 2.6, 3.8, 1.95, [P(b, bullet=True, space_before=6 if i else 0) for i, b in enumerate(bullets)],
           size=13)


def s_finder(D: Deck):
    s = D.new(dict(
        time=50, message="Bounds come from untrusted finders; each step is re-checked by ESBMC on small C harnesses.",
        say="This is how we use the two tools together. Untrusted finders propose facts: interval boxes for blocks of 24 neurons, where ESBMC replays the endpoint arithmetic and checks monotonicity lemmas, and, where boxes are too loose, exact-integer CROWN chains for neuron bounds and output margins. Every constant goes into a certificate, which is split into small straight-line C harnesses. On the right, a simplified ReLU lemma: assuming an already verified upper fact, it uses the deployed clamp helper and asserts that the ReLU output stays below it. A fact enters the proof only after its harnesses return VERIFIED.",
        next="Next: how these local results compose into a network-level claim.",
        detail="Harness kinds: affine chunks, ReLU chunks, the rounding lemma on the deployed kernel, per-instance "
               "breakpoint checks, margin clamp-closure. Profile paper-z3, loops fully unwound, 60 s and 4 GiB "
               "per call. Constants are recomputed in C, not carried as Python literals."),
        "Method", "Untrusted bounds, checked in C by ESBMC")
    d = Diagram("certificate_check", "Candidate generation vs. ESBMC checking")
    d.node("ib", 0.45, 1.1, 4.2, 0.85, [P("Interval propagation (untrusted)"),
                                         P("per-neuron boxes; ESBMC replays the endpoint arithmetic and checks monotonicity lemmas, 24-neuron blocks",
                                           size=11, bold=False)], style="finder", size=13, align="l")
    d.node("cr", 0.45, 2.15, 4.2, 0.85, [P("Integer CROWN (untrusted)"),
                                         P("chains for neuron bounds and target-vs-competitor margins",
                                           size=11, bold=False)], style="finder", size=13, align="l")
    d.node("cert", 0.45, 3.2, 4.2, 0.85, [P("Certificate → straight-line C harnesses"),
                                           P("affine, ReLU, rounding, breakpoint and margin-closure checks",
                                             size=11, bold=False)], style="key", size=13, align="l")
    d.edge("ib", "cr").edge("cr", "cert")
    D.diagram(d, s)
    code = [
        "int32_t raw   = nondet();  // pre-activation",
        "int32_t upper = nondet();  // VERIFIED fact",
        "__ESBMC_assume(-R <= raw && raw <= R);",
        "__ESBMC_assume(raw <= upper);",
        "__int128 z = clamp_to_signed_range_i128(raw, 16);",
        "__int128 h = z > 0 ? z : 0;          // ReLU",
        "__int128 ceil = upper > 0 ? upper : 0;",
        "__ESBMC_assert(ceil - h >= 0,",
        "    \"upper fact bounds ReLU output\");",
    ]
    L.shape(s, 4.85, 1.1, 4.7, 2.95, fill="F4F5FB", line=CARD_LINE, radius=0.06)
    L.text(s, 5.0, 1.17, 4.4, 0.28, [P("ReLU lemma harness (simplified)")], size=11, bold=True, color=INDIGO)
    L.text(s, 5.0, 1.47, 4.45, 2.4, [P(c) for c in code], size=10.5, font=L.MONO, line_spacing=1.05)
    takeaway(s, 4.3, "Facts enter the proof only once VERIFIED. For the certified images the boxes left all 42 margins "
                     "open; the CROWN chains closed them.", h=0.6)


def s_composition(D: Deck):
    s = D.new(dict(
        time=40, message="Layer contracts compose into the network property; the links between layers are essential.",
        say="Each layer has an admissible input region A and a proved output region G. ESBMC proves, per block or chain, that the C layer maps A into G. The links matter: the encoded input ball must fit the first A, each G must fit the next A, and the last G must keep every margin strictly positive. If all hold, every input in the ball is covered under the implemented integer semantics.",
        next="Which of these steps are proved by ESBMC, and which are trusted?",
        detail="Layer sizes: conv 5×5 stride 2 (6,144 outputs), conv (4,096), conv (3,072), 2×2 depthwise "
               "pooling stored dense (768), dense output (43). Interval boxes did not close the 84 output margins "
               "of the reported certified cases; CROWN chains did."),
        "Method", "Composition: verified pieces become a network claim")
    d = Diagram("certificate_composition", "Contract composition across the five layers")
    nodes = [("in", "Input ball", "encoded B_{ε}(x)", "soft"),
             ("l1", "L0 conv", "6,144 outputs", "box"), ("l2", "L1 conv", "4,096", "box"),
             ("l3", "L2 conv", "3,072", "box"), ("l4", "L3 pool", "768", "box"),
             ("l5", "L4 dense", "43 logits", "box"),
             ("out", "Margins", "42 strict margins", "key")]
    w, gap = 1.12, 0.211
    for i, (nid, h, t, st) in enumerate(nodes):
        d.node(nid, 0.45 + i * (w + gap), 1.2, w, 0.82, [P(h), P(t, size=10.5, bold=False)], style=st, size=12)
    for a, b in zip(nodes, nodes[1:]):
        d.edge(a[0], b[0])
    d.label(0.45, 2.08, 9.1, 0.3, [P("first arrow: input coverage (3) · inner: G_{l} ⊆ A_{l+1} (5) · last: strict margins (6) · "
                                    "equations index layers from 1")],
            size=10.5)
    D.diagram(d, s)
    eqs = [
        ("(3)", "Q_{in}(B_{ε}(x)) ⊆ A_{1}", "the encoded input ball fits the first assumption"),
        ("(4)", "∀a ∈ A_{l}:  f_{l}^{C}(a) ∈ G_{l}", "each layer's C computation, per block or chain"),
        ("(5)", "G_{l} ⊆ A_{l+1}   (l < L)", "contracts link: this is what makes pieces compose"),
        ("(6)", "G_{L} ⊆ { z : z_{c} > z_{k}, ∀k ≠ c }", "every reachable output keeps a positive margin"),
    ]
    for i, (n, e, t) in enumerate(eqs):
        y = 2.62 + i * 0.5
        L.text(s, 0.45, y, 0.5, 0.4, [P(n)], size=13, color=GREY, anchor="m")
        L.text(s, 0.95, y, 3.9, 0.4, [P(e)], size=15, font="Cambria", anchor="m")
        L.text(s, 4.95, y, 4.6, 0.4, [P(t)], size=13, color=GREY, anchor="m")


def s_trust(D: Deck):
    s = D.new(dict(
        time=45, message="ESBMC proves the obligations; composition and binding are trusted; the platform is outside.",
        say="What exactly is proved? ESBMC proves each obligation: the endpoint arithmetic and monotonicity lemmas behind the box facts, every chain step, the rounding and clamp lemmas, and the margin closure. The composition is a Python procedure we trust: one verified source per fact, linking chain steps, binding the certificate to the C arrays, which ESBMC only spot-checks, and a static overflow bound. After submission we also found that zero-product columns had not been asserted; they were checked separately and passed. The compiler, the board and the int16 build are outside the guarantee.",
        next="With that boundary in mind, here is the experimental setup.",
        detail="A post-submission re-audit with a closed coverage checker found that zero-product affine columns "
               "had not been rendered as assertions; 1,510 supplementary harnesses covering them were all VERIFIED "
               "(backup slide)."),
        "Method", "Trust boundary: proved, trusted, and outside")
    cols = [
        ("Proved by ESBMC", BLUE, WHITE, WHITE, [
            "Box facts: endpoint arithmetic and monotonicity lemmas", "Affine and ReLU chain steps",
            "Rounding and clamp lemmas", "Output-margin closure"]),
        ("Trusted procedure", "E8EAFE", INDIGO, TEXT, [
            "Dependency closure and chain-step linkage", "Layer-to-C binding (ESBMC on sampled rows)",
            "Interval argument for box facts", "Static overflow bound", "Input-encoder contract",
            "ESBMC 7.11 + Z3, pinned flags"]),
        ("Outside the guarantee", WHITE, GREY, TEXT, [
            "Compiler and binary", "AAOS, kernel, hardware", "Inputs outside B_{ε}(x)",
            "Compact int16 build (measured equality only)"]),
    ]
    for i, (h, fill, hc, tc, items) in enumerate(cols):
        x = 0.45 + i * 3.08
        L.shape(s, x, 1.15, 2.92, 3.05, fill=fill, line=LIGHT if fill == WHITE else fill, dash=fill == WHITE,
                radius=0.1)
        L.text(s, x + 0.18, 1.27, 2.6, 0.35, [P(h)], size=15, bold=True, color=hc)
        L.text(s, x + 0.18, 1.72, 2.6, 2.4, [P(t, bullet=True, space_before=4 if k else 0) for k, t in enumerate(items)],
               size=12 if len(items) > 5 else 13, color=tc)
    takeaway(s, 4.35, "Python links the harnesses to the stored weights and to each other. The original exports "
                     "needed supplementary checks for omitted zero-product columns (backup).", h=0.62)


def s_setup(D: Deck):
    D.section("Evaluation")
    s = D.new(dict(
        time=40, message="One deployed CNN, an 80-pair pre-registered test sample, and two platforms.",
        say="One five-layer CNN for 43 GTSRB classes, 14,123 neurons. Training and validation images are split by physical sign track; the official test set is separate. The C program reaches 91.35 percent on test and matches the Python integer reference bit for bit. We drew 80 test images with a fixed seed at a radius of one byte, and fixed the sample, source hashes, limits and outcome rules in a versioned protocol before any test run. Verification ran on an x86 host; execution on a VIM3 under Android Automotive.",
        next="RQ1: how many of the 80 pairs were certified?",
        detail="Research questions: RQ1 certification outcomes; RQ2 finder and ESBMC cost vs monolithic BMC; "
               "RQ3 latency, variability and memory on the Cortex-A73; RQ4 host-to-board integer parity. "
               "Box stage: 120 s, 6 GiB, 4 jobs; chain harnesses: 60 s, 4 GiB per call; jobs adjusted 4→12→6→4."),
        "Evaluation", "Experimental setup")
    cards = [
        ("Model and data", [
            "GTSRB: 31,379 train / 7,830 validation (split by sign track); 12,630 official test",
            "5-layer CNN: 14,123 neurons, 307,211 parameters",
            "Test accuracy: float32 91.32%, C 91.35%; 90% validation gate (Q3.4: 80.75%)"]),
        ("Pre-registered protocol", [
            "80 test images, seed 20260925",
            "ε = 1 raw byte, L∞",
            "Sample, hashes, limits and outcome rules fixed in a versioned protocol before any test run",
            "Development on validation data only"]),
        ("Tools and platforms", [
            "ESBMC 7.11.0 + Z3; 60 s, 4 GiB per chain harness",
            "Host: x86-64, 20 GB RAM (WSL2)",
            "Khadas VIM3: one thread on the A73 cluster; AAOS userdebug (Baklava pre-release)",
            "GCC 13.3, -O2, static AArch64"]),
    ]
    for i, (h, items) in enumerate(cards):
        card(s, 0.45 + i * 3.08, 1.15, 2.92, 2.95, h, items, size=12)
    L.text(s, 0.45, 4.35, 9.1, 0.5, [P("RQ1 certification · RQ2 cost · RQ3 latency and memory on the "
                                       "Cortex-A73 · RQ4 host-to-board parity")],
           size=13, color=INDIGO, bold=True)


def s_rq1(D: Deck):
    rows = read_csv("rq1_outcomes.csv")
    s = D.new(dict(
        time=70, message="One pair certified in the pre-registered run, two after the disclosed rerun; 70 unresolved.",
        say=("Here are all 80 pairs; the denominator never shrinks. In the pre-registered primary run one pair was "
             "certified. We then resumed the checks that the host memory guard had aborted, with the same "
             "certificates, harnesses and per-call limits but fewer parallel jobs. One more pair completed: 2 of "
             "80, 2.5 percent, Wilson interval 0.7 to 8.7. Eight images are already wrong at the centre, so the "
             "property fails there without any perturbation. For 54 pairs the finder could not bound the margin "
             "above zero, and 16 were stopped again by memory. Those 70 are unresolved, in either direction: no "
             "solver produced a concrete counterexample, but we also ran no falsification search."),
        next="What did the two certificates cost, and why not run ESBMC on the whole network?",
        detail="If every finder-positive pair had verified, the rate would be 18/80 = 22.5% [14.7, 32.8]: the "
               "ceiling of this finder on the test sample. Among the 72 correctly classified pairs: 1/72 primary, "
               "2/72 with the rerun. The rerun resumed each aborted image at the aborted layer; 04083 finished "
               "layer 4 with four jobs, and aggregation re-checked all 50,851 harness hashes. Median worst screen "
               "margin of the 54 finder-inconclusive pairs: −6,038.5. Do not say 'no obligation failed': the box "
               "stage of each certified image has 84 FAILED abstract margin checks (see slide 13)."),
        "RQ1 · Certification", "One pair certified in the primary run, two after the rerun")
    rows = rows[::-1]                      # bar charts plot bottom-up
    cats = [r["run"] for r in rows]
    series = [("Certified", [int(r["certified"]) for r in rows]),
              ("Checker inconclusive (memory guard)", [int(r["checker_inconclusive"]) for r in rows]),
              ("Finder inconclusive (relaxation gap)", [int(r["finder_inconclusive"]) for r in rows]),
              ("Misclassified at centre", [int(r["misclassified"]) for r in rows])]
    gf = L.bar_chart(s, 0.35, 1.05, 5.9, 3.0, cats, series, [BLUE, "8C88F8", "C9CCDA", GREY],
                     horizontal=True, stacked=True, legend=True, label_colors=[WHITE, WHITE, TEXT, WHITE],
                     axis_max=80, gap=45, size=11, show_val_axis=False)
    gf.chart.plots[0].series[0].data_labels.show_value = False
    L.text(s, 0.45, 4.1, 5.8, 0.3, [P("n = 80 pairs, ε = 1 byte; 95% Wilson CIs. Rerun: same certificates, "
                                      "harnesses and per-call limits; fewer parallel jobs.")], size=10, color=GREY)
    for k, (num, lab, ci, col) in enumerate([("1 / 80", "pre-registered primary run", "1.25%, 95% CI [0.2, 6.7]", INDIGO),
                                             ("2 / 80", "after the disclosed rerun", "2.5%, 95% CI [0.7, 8.7]", BLUE)]):
        y = 1.0 + k * 1.12
        L.text(s, 6.55, y, 3.0, 0.5, [P(num, size=28, bold=True, color=col)], anchor="m")
        L.text(s, 6.55, y + 0.5, 3.0, 0.5, [P(lab, size=11), P(ci, size=11, bold=True)])
    L.shape(s, 6.55, 3.3, 3.0, 0.75, fill=CARD, line=CARD_LINE, paras=[
        P("8 wrong at centre · 70 unresolved", bold=True),
        P("no concrete counterexample; no falsification search run", size=10.5, color=GREY)],
        size=12, align="l", margin=0.12)
    takeaway(s, 4.45, "Unresolved = unknown, in either direction: 54 relaxation gaps, 16 memory aborts.", h=0.45)


def s_rq2(D: Deck):
    s = D.new(dict(
        time=60, message="Direct ESBMC hit the budget at layer 0; two composed certificates closed for the whole network.",
        say="This table holds two different experiments. On top, ESBMC run directly on the compact int16 C, for a validation image and an interval property: the whole network timed out at 600 seconds; 24 first-layer outputs verified with 12 free bytes; 18 free bytes or 48 outputs ran out of memory. Below, the composed proof on the int64 file for the two certified test images. The box stage verified all 589 blocks, but its margin checks failed: boxes forget correlations between logits. The chain stage then proved all 42 margins, with about 50 thousand ESBMC calls and 12 to 20 hours summed over calls; not wall-clock, not CPU time.",
        next="Now the board: what does the C program cost at run time?",
        detail="So the table documents where the configurations we tried stopped; it does not isolate the causal "
               "effect of decomposition (different file, image, property and per-call budget). Box stage per "
               "certified image: 689 calls, 605 VERIFIED, 84 FAILED (42 interval margins + 42 abstract witnesses; "
               "required_for_certificate = false). 04083 partly ran at 12 concurrent jobs, hence its larger time and "
               "aggregate RSS. Finder time 109–110 s."),
        "RQ2 · Cost and scalability", "Direct ESBMC stalls; two composed proofs close")
    rows = [["Configuration", "Neurons", "ESBMC time", "Calls", "Peak RSS", "Outcome"]]
    groups = []
    last = None
    for r in read_csv("rq2_cost.csv"):
        if r["group"] != last:
            groups.append(len(rows))
            rows.append([r["group"], "", "", "", "", ""])
            last = r["group"]
        rows.append([r["configuration"], r["neurons"], r["esbmc_time"], r["calls"], r["peak_rss"], r["outcome"]])
    L.table(s, 0.45, 1.02, 9.1, rows, [2.75, 0.85, 1.6, 0.85, 1.0, 2.05], row_h=0.255, size=10.5,
            group_rows=groups, align=["l", "r", "r", "r", "r", "l"])
    t = s.shapes[-1].table
    for i, r in enumerate(rows):
        if r[5] == "VERIFIED":
            for run in t.cell(i, 5).text_frame.paragraphs[0].runs:
                run.font.color.rgb = L.rgb(BLUE)
                run.font.bold = True
    L.text(s, 0.45, 3.66, 9.1, 0.5, [
        P("¹ Box stage: 589/589 blocks VERIFIED; its 42 interval-margin and 42 abstract-witness checks FAILED (the box "
          "admits unreachable logit combinations); the chain stage then proved all 42 margins. ESBMC time is summed "
          "over calls; chain RSS is aggregated over parallel jobs, each call ≤ 4 GiB.")], size=9.5, color=GREY)
    stats = [("24 of 14,123", "layer-0 outputs verified directly (12 free bytes); 48 attempted: out of memory"),
             ("≈ 49k–51k calls", "chain stage, 12–20 h summed ESBMC time per certified image"),
             ("177–188 µs", "per exported multiply term, observed above ≈ 4k terms per harness")]
    for i, (big, small) in enumerate(stats):
        x = 0.45 + i * 3.08
        L.shape(s, x, 4.22, 2.92, 0.86, fill=CARD, line=CARD_LINE, radius=0.08)
        L.text(s, x + 0.12, 4.25, 2.7, 0.33, [P(big)], size=15, bold=True, color=BLUE)
        L.text(s, x + 0.12, 4.57, 2.7, 0.5, [P(small)], size=10.5, color=GREY)


def s_rq34(D: Deck):
    rows = read_csv("rq3_board.csv")
    s = D.new(dict(
        time=70, message="Both integer builds reproduce the host logits on the board; both are slower than float32; "
                         "only the uncertified int16 build saves memory.",
        say=("This is Figure 2 of the paper, laid out side by side, for three builds: float32, the int64 file "
             "linked to the certificates, and a compact int16 file with the same arithmetic. Panel a: validation "
             "accuracy, 90.36 against 90.24 percent; that is 7,075 against 7,066 correct images, and the axis "
             "starts at 89.5. Both integer builds reproduced all 43 host logits on all 7,830 images. Panel b: one "
             "pass of encode plus forward per image, one thread on the A73 cluster. Medians are 31.7 milliseconds "
             "for int64 and 27.9 for int16, against 22.0 for float32. Panel c, from a separate one-image run: only "
             "the compact build uses less memory than float32. And the compact file is linked to the certified one "
             "only by identical outputs, not by a proof."),
        next="Why is the integer code slower here? We looked at the machine code.",
        detail="Values from the board JSONL (paper Fig. 2): single-pass median 21.99 / 31.68 / 27.94 ms, p95 "
               "22.13 / 31.85 / 28.08 ms. Three passes (23,490 inferences per build): 21.99 / 31.67 / 27.75 ms, "
               "ratios 1.44× and 1.26×. taskset -c 2-5 (A73 cluster), one thread. Maxima: see backup 25."),
        "RQ3–RQ4 · On-target execution", "Logits match the host; integer builds are slower")
    cats = [r["build"] for r in rows]
    colors = [FIG_FLOAT, FIG_INT64, FIG_INT16]
    w, x0, gap = 2.98, 0.32, 0.08
    L.bar_chart(s, x0, 1.0, w, 2.62, cats, [("Accuracy (%)", [float(r["val_accuracy"].rstrip("%")) for r in rows])],
                [FIG_FLOAT], number_format='0.00"%"', axis_format="0.0", point_colors=colors, axis_min=89.5,
                axis_max=90.7, major_unit=0.5, gap=45, title="(a) Validation accuracy (%)", size=10)
    L.bar_chart(s, x0 + w + gap, 1.0, w, 2.62, cats,
                [("Median", [float(r["latency_median_ms"]) for r in rows]),
                 ("P95", [float(r["latency_p95_ms"]) for r in rows])],
                [FIG_FLOAT, FIG_P95], number_format="0.00", axis_format="0", axis_max=40, major_unit=10, gap=60,
                legend=True, legend_pos="top", patterns=[None, "wdUpDiag"], title="(b) Inference latency (ms)",
                size=10, label_size=7)
    L.bar_chart(s, x0 + 2 * (w + gap), 1.0, w, 2.62, cats, [("Peak RSS (KiB)", [int(r["rss_kib"]) for r in rows])],
                [FIG_FLOAT], number_format="#,##0", point_colors=colors, axis_max=3600, major_unit=1000, gap=45,
                title="(c) Peak resident memory (KiB)", size=10)
    L.text(s, 0.45, 3.63, 9.1, 0.4, [
        P("(a) 7,075 / 7,066 / 7,066 of 7,830 correct; axis starts at 89.5%.  (b) One pass, encode + forward, one "
          "thread with affinity to the four A73 cores.  (c) Separate run: one image × 1,000 passes.")],
        size=9.5, color=GREY)
    L.shape(s, 0.45, 4.1, 2.2, 0.95, fill=CARD, line=CARD_LINE, radius=0.08, paras=[
        P("100%", size=26, bold=True, color=BLUE), P("integer parity", size=11, color=GREY)], align="c", margin=0.05)
    L.shape(s, 2.8, 4.1, 6.75, 0.95, fill=CARD, line=CARD_LINE, radius=0.08, paras=[
        P("Both integer builds vs. host: 7,830 validation images × 43 logits, max error 0 (measured, not a proof "
          "of binary equivalence)."),
        P("int64 (certificate-linked) 1.44× and int16 (compact) 1.27× slower than float32; only int16 saves RSS.",
          space_before=4)], size=11.5, align="l", margin=0.15)


def s_slowdown(D: Deck):
    s = D.new(dict(
        time=40, message="No inspected MAC loop uses NEON; the integer loops are longer scalar sequences — a plausible "
                         "contributor, not a measured cause.",
        say=("We disassembled the binaries that ran on the board. None of the inspected multiply-accumulate loops "
             "uses NEON, not even float32. The float loop is six scalar instructions per weight. The integer loop "
             "is ten: the 128-bit product needs mul and smulh, and the 128-bit sum needs adds and adc. On the x86 "
             "host the compact build is faster than float32. So this longer sequence is a plausible contributor to "
             "the gap on the A73; we measured whole inferences, not cycles."),
        next="Let me summarize what these results do not show.",
        detail="Listing order as in loops.txt (int16; the int64 loop is identical with ldr instead of ldrsh). "
               "GCC 13.3 -O2 does not vectorize a float reduction without -ffast-math; -ffp-contract=off also "
               "prevents fmadd. The static envelope (max 33,948,696,576 < 2^35) would allow a 64-bit accumulator "
               "(smaddl); that would be a new file needing its own certificate — not measured."),
        "RQ3 · Why slower", "Why the integer builds are slower on this board")
    loops = [("float32 loop: 6 scalar instructions per weight",
              ["ldr", "ldr", "fmul", "fadd", "cmp", "b.ne"], set()),
             ("int16 loop: 10 scalar instructions per weight (int64: same, with ldr)",
              ["ldrsh", "add", "ldrsh", "mul", "smulh", "adds", "mov", "adc", "cmp", "b.ne"], {3, 4, 5, 7})]
    y = 1.12
    for h, ins, hi in loops:
        L.text(s, 0.45, y, 9.1, 0.3, [P(h)], size=14, bold=True)
        for k, op in enumerate(ins):
            L.shape(s, 0.45 + k * 0.9, y + 0.38, 0.8, 0.46, fill=BLUE if k in hi else WHITE,
                    line=BLUE if k in hi else LIGHT, paras=[P(op)], size=13, color=WHITE if k in hi else TEXT,
                    radius=0.08)
            s.shapes[-1].text_frame.paragraphs[0].runs[0].font.name = L.MONO
        y += 1.08
    L.text(s, 0.45, y - 0.15, 9.1, 0.28, [P("Highlighted: 64×64→128-bit product (mul + smulh) and 128-bit add with "
                                           "carry (adds + adc). Instruction order as disassembled.")],
           size=11, color=BLUE)
    facts = [("No NEON", "in the inspected multiply-accumulate loops of any build (GCC 13.3, -O2)"),
             ("x86-64 host", "int16 build faster than float32 (1.99 vs. 2.38 ms)"),
             ("Interpretation", "plausible contributor, not a measured cause: no cycle counts; not intrinsic to Q7.8")]
    for i, (h, t) in enumerate(facts):
        x = 0.45 + i * 3.08
        L.shape(s, x, 3.55, 2.92, 1.25, fill=CARD, line=CARD_LINE, radius=0.08)
        L.text(s, x + 0.15, 3.63, 2.62, 0.3, [P(h)], size=14, bold=True, color=INDIGO)
        L.text(s, x + 0.15, 3.97, 2.62, 0.8, [P(t)], size=12)


def s_limitations(D: Deck):
    D.section("Conclusions")
    s = D.new(dict(
        time=35, message="The guarantees are local, conditional and costly; the scope is one network, one radius, one board.",
        say="Three limits matter most. First, bound precision: for 54 test pairs the finder could not prove the margin; on two validation images the loss came mostly from intermediate bounds, but we have not shown that for all 54. Second, cost: about 50 thousand calls and 12 to 20 hours of summed ESBMC time per image, and 16 memory aborts. Third, scope: one network, one radius, resized crops, and a network claim that depends on trusted composition. On Android Automotive we ran a native executable; no service or HAL is involved.",
        next="To close, three findings."),
        "Limitations", "What these results do not show")
    items = [
        ("Finder precision", "54 / 80 pairs stopped at the CROWN relaxation; loose intermediate bounds at ε = 1"),
        ("Verification cost", "≈ 50k calls and 12–20 h summed ESBMC time per image; 16 memory aborts"),
        ("Scope", "One CNN, one radius (ε = 1 byte), GTSRB crops; no physical perturbations"),
        ("Trust base", "Composition, binding, overflow bound, ESBMC and Z3 trusted; compiler and binary not verified"),
        ("AAOS role", "Native executable via adb shell; no AAOS service, API or HAL used or verified"),
        ("Performance claims", "No optimized runtime benchmarked; int16 build not certified"),
    ]
    for i, (h, t) in enumerate(items):
        x = 0.45 + (i % 3) * 3.08
        y = 1.12 + (i // 3) * 1.78
        L.shape(s, x, y, 2.92, 1.6, fill=CARD, line=CARD_LINE, radius=0.08)
        L.text(s, x + 0.15, y + 0.1, 2.62, 0.32, [P(h)], size=14, bold=True, color=INDIGO)
        L.text(s, x + 0.15, y + 0.48, 2.62, 1.05, [P(t)], size=13)


def s_conclusion(D: Deck):
    s = D.new(dict(
        time=40, message="Three findings: composition reaches the whole network; bounds and resources limit it; the "
                         "board logits match, but the integer builds are slower.",
        say="Three findings. First, by composing ESBMC-checked obligations we certified the complete deployed C for one of 80 test regions, and two after the rerun; ESBMC run directly on a C file verified at most 24 first-layer outputs. Second, bound precision and memory stopped the rest; we have no concrete counterexample, and we did not search for one. Third, the integer builds matched the host logits on the board, but the certificate-linked build took 31.7 against 22.0 milliseconds, and only the uncertified compact build saved memory.",
        next="Thank you; I am happy to take questions."),
        "Conclusions", "Three findings")
    items = [
        ("Whole-network certification by composition", "1 / 80 test regions in the primary run, 2 / 80 after the "
                                                       "rerun; direct ESBMC verified at most 24 layer-0 outputs."),
        ("Limited by bound precision and resources", "54 relaxation gaps and 16 memory aborts; no concrete "
                                                     "counterexample, and no falsification search was run."),
        ("Board logits match; integer builds slower", "Certificate-linked int64: 31.7 vs. 22.0 ms for float32 (1.44×); "
                                                      "only the uncertified int16 build reduces RSS."),
    ]
    for i, (h, t) in enumerate(items):
        y = 1.12 + i * 1.0
        number_badge(s, 0.45, y + 0.1, i + 1, d=0.55)
        L.text(s, 1.2, y, 8.35, 0.36, [P(h)], size=16, bold=True)
        L.text(s, 1.2, y + 0.38, 8.35, 0.55, [P(t)], size=13, color=GREY)
    takeaway(s, 4.25, "Next: tighter intermediate bounds · input splitting with a proved composition rule · "
                      "cheaper harness encodings", h=0.65)


def s_questions(D: Deck):
    s = D.new(dict(
        time=10, message="Close and invite questions.",
        say="Thank you for your attention. I am happy to take questions.",
        detail="Backup slides follow: arithmetic, harnesses, trust base and re-audit, inconclusive outcomes, rerun, "
               "scalability, A73 performance, AAOS scope, and comparisons with QNNVerifier, CEG4N and Quadapter.",
        title="Questions"))
    L.picture(s, ASSETS / "watermark_sidia.png", 8.62, 0.3, h=0.3)
    L.text(s, 0.45, 1.2, 9.1, 0.9, [P("Thank you — questions?", size=36, bold=True, color=BLUE)], align="c", anchor="m")
    L.text(s, 0.45, 2.2, 9.1, 0.4, [P("{souza.joao, gustavo.torres, wesley.borges, david.ferreira, janislley.sousa}@sidia.com")],
           size=13, color=GREY, align="c")
    L.shape(s, 1.2, 3.05, 7.6, 1.15, fill=CARD, line=CARD_LINE, radius=0.08, paras=[
        P("Acknowledgment", bold=True, color=INDIGO, size=12),
        P("This work was supported by the Sidia Institute of Science and Technology, in partnership with Samsung "
          "Eletrônica da Amazônia LTDA, under Informatics Law n. 8387/91 and Art. 39 of Decree 10.521/2020.",
          size=11)], align="l", margin=0.18)


# ==================================================================== backup slides
def b_arith(D: Deck):
    D.section("Backup")
    s = D.new(dict(
        time=0, message="Backup: the exact per-neuron arithmetic in the generated C.",
        say=("This is the per-neuron code the generator emits, shortened. The accumulator is signed 128-bit. "
             "Rounding is half away from zero on the dot product, then the bias is added, then the value is "
             "clamped to the 16-bit range, ReLU is applied on hidden layers, and the value is clamped again. "
             "Overflow of the accumulator is excluded by a Python-computed static bound, which is part of the "
             "trusted base; sampled ESBMC arithmetic-safety checks are separate."),
        detail="Helper names are those of the deployed file (mac_i128, div_round_half_away_from_zero_i128, "
               "clamp_to_signed_range_i128). Measured layer accumulators stay below 2^35."),
        "Backup", "Bit-precise semantics: pseudocode for a hidden layer")
    code = [
        "for (int o = 0; o < OUT; ++o) {",
        "    __int128 acc = 0;",
        "    for (int i = 0; i < IN; ++i)",
        "        acc = mac_i128(acc, W[o][i], in[i]);   // acc + (__int128)w * a",
        "    __int128 v = div_round_half_away_from_zero_i128(acc, 1 << 8)",
        "                 + (__int128)B[o];",
        "    v = clamp_to_signed_range_i128(v, 16);      // [-32768, 32767]",
        "    if (v < 0) v = 0;                           // ReLU (absent in the output layer)",
        "    v = clamp_to_signed_range_i128(v, 16);",
        "    out[o] = (int64_t)v;                        // int16_t in the compact build",
        "}",
    ]
    L.shape(s, 0.45, 1.1, 9.1, 2.85, fill="F4F5FB", line=CARD_LINE, radius=0.06)
    L.text(s, 0.65, 1.2, 8.8, 2.85, [P(c) for c in code], size=12, font=L.MONO, line_spacing=1.05)
    facts = ["Rounding: (n + 128) / 256 for n ≥ 0, mirrored for n < 0 (C truncating division)",
             "The benchmark resizes the image; the certified region starts at the resized RGB bytes (byte b → code b)",
             "Arg-max: lowest index wins ties; the property's strict inequality excludes ties"]
    L.text(s, 0.45, 4.1, 9.1, 0.95, [P(f, bullet=True, space_before=3) for f in facts], size=12)


def b_harness(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: how a certificate becomes C harnesses.",
        say=("A certificate contains box facts and CROWN chains. The checker renders them into straight-line "
             "harnesses, with constants recomputed in C. Affine chunks assert the exact integer coefficients of a "
             "back-substitution step; ReLU chunks use five shared lemma classes; a rounding lemma is proved on the "
             "deployed kernel; breakpoint checks and a margin clamp-closure finish the chain. All loops are fully "
             "unwound. The per-layer counts on the right are from the hardened run on validation image 3652, where "
             "all 58,695 harnesses were verified."),
        detail="Validation pilot 3652 is development data, not a test result."),
        "Backup", "From certificate to ESBMC harnesses")
    kinds = [("Box blocks", "endpoint replay and monotonicity lemmas, 24 neurons per block, 120 s"),
             ("Affine chunks", "exact integer coefficients and constants of each back-substitution step"),
             ("ReLU lemmas", "five shared classes: bound-free, no-saturation, lower, upper, two-sided"),
             ("Rounding lemma", "proved once on the deployed rounding kernel"),
             ("Breakpoint checks", "per-instance ReLU case selection"),
             ("Margin closure", "clamp-closure of each target-vs-competitor margin")]
    for i, (h, t) in enumerate(kinds):
        y = 1.1 + i * 0.6
        L.text(s, 0.45, y, 1.9, 0.5, [P(h)], size=13, bold=True, color=INDIGO, anchor="m")
        L.text(s, 2.35, y, 3.3, 0.55, [P(t)], size=12, anchor="m")
    rows = [["Layer", "Harnesses", "Summed h"]] + [[r["layer"], r["harnesses"], r["hours"]]
                                                  for r in read_csv("validation_pilot_layers.csv")]
    L.table(s, 6.0, 1.1, 3.55, rows, [1.05, 1.3, 1.2], row_h=0.36, size=12, align=["l", "r", "r"])
    for j in range(3):
        for r in s.shapes[-1].table.cell(len(rows) - 1, j).text_frame.paragraphs[0].runs:
            r.font.bold = True
    L.text(s, 6.0, 4.0, 3.55, 0.7, [P("Validation pilot 3652, hardened run (ε = 1): all 58,695 VERIFIED, 13.92 h "
                                       "summed. Development data, not a test result.")], size=11, color=GREY)
    L.text(s, 0.45, 4.75, 9.1, 0.3, [P("Profile paper-z3; loops fully unwound; 60 s and 4 GiB per chain harness; "
                                       "constants recomputed in C.")], size=11, color=GREY)


def b_trust(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: the trust base, and the post-submission coverage re-audit.",
        say=("These are the components the network-level claim relies on but ESBMC does not prove. After submission "
             "we found that the original exports lacked assertions for zero-product affine columns, and that two "
             "structural checks were missing: a chain could skip a layer, and a fact could cite another neuron's "
             "chain. Both test exports pass the added structural checks. The missing columns were checked in "
             "supplementary harnesses with the original settings: 241 for 06267 and 264 for 04083, all VERIFIED. "
             "Across seven saved exports that is 1,510 harnesses. The status of both test exports is accepted with "
             "supplement: the published results stand, but their justification now includes this later evidence."),
        detail="Zero-product columns: 448 (06267) and 535 (04083). Coverage complete in all 35 shards of 7 exports "
               "(2 test, 5 validation); 241 s summed ESBMC time for the supplement. Old shard summaries never edited."),
        "Backup", "Trust base and post-submission re-audit")
    trusted = ["Harness translation: each C expression encodes its obligation",
               "Step linkage and closure arithmetic in the Python checker",
               "Layer-to-C array binding (ESBMC corroborates sampled rows)",
               "Encoder correspondence for the input box",
               "Interval argument for box facts (sign-dependent endpoints)",
               "Accumulator overflow: static Python envelope, not an ESBMC proof",
               "ESBMC 7.11 and Z3 under the pinned paper-z3 flags",
               "Compiler, libc and hardware"]
    card(s, 0.45, 1.1, 5.0, 3.85, "Trusted, not proved by ESBMC", trusted, size=11.5)
    L.shape(s, 5.7, 1.1, 3.85, 3.85, fill=WHITE, line=BLUE, radius=0.08)
    L.text(s, 5.88, 1.2, 3.5, 0.3, [P("Post-submission re-audit")], size=14, bold=True, color=BLUE)
    L.text(s, 5.88, 1.5, 3.5, 0.3, [P("supplementary, not in the paper")], size=11, color=GREY)
    L.text(s, 5.88, 1.85, 3.5, 0.55, [P("241 + 264", size=26, bold=True, color=BLUE)], anchor="m")
    L.text(s, 5.88, 2.42, 3.5, 2.5, [
        P("supplementary harnesses for the omitted zero-product columns of 06267 and 04083, **all VERIFIED**"),
        P("Added structural checks (layer skipping; wrong-neuron citation): both test exports pass", space_before=5),
        P("Status: accepted with supplement. Across 7 exports: 1,510 harnesses; 35/35 shards complete",
          space_before=5)], size=11)


def b_inconclusive(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: what each outcome means, the test ceiling, and the validation diagnostics.",
        say=("Finder-inconclusive means the untrusted CROWN bound stayed below one for at least one competitor; that "
             "is a property of the relaxation, not a reachable counterexample. Checker-inconclusive means the finder "
             "was positive but host free memory fell below the 6 GiB guard; in-flight chain obligations ended "
             "UNKNOWN or MEMOUT. On the test sample, 18 pairs were finder-positive, so 22.5 percent is the ceiling "
             "of this finder. Separately, on two validation images, the bound lost a few hundred units with exact "
             "intermediate bounds but thousands with the inherited ε = 1 bounds; refinements improved bounds but "
             "certified no extra image. That diagnosis covers two validation images, not all 54 test pairs."),
        detail="Validation campaign of 2026-10-14 (n = 20, seed 20261014): 5/20 VERIFIED; a separate sample, never "
               "pooled with the test cohort."),
        "Backup", "Inconclusive outcomes: meaning and causes")
    rows = [["Outcome (test, with rerun)", "Count", "Meaning"],
            ["Misclassified", "8", "Deployed C wrong at the centre image: property fails without perturbation"],
            ["Finder inconclusive", "54", "CROWN margin bound < 1 for ≥ 1 competitor (median −6,038.5)"],
            ["Checker inconclusive", "16", "Finder positive; host memory guard stopped the chain checks"],
            ["Concrete counterexample", "0", "None produced by a solver; no falsification search was run"],
            ["Certified", "2", "Every required obligation VERIFIED and closure complete"]]
    L.table(s, 0.45, 1.05, 9.1, rows, [2.4, 0.7, 6.0], row_h=0.34, size=11.5, align=["l", "r", "l"], bold_cols=(0,))
    L.text(s, 0.45, 3.2, 9.1, 0.3, [P("Test ceiling: 18 / 80 finder-positive = 22.5% [14.7, 32.8] if all had "
                                      "verified (paper §V-A)")], size=12, bold=True)
    L.text(s, 0.45, 3.6, 9.1, 0.3, [P("Post-submission diagnostics: two validation images, supplementary")], size=13,
           bold=True, color=INDIGO)
    L.text(s, 0.45, 3.95, 9.1, 1.1, [
        P("ε = 0 control loses 184–333 units; with inherited ε = 1 intermediate bounds, 2,600–4,500", bullet=True),
        P("Slope search, input split and relational facts improved bounds (−876 → −647) but certified no extra image",
          bullet=True),
        P("Not generalized to the 54 test pairs", bullet=True)], size=12)


def b_rerun(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: what the disclosed rerun changed, and what it did not.",
        say=("The workstation froze and rebooted three times during the campaign because the Linux page cache "
             "starved host memory. The protocol was amended three times, changing only the number of parallel "
             "ESBMC jobs. Obligations, per-call limits, solver profile, pinned sources, certificates, sample and "
             "outcome rules were unchanged; the number of jobs changed only whether a check finished before a memory abort. "
             "The rerun resumed each aborted image at the aborted layer shard. Image 04083 finished layer 4 with "
             "four jobs, and aggregation re-checked all 50,851 harness hashes. The other 16 aborted again."),
        detail="Amendments: 7aa4a929 (4→12 jobs), b390496e (12→6), 23e4fcf3 (6→4). Two ledgers are kept: "
               "results_preregistered_primary.json and results.json."),
        "Backup", "The disclosed rerun")
    L.text(s, 0.45, 1.1, 4.4, 0.3, [P("Unchanged")], size=14, bold=True, color=INDIGO)
    L.text(s, 0.45, 1.45, 4.4, 2.2, [P(t, bullet=True) for t in [
        "Certificates, harnesses and obligations", "Per-call limits: 60 s, 4 GiB", "Solver profile and pinned sources",
        "Image sample, ε and outcome rules"]], size=13)
    L.text(s, 5.1, 1.1, 4.45, 0.3, [P("Changed (resource-only amendments)")], size=14, bold=True, color=INDIGO)
    L.text(s, 5.1, 1.45, 4.45, 2.2, [P(t, bullet=True) for t in [
        "Parallel ESBMC jobs: 4 → 12 → 6 → 4", "Cause: three host freezes (page cache starving RAM)",
        "Resume at the aborted layer; completed shards reused"]], size=13)
    d = Diagram("rerun_04083", "Image 04083 across the primary run and the rerun")
    d.node("l03", 0.45, 3.45, 2.6, 0.8, [P("L0–L3 shards"), P("all VERIFIED, 12 jobs (primary)", size=11, bold=False)],
           style="soft", size=12)
    d.node("l4a", 3.3, 3.45, 2.6, 0.8, [P("L4 shard"), P("aborted twice by memory guard (12, 6 jobs)", size=11, bold=False)],
           style="muted", size=12)
    d.node("l4b", 6.15, 3.45, 3.4, 0.8, [P("L4 at 4 jobs: 2,720 VERIFIED"),
                                         P("50,851 harness hashes re-checked → certified", size=11, bold=False)],
           style="key", size=12)
    d.edge("l03", "l4a").edge("l4a", "l4b")
    D.diagram(d, s)
    L.text(s, 0.45, 4.35, 9.1, 0.75, [P("Primary: 1 / 80 certified, 17 checker-inconclusive.  With rerun: 2 / 80, 16. "
                                       "Both reported; 95% Wilson CIs. The 17th abort (072) occurred at 13:19, before amendment 3."),
                                     P("Protocol drafted with n = 100, cut to the first 80 of the same seeded draw before "
                                       "any test run (budget).")], size=12, color=GREY)


def b_scal(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: where the verification cost went, and what we did not measure.",
        say=("In our runs, checking cost per exported multiply term was flat at 177 to 188 microseconds above about "
             "4,000 terms per harness. Layer 2 took the largest share: 56 and 58 percent of summed chain time for "
             "the two test certificates. Splitting harnesses more finely added calls without lowering total time. "
             "Depth is the harder wall: on a deeper model explored during model selection, sound interval boxes at "
             "one byte saturated to the full 16-bit range by block 4. We did not sweep the radius or network size."),
        detail="Layer 2 hours: 6.66 of 11.82 (06267), 11.97 of 20.48 (04083); pilot 3652: 7.97 of 13.92. The paper "
               "states 57–69%. Wall time per validation image: screening ≈ 35–45 s; box stage ≈ 650–800 s; "
               "checking 3–5 h at 4 jobs. Deeper model: conv24_48_96_128_dense384, 91.54% test; block 5 gave no "
               "verdict after ≈ 22 min at 20.3 GB."),
        "Backup", "Verification scalability")
    stats = [("Observed cost per term", "177–188 µs per exported multiply term above ≈ 4k terms per harness"),
             ("Layer 2", "largest share: 56% (06267) and 58% (04083) of summed chain time"),
             ("Finer splits", "in our runs added calls without reducing total time"),
             ("Depth", "deeper model (model selection): interval boxes vacuous by block 4")]
    for i, (h, t) in enumerate(stats):
        x = 0.45 + (i % 2) * 4.62
        y = 1.12 + (i // 2) * 1.35
        L.shape(s, x, y, 4.48, 1.18, fill=CARD, line=CARD_LINE, radius=0.08)
        L.text(s, x + 0.15, y + 0.1, 4.2, 0.35, [P(h)], size=15, bold=True, color=BLUE)
        L.text(s, x + 0.15, y + 0.5, 4.2, 0.65, [P(t)], size=12)
    L.text(s, 0.45, 3.95, 9.1, 0.9, [
        P("Not measured: a radius sweep (only ε = 1 attempted) and a controlled sweep over network size "
          "(one deployed architecture verified).", bullet=True),
        P("Direct ESBMC (compact int16 C, validation 3652): 24 outputs with ≤ 12 free bytes; 18–24 free bytes or 48 "
          "outputs exceeded ≈ 5 GB.", bullet=True)], size=12)


def b_a73(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: complete performance table, A73 and host.",
        say=("This table puts the board and host numbers side by side. The ordering of int16 and float32 flips "
             "between platforms, which is why we do not call the slowdown intrinsic. The certificate-linked int64 "
             "file has the largest static size and resident set; only the compact int16 build is smaller than "
             "float32."),
        detail="A73: three passes over 7,830 images (23,490 inferences per build), taskset -c 2-5, one thread; memory "
               "in a separate one-image × 1,000 run. Static size: GNU size text + data, decimal MB, BSS excluded. "
               "The depthwise 2×2 layer is stored dense in all builds (767 of 147,456 entries non-zero)."),
        "Backup", "Cortex-A73 and host performance")
    rows = [["Build", "A73 median, 3 passes (ms)", "Host median (ms)", "Peak RSS (KiB)", "text + data (MB)"]] + \
        [[r["build"], r["a73_3pass_ms"], r["host_ms"], f'{int(r["rss_kib"]):,}', r["static_size"].replace(" MB", "")]
         for r in read_csv("rq3_board.csv")]
    L.table(s, 0.45, 1.1, 9.1, rows, [2.5, 1.85, 1.5, 1.55, 1.7], row_h=0.42, size=12.5,
            align=["l", "r", "r", "r", "r"], bold_cols=(0,))
    L.text(s, 0.45, 2.95, 9.1, 1.95, [
        P("Host x86-64: int16 is faster than float32 (1.99 vs. 2.38 ms); on the A73 it is slower.", bullet=True),
        P("No NEON in the inspected MAC loops; float32 6 scalar instructions per weight, integer builds 10.", bullet=True),
        P("A 64-bit accumulator (smaddl) or an optimized runtime (e.g. TFLite int8) would be a different artifact, "
          "not covered by the certificate, and was not benchmarked.", bullet=True),
        P("No warm-up discarded; frequency not observable. Three-pass maxima 59.4 / 68.6 / 65.1 ms "
          "(float / int64 / int16), cause unknown.", bullet=True)], size=12.5)


def b_aaos(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: what the Android Automotive part does and does not claim.",
        say=("Android Automotive is the deployment target. We ran the certified C, unmodified, as a native "
             "executable in an AAOS build on the VIM3, and its integer outputs matched the host. We did not "
             "integrate it into an AAOS service, a vehicle HAL or an app, and we verify nothing in the operating "
             "system. NDK or JNI integration and a vehicle HAL are future work."),
        detail="Build fingerprint: Android/aosp_yukawa_car/vim3:Baklava/BP1A.250505.005.B1:userdebug; "
               "ro.build.version.release 15, codename Baklava, SDK 35, preview SDK 1 (an Android 16 pre-release "
               "build); kernel 7.1.0 mainline, 4 KiB pages. Benchmark: taskset -c 2-5, one thread."),
        "Backup", "Scope of the Android Automotive claims")
    card(s, 0.45, 1.1, 4.45, 3.4, "What was done", [
        "Static AArch64 executable pushed with adb, run from adb shell",
        "One thread, affinity to the four A73 cores (CPUs 2–5)",
        "aosp_yukawa_car, AOSP Baklava (Android 16 pre-release), userdebug",
        "Binary and data hashes checked against the board manifest"], size=13)
    card(s, 5.1, 1.1, 4.45, 3.4, "What is not claimed", [
        "No AAOS service, API, HAL/VHAL or app framework used",
        "No formal verification of AAOS, kernel, runtime or compiler",
        "No comparison with embedded Linux on the same SoC",
        "No vehicle-level safety or deadline claim"], size=13, fill=WHITE, line=LIGHT, head_color=GREY)
    L.text(s, 0.45, 4.65, 9.1, 0.35, [P("Formal results end at the C source; they do not depend on AAOS.")],
           size=13, bold=True, color=INDIGO)


def b_compare(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: how this differs from QNNVerifier, CEG4N and Quadapter.",
        say=("QNNVerifier verifies C implementations of quantized networks with SMT-based model checking. Our "
             "separate baseline ran ESBMC directly on the compact C file in that spirit; we did not run QNNVerifier. "
             "CEG4N uses verification to guide quantization refinement and checks classification equivalence "
             "between networks. Quadapter synthesizes layer-wise formats with backward preimages and MILP "
             "under-approximations. Both solve synthesis problems. We take a fixed format and a given generated "
             "C file and certify local robustness of that program."),
        detail="No quantitative comparison with these tools was run; the paper states this as a threat to validity."),
        "Backup", "Differences from QNNVerifier, CEG4N and Quadapter")
    rows = [["", "Input", "Question answered", "Relation to this study"],
            ["QNNVerifier [11]", "QNN C implementation", "Does the program satisfy the property? (one SMT query)",
             "Related C-level approach; our separate direct-ESBMC baseline (compact C) verified 24 outputs"],
            ["CEG4N [12]", "Network + candidate quantization", "Which quantization keeps classification equivalent?",
             "Synthesis; we fix Q7.8 beforehand"],
            ["Quadapter [13]", "Network + property", "Which layer-wise formats preserve the property?",
             "Synthesis via preimages and MILP"],
            ["This study", "Given generated C file", "Is this C program locally robust at ε = 1 byte?",
             "Composed ESBMC-checked obligations"]]
    L.table(s, 0.45, 1.05, 9.1, rows, [1.7, 2.0, 2.8, 2.6], row_h=0.62, size=11.5, bold_cols=(0,))
    L.text(s, 0.45, 4.85, 9.1, 0.3, [P("Comparison is qualitative: QNNVerifier, CEG4N and Quadapter were not run.")], size=11, color=GREY)


def b_flags(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: ESBMC interval-analysis flags and accumulator overflow.",
        say=("Two items in the trust base deserve a direct answer. First, the pinned profile enables ESBMC's "
             "interval analysis and its simplification, so ESBMC's abstract interpreter is trusted. After the "
             "campaign, on one validation image, 66 sampled obligations were still VERIFIED without those flags; "
             "that is reassurance, not a re-proof of the test certificates. Second, accumulator overflow is excluded "
             "by a static envelope computed in Python: the largest layer envelope is about 3.4 times 10 to the 10, "
             "below 2 to the 35, far inside the 128-bit accumulator."),
        detail="Envelopes per layer (proof_summary.json, accumulator_safety): 892,108,800; 658,243,584; "
               "3,963,617,280; 33,948,696,576; 5,435,817,984 — status PROVED_BY_STATIC_INTEGER_BOUND (Python). "
               "Sampled post-hoc checks with --overflow-check and UBSan on image 3652 were clean."),
        "Backup", "Interval-analysis flags and overflow")
    card(s, 0.45, 1.1, 4.45, 3.6, "ESBMC interval analysis (trusted)", [
        "Pinned before the campaign:", "`--interval-analysis`", "`--interval-analysis-simplify`",
        "The abstract interpreter may add assumptions and simplify assertions",
        "Post-hoc, validation image 3652: 66 sampled obligations still VERIFIED without the flags; test "
        "certificates not re-run"], size=12)
    card(s, 5.1, 1.1, 4.45, 3.6, "Accumulator overflow (trusted)", [
        "Static Python envelope per layer, Σ|w|·|a| bound",
        "Largest: 33,948,696,576 < 2^{35}, far below the signed __int128 limit 2^{127}",
        "`--overflow-check` not in the pinned profile",
        "Post-hoc, sampled: 29 lemmas and 3 ReLU chunks VERIFIED with `--overflow-check`; UBSan clean on 15 affine "
        "chunks"], size=12)
    L.text(s, 0.45, 4.8, 9.1, 0.3, [P("Sampled, post-hoc checks are reassurance, not part of the reported proofs.")],
           size=11, color=GREY)


def references(D: Deck):
    D.section("References")
    s = D.new(dict(time=0, message="References cited on the slides.", say="", title="References"),
              "References", "References")
    refs = [
        "[1] V. K. Kukkala, J. Tunnell, S. Pasricha, T. Bradley. Advanced driver-assistance systems: a path toward autonomous vehicles. IEEE Consumer Electronics Magazine 7(5), 2018.",
        "[2] B. Jacob et al. Quantization and training of neural networks for efficient integer-arithmetic-only inference. CVPR 2018.",
        "[3] L. Lazzaroni, R. Berta, V. Soltanmuradov, D. M. Gómez, F. Bellotti. StabilEdge, formal verification of edge AI applications. IEEE Access, 2026.",
        "[4] L. C. Cordeiro et al. Neural network verification is a programming language challenge. ESOP 2025, LNCS 15694.",
        "[5] G. Katz, C. Barrett, D. L. Dill, K. Julian, M. J. Kochenderfer. Reluplex: an efficient SMT solver for verifying deep neural networks. CAV 2017.",
        "[6] G. Katz et al. The Marabou framework for verification and analysis of deep neural networks. CAV 2019.",
        "[7] G. Singh, T. Gehr, M. Püschel, M. Vechev. An abstract domain for certifying neural networks. Proc. ACM Program. Lang. 3(POPL), 2019.",
        "[8] H. Zhang, T.-W. Weng, P.-Y. Chen, C.-J. Hsieh, L. Daniel. Efficient neural network robustness certification with general activation functions. NeurIPS 2018.",
        "[9] S. Mistry, I. Saha, S. Biswas. An MILP encoding for efficient verification of quantized deep neural networks. IEEE TCAD 41(11), 2022.",
        "[10] Y. Zhang, F. Song, J. Sun. QEBVerif: quantization error bound verification of neural networks. CAV 2023, LNCS 13965.",
        "[11] X. Song et al. QNNVerifier: a tool for verifying neural networks using SMT-based model checking. arXiv:2111.13110, 2021.",
        "[12] J. B. P. Matos Jr., I. V. de Bessa, E. Manino, X. Song, L. C. Cordeiro. CEG4N: counter-example guided neural network quantization refinement. FoMLAS 2022, LNCS 13466.",
        "[13] Y. Zhang, G. Chen, F. Song, J. Sun, J. S. Dong. Certified quantization strategy synthesis for neural networks. FM 2024, LNCS 14933.",
        "[14] M. R. Gadelha, F. R. Monteiro, J. Morse, L. C. Cordeiro, B. Fischer, D. A. Nicole. ESBMC 5.0: an industrial-strength C model checker. ASE 2018.",
        "[15] J. Stallkamp, M. Schlipsing, J. Salmen, C. Igel. The German Traffic Sign Recognition Benchmark: a multi-class classification competition. IJCNN 2011.",
        "[16] H. Zhang. ECE598HZ: Advanced Topics in Machine Learning and Formal Methods, lecture notes (models and satisfiability; bound propagation). Background slides adapt its examples.",
    ]
    L.text(s, 0.45, 1.05, 9.1, 4.1, [P(r, space_before=2.5 if i else 0) for i, r in enumerate(refs)], size=9.5,
           color=TEXT)


SLIDES = [s_title, s_motivation, s_gap, s_bmc_primer, s_bound_primer, s_related, s_contribution, s_workflow, s_semantics, s_finder,
          s_composition, s_trust, s_setup, s_rq1, s_rq2, s_rq34, s_slowdown, s_limitations, s_conclusion,
          s_questions,
          b_arith, b_harness, b_trust, b_inconclusive, b_rerun, b_scal, b_a73, b_aaos, b_compare, b_flags, references]
MAIN = 20


def write_notes_md(D: Deck, path: Path):
    total = sum(n["time"] for n in D.notes[:MAIN])
    out = ["# Speaker notes — SBESC 2026 SSV talk", "",
           f"Main talk: {MAIN} slides, planned {total // 60} min {total % 60:02d} s. "
           "The same text is in each slide's PowerPoint notes (presenter view). Backup slides are not timed.", "",
           "| # | Slide | Time (s) | Cumulative |", "|---|---|---:|---:|"]
    cum = 0
    for n in D.notes[:MAIN]:
        cum += n["time"]
        out.append(f"| {n['number']} | {n['title']} | {n['time']} | {cum // 60}:{cum % 60:02d} |")
    out.append("")
    for i, n in enumerate(D.notes):
        if i == MAIN:
            out += ["---", "", "# Backup slides (answer questions; not timed)", ""]
        if n["number"] == len(D.notes):
            continue
        hdr = f"## {n['number']}. {n['title']}"
        out += [hdr, "", f"**Message.** {n['message']}", ""]
        if n["time"]:
            out += [f"**Time.** about {n['time']} s", ""]
        out += [f"**Say.** {n['say']}", ""]
        if n.get("next"):
            out += [f"**Transition.** {n['next']}", ""]
        if n.get("detail"):
            out += [f"**Background (not on the slide).** {n['detail']}", ""]
    path.write_text("\n".join(out), encoding="utf-8")
    return total


def main():
    D = Deck()
    for f in SLIDES:
        f(D)
    L.add_sections(D.prs, D.sections)
    D.prs.core_properties.title = "Verified Edge AI for Android Automotive"
    D.prs.core_properties.author = "Sidia Institute of Science and Technology"
    D.prs.core_properties.subject = "SBESC 2026 SSV presentation"
    D.prs.save(str(OUT))
    for d in D.diagrams:
        d.save_drawio(ROOT / "diagrams")
    total = write_notes_md(D, ROOT / "notes" / "speaker_notes.md")
    print(f"wrote {OUT.name}: {len(D.notes)} slides ({MAIN} main, {total} s); "
          f"{len(D.diagrams)} diagrams")


if __name__ == "__main__":
    main()

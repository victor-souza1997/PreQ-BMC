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
VERSION = "v2"
OUT = ROOT / f"SBESC2026_SSV_PreQ-BMC_{VERSION}.pptx"

NAVY = "1E2A78"
FLOAT_C, INT64_C, INT16_C = "A9AEC2", NAVY, BLUE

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
        time=45, message="Perception networks are moving into embedded vehicle software, usually quantized.",
        say=("Vehicles are software-intensive cyber-physical systems, and perception tasks such as traffic-sign "
             "recognition are part of driver assistance. On embedded targets, these networks are usually quantized: "
             "integer weights and activations reduce model size and memory traffic and allow integer arithmetic. "
             "At the same time, neural classifiers are known to change their decision under small input changes. "
             "So it is natural to ask for a formal robustness guarantee. The question is: a guarantee for what?"),
        next="The answer is not obvious, because the program that runs is not the model that was verified.",
        detail="References: Kukkala et al. 2018 (ADAS); Jacob et al. 2018 (integer-only inference); "
               "Lazzaroni et al. 2026 (StabilEdge)."),
        "Motivation", "Perception networks move into vehicle software")
    items = [
        ("Perception in ADAS", "Traffic-sign recognition is one of the perception tasks of driver assistance [1]."),
        ("Quantized inference", "Integer weights and activations reduce model size and memory traffic on embedded targets [2]."),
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
        time=65, message="A property proved for the real-valued model can fail for the fixed-point program.",
        say=("Here is a deliberately tiny example, not data from our experiments. Two output neurons, class c and "
             "class k, with real weights 0.3010 and 0.2995 and the same input. In real arithmetic, class c wins by "
             "0.0015. Now quantize to Q7.8: multiply by 256 and round. Both weights become the integer 77. In the "
             "fixed-point program the two logits are equal, and our property requires a strict win, so it fails. "
             "This particular tie already appears in a quantized model, so a model-level quantized verifier would see it too. "
             "But rounding is only one source. The deployed code also rescales after every layer, saturates at the "
             "16-bit range, accumulates in a finite-width register, and fixes an evaluation order. All of these "
             "change the numbers that the classifier actually compares."),
        next="Let us see what existing verification work covers.",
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
    chips = ["layer rescaling", "rounding mode", "saturation at ±128",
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


def s_related(D: Deck):
    D.section("Related work and contribution")
    s = D.new(dict(
        time=65, message="Existing work verifies real-valued models, quantized models, or synthesizes formats; "
                         "few check the generated program.",
        say=("I group related work by the object it reasons about. Exact solvers such as Reluplex and Marabou, "
             "and bound-propagation methods such as DeepPoly and CROWN, reason about real-valued networks. "
             "They scale well, but they do not model finite-width arithmetic. Mistry and colleagues encode "
             "fixed-point networks as MILP, and QEBVerif bounds the quantization error; both reason about a "
             "quantized model, not the generated code. QNNVerifier is closest to us: it applies SMT-based model "
             "checking to a C implementation, as one monolithic query. CEG4N and Quadapter solve a different "
             "problem: they synthesize quantization formats with verification in the loop. Our study takes a "
             "given generated C file and asks for local robustness of exactly that arithmetic."),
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
        time=45, message="We reuse known techniques; the contribution is checking them against the deployed C "
                         "and evaluating the result end to end.",
        say=("We do not claim novelty for CROWN, for SMT-based model checking, for fixed-point formats, or for "
             "decomposition as such. What we add is the combination: an untrusted integer CROWN finder proposes "
             "bounds, and every step is re-checked by ESBMC against the explicit fixed-point C arithmetic. Around "
             "that we define a certification criterion, and we evaluate it in a pre-registered campaign plus a "
             "native run on Android Automotive. Note one difference from our earlier PreQ-BMC work on small dense "
             "networks: there, formats were synthesized per layer. Here the Q7.8 format is fixed before "
             "verification, and we verify a given CNN implementation."),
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
        say=("This is the whole workflow. We train a float32 CNN on GTSRB, quantize it to one global Q7.8 format, "
             "and generate a C file identified by its SHA-256 hash. That file feeds two paths. On top, off-line on "
             "an x86 host: untrusted finders propose bounds; they are written as a certificate and split into small "
             "C harnesses; ESBMC checks every harness; and a composition step decides whether the pair is "
             "certified. At the bottom, the same source is cross-compiled and run natively on a Khadas VIM3 under "
             "Android Automotive, where we measure output parity, latency and memory. The formal claim ends at the "
             "C source. The board results are measurements."),
        next="First, what exactly does the C program compute?"),
        "Method", "Workflow: one C source, two evaluation paths")
    d = Diagram("methodology", "PreQ-BMC workflow (SBESC 2026)")
    d.node("laneA", 2.2, 1.0, 7.4, 1.48, [P("Formal verification · off-line, x86-64 host", size=11)], style="lane")
    d.node("laneB", 2.2, 2.68, 7.4, 1.48, [P("On-target execution · Khadas VIM3, Android Automotive OS", size=11)],
           style="lane")
    d.node("cnn", 0.45, 1.05, 1.55, 0.68, [P("Trained CNN"), P("float32, GTSRB", size=11, bold=False)], size=12)
    d.node("quant", 0.45, 1.98, 1.55, 0.68, [P("Quantization"), P("global Q7.8", size=11, bold=False)], size=12)
    d.node("csrc", 0.45, 2.95, 1.55, 0.8, [P("Generated C"), P("one file, SHA-256", size=11, bold=False)],
           style="key", size=12)
    xs = [2.38, 4.21, 6.04, 7.87]
    A = [("finder", [P("Untrusted finders"), P("interval boxes, integer CROWN", size=11, bold=False)], "finder"),
         ("harn", [P("C harnesses"), P("certificate split into ≈49k–51k checks", size=11, bold=False)], "box"),
         ("esbmc", [P("ESBMC + Z3"), P("bit-precise check of each harness", size=11, bold=False)], "key"),
         ("comp", [P("Composition"), P("closure + binding → certified?", size=11, bold=False)], "box")]
    B = [("bin", [P("Same C source"), P("GCC 13.3, static AArch64", size=11, bold=False)], "box"),
         ("board", [P("Cortex-A73"), P("single thread, adb shell", size=11, bold=False)], "box"),
         ("parity", [P("Output parity"), P("43 logits, 7,830 images", size=11, bold=False)], "soft"),
         ("perf", [P("Latency, memory"), P("vs. float32 build", size=11, bold=False)], "soft")]
    for (nid, paras, st), x in zip(A, xs):
        d.node(nid, x, 1.4, 1.55, 0.88, paras, style=st, size=12)
    for (nid, paras, st), x in zip(B, xs):
        d.node(nid, x, 3.08, 1.55, 0.88, paras, style=st, size=12)
    d.edge("cnn", "quant").edge("quant", "csrc")
    d.edge("finder", "harn").edge("harn", "esbmc").edge("esbmc", "comp")
    d.edge("bin", "board").edge("board", "parity").edge("parity", "perf")
    D.diagram(d, s)
    # elbow links from the C source into both lanes (drawn separately: diagonal-free)
    sh = {x.name.split(":")[-1]: x for x in s.shapes if x.name.startswith("methodology:")}
    for tgt in ("finder", "bin"):
        c = s.shapes.add_connector(L.MSO_CONNECTOR.ELBOW, 0, 0, Inches(1), Inches(1))
        c.begin_connect(sh["csrc"], 3)
        c.end_connect(sh[tgt], 1)
        c.line.color.rgb = L.rgb(GREY)
        c.line.width = Pt(1.5)
        ln = c.line._get_or_add_ln()
        te = L.etree.SubElement(ln, L.qn("a:tailEnd"))
        te.set("type", "triangle")
    d.edges.append(L.Edge("csrc", "finder"))
    d.edges.append(L.Edge("csrc", "bin"))
    takeaway(s, 4.4, "The formal claim ends at the C source; everything measured on the board is a measurement.",
             h=0.45)


def s_semantics(D: Deck):
    s = D.new(dict(
        time=65, message="We verify the integer program, including encoding, rounding and saturation, against an "
                         "L∞ ball of one raw byte.",
        say=("Every neuron in the deployed C does the same five things. The input byte is encoded as a Q7.8 "
             "integer. The dot product accumulates in a signed 128-bit register. It is divided by 256 with "
             "round-half-away-from-zero, the bias is added, the value is clamped to the 16-bit range, and hidden "
             "layers apply ReLU. The property is local robustness: for every byte image within one raw byte of "
             "the original, in L-infinity, the deployed program's logit for the true class is strictly larger "
             "than every other logit. One byte per pixel over 3,072 input bytes already allows up to 3 to the "
             "power 3,072 images. It models bounded pixel or sensor variation. It does not cover physical "
             "attacks, blur or occlusion."),
        next="How do we prove this for a network with 14 thousand neurons?",
        detail="Q7.8 = ⟨16,7,8⟩: integer n represents n·2^-8, range [−128, 128 − 2^-8]. The certified C stores "
               "parameters as int64_t; the compact build uses int16_t; the arithmetic is identical. A Python-"
               "computed static bound excludes accumulator overflow (trusted)."),
        "Method", "What is verified: the deployed integer arithmetic")
    d = Diagram("fixed_point_semantics", "Fixed-point neuron semantics in the deployed C")
    steps = [("enc", "Encode input", "byte → Q7.8 integer"),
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
        "**ε = 1 raw byte** of the resized 32×32 crop: up to 3^{3072} images per region",
        "Strict inequality: a tie counts as a failure",
        "Models bounded pixel or sensor variation — not physical attacks, blur or occlusion",
    ]
    L.text(s, 5.75, 2.6, 3.8, 1.95, [P(b, bullet=True, space_before=6 if i else 0) for i, b in enumerate(bullets)],
           size=13)


def s_finder(D: Deck):
    s = D.new(dict(
        time=65, message="Bounds come from untrusted finders; each step is re-checked by ESBMC on small C harnesses.",
        say=("We cannot give ESBMC the whole network; we will see that it stops at the first layer. Instead, "
             "untrusted finders produce candidate facts. Interval propagation proposes per-neuron boxes, which "
             "ESBMC proves directly on the deployed C in blocks of 24 neurons. Where boxes are too loose, an "
             "exact-integer variant of CROWN back-substitution builds chains that bound neurons and output "
             "margins. Every relaxation constant, rounding term and fact reference goes into a certificate, and "
             "the certificate is split into small straight-line harnesses. On the right is a simplified ReLU "
             "lemma: it uses the deployed clamp helper and asserts that a proved upper fact bounds the ReLU "
             "output. A fact is used only after its harnesses return VERIFIED, and the checker re-derives coverage "
             "independently; that coverage check was hardened after submission, see the backup."),
        next="Next: how these local results compose into a network-level claim.",
        detail="Harness kinds: affine chunks, ReLU chunks, the rounding lemma on the deployed kernel, per-instance "
               "breakpoint checks, margin clamp-closure. Profile paper-z3, loops fully unwound, 60 s and 4 GiB "
               "per call. Constants are recomputed in C, not carried as Python literals."),
        "Method", "Untrusted bounds, checked in C by ESBMC")
    d = Diagram("certificate_check", "Candidate generation vs. ESBMC checking")
    d.node("ib", 0.45, 1.1, 4.2, 0.85, [P("Interval propagation (untrusted)"),
                                         P("per-neuron boxes; ESBMC proves them on the verbatim C, 24-neuron blocks",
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
        "int32_t upper = nondet();  // proved upper fact",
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
    takeaway(s, 4.3, "A fact is used only after its harnesses return VERIFIED.", h=0.5)


def s_composition(D: Deck):
    s = D.new(dict(
        time=50, message="Layer contracts compose into the network property; the links between layers are essential.",
        say=("Each layer l has an admissible input region A_l and an output region G_l. The first obligation "
             "says the encoded input ball lies in A_1. Each layer obligation says that the C computation maps "
             "every admissible input into G_l; for large layers this is split into blocks and chains, all "
             "checked by ESBMC. The link condition, G_l inside A_l+1, is what makes independently verified "
             "pieces compose. And the last condition says that every reachable output vector has a strictly "
             "positive margin for the true class. If all of these hold, every input in the ball is covered under "
             "the implemented integer semantics."),
        next="Which of these steps are proved by ESBMC, and which are trusted?",
        detail="Layer sizes: conv 5×5 stride 2 (6,144 outputs), conv (4,096), conv (3,072), 2×2 depthwise "
               "pooling stored dense (768), dense output (43). Interval boxes did not close the 84 output margins "
               "of the reported certified cases; CROWN chains did."),
        "Method", "Composition: verified pieces become a network claim")
    d = Diagram("certificate_composition", "Contract composition across the five layers")
    nodes = [("in", "Input ball", "encoded B_{ε}(x)", "soft"),
             ("l1", "L1 conv", "6,144 outputs", "box"), ("l2", "L2 conv", "4,096", "box"),
             ("l3", "L3 conv", "3,072", "box"), ("l4", "L4 pool", "768", "box"),
             ("l5", "L5 dense", "43 logits", "box"),
             ("out", "Margins", "z_{c} > z_{k}  ∀k ≠ c", "key")]
    w, gap = 1.12, 0.211
    for i, (nid, h, t, st) in enumerate(nodes):
        d.node(nid, 0.45 + i * (w + gap), 1.2, w, 0.82, [P(h), P(t, size=10.5, bold=False)], style=st, size=12)
    for a, b in zip(nodes, nodes[1:]):
        d.edge(a[0], b[0])
    d.label(1.3, 2.1, 7.4, 0.3, [P("each arrow:  G_{l} ⊆ A_{l+1}   (output contract implies next layer's assumption)")],
            size=11)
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
        time=50, message="ESBMC proves the obligations; composition and binding are trusted; the platform is outside.",
        say=("It is important to be precise about what is proved. ESBMC proves each obligation: the endpoint "
             "arithmetic and monotonicity lemmas behind the box facts, every chain step, the rounding and clamp lemmas, and the margin closure. ESBMC does "
             "not verify the whole network as one program. The composition itself is a Python procedure that we "
             "trust: it checks that every fact has exactly one verified source, links the chain steps, binds certificate layers to the "
             "C arrays — ESBMC corroborates that binding only on sampled rows — and uses a static bound to exclude "
             "accumulator overflow. ESBMC and Z3 are also trusted. Outside the guarantee are the compiler, the "
             "binary, Android Automotive, the kernel and the hardware, inputs outside the ball, and the compact "
             "int16 build, which is linked to the certified file only by measured output equality."),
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
    takeaway(s, 4.35, "ESBMC never checks the whole network as one program: the network claim is conditional "
                     "on the trusted composition (checker hardened and re-audited after submission — backup).", h=0.62)


def s_setup(D: Deck):
    D.section("Evaluation")
    s = D.new(dict(
        time=45, message="One deployed CNN, an 80-pair pre-registered test sample, and two platforms.",
        say=("The model is a five-layer CNN for the 43 GTSRB classes, with 14,123 neurons. The training images are "
             "split by physical sign track, so no track appears in two partitions. The deployed C reaches 91.35 "
             "percent test accuracy, and its logits match the Python integer reference bit for bit on all 12,630 "
             "test images. For verification, we drew 80 test images with a fixed seed, at a radius of one byte, "
             "and fixed the sample, the source hashes, the resource limits and the outcome rules in a protocol "
             "file before any verification run. Model selection and finder development used only validation "
             "data. Verification ran on an x86 host; execution on a Khadas VIM3 under Android Automotive."),
        next="RQ1: how many of the 80 pairs were certified?",
        detail="Research questions: RQ1 certification outcomes; RQ2 finder and ESBMC cost vs monolithic BMC; "
               "RQ3 latency, variability and memory on the Cortex-A73; RQ4 host-to-board integer parity. "
               "Box stage: 120 s, 6 GiB, 4 jobs; chain harnesses: 60 s, 4 GiB per call; jobs adjusted 4→12→6→4."),
        "Evaluation", "Experimental setup")
    cards = [
        ("Model and data", [
            "GTSRB, 43 classes; track-disjoint split 31,379 / 7,830 / 12,630",
            "5-layer CNN: 14,123 neurons, 307,211 parameters",
            "Test accuracy: float32 91.32%, deployed C 91.35%",
            "C logits bit-exact with the Python integer reference"]),
        ("Pre-registered protocol", [
            "80 test images, seed 20260925",
            "ε = 1 raw byte, L∞",
            "Sample, hashes, limits and outcome rules fixed in a versioned protocol before any test run",
            "Development on validation data only"]),
        ("Tools and platforms", [
            "ESBMC 7.11.0 + Z3; 60 s, 4 GiB per chain harness",
            "Host: x86-64, 20 GB RAM (WSL2)",
            "Khadas VIM3: Cortex-A73 at 2.2 GHz, AAOS (Android 16)",
            "GCC 13.3, -O2, static AArch64"]),
    ]
    for i, (h, items) in enumerate(cards):
        card(s, 0.45 + i * 3.08, 1.15, 2.92, 2.95, h, items, size=13)
    L.text(s, 0.45, 4.35, 9.1, 0.5, [P("RQ1 certification · RQ2 cost · RQ3 latency and memory on the "
                                       "Cortex-A73 · RQ4 host-to-board parity")],
           size=13, color=INDIGO, bold=True)


def s_rq1(D: Deck):
    rows = read_csv("rq1_outcomes.csv")
    s = D.new(dict(
        time=65, message="2 of 80 pairs certified; no obligation failed; the rest is finder gap or resource aborts.",
        say=("Here are all 80 pairs; the denominator never shrinks. In the pre-registered primary run, one pair "
             "was certified. We disclosed a rerun of resource-aborted pairs: it used the same certificates, "
             "harnesses, per-call limits and outcome rules, and changed only the number of parallel jobs. One more "
             "pair completed, giving 2 of 80, 2.5 percent, with a Wilson interval of 0.7 to 8.7 percent. Eight "
             "images are misclassified at the centre, so property (2) is already false there; they are counted "
             "separately, not as counterexamples. 54 pairs failed at the relaxation: CROWN could not prove a "
             "positive margin. 16 were stopped by the host memory guard. None of these inconclusive outcomes is "
             "evidence of non-robustness, and no ESBMC obligation returned FAILED. Note what that zero means: the "
             "pipeline certifies, it does not search for counterexamples, so the inconclusive pairs carry no "
             "information either way."),
        next="What did these certificates cost, and why not just run ESBMC on the whole network?",
        detail="If every finder-positive pair had verified, the rate would be 18/80 = 22.5% [14.7, 32.8]: the "
               "ceiling of this finder. Among the 72 correctly classified pairs: 2/72 with the rerun. The rerun "
               "resumed each aborted image at the aborted layer; 04083 finished layer 4 with four jobs, and "
               "aggregation re-checked the hashes of all 50,851 harnesses. Primary median screen margin of the "
               "54 finder-inconclusive pairs: −6,038.5."),
        "RQ1 · Certification", "Two of 80 test pairs certified, no obligation failed")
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
    L.text(s, 0.45, 4.1, 5.8, 0.3, [P("n = 80 pairs, ε = 1 byte; 95% Wilson CIs. No falsification search was run.")],
           size=11, color=GREY)
    L.text(s, 6.55, 1.05, 3.0, 0.75, [P("2 / 80", size=40, bold=True, color=BLUE)], anchor="m")
    L.text(s, 6.55, 1.8, 3.0, 0.6, [P("certified with the disclosed rerun"),
                                    P("2.5%, 95% CI [0.7, 8.7]", bold=True)], size=13)
    L.text(s, 6.55, 2.55, 3.0, 0.6, [P("Pre-registered primary: 1 / 80"), P("1.25%, 95% CI [0.2, 6.7]")],
           size=13, color=GREY)
    L.shape(s, 6.55, 3.3, 3.0, 0.75, fill=CARD, line=CARD_LINE, paras=[
        P("**0** FAILED obligations"), P("Rerun changed only the number of parallel jobs", size=11, color=GREY)],
        size=14, align="l", margin=0.12)
    takeaway(s, 4.45, "Inconclusive = unknown, in either direction: 54 relaxation gaps, 16 memory aborts.", h=0.45)


def s_rq2(D: Deck):
    s = D.new(dict(
        time=65, message="Monolithic BMC stops at 24–48 layer-0 neurons; decomposition covers all 14,123 at high cost.",
        say=("First, the baseline: ESBMC directly on the deployed C, the style of QNNVerifier. On the whole network "
             "it times out at 600 seconds. Restricted to 24 first-layer neurons it verifies with 12 free input "
             "bytes, but runs out of memory at 18 free bytes, or with 48 neurons even on a concrete input. That is "
             "0.2 to 0.3 percent of the network. The decomposed pipeline covers all 14,123 neurons over the full "
             "ball, but it needs about 49,000 to 51,000 ESBMC calls and 12 to 20 hours of ESBMC time summed over "
             "calls per image. This is summed elapsed time per call, not wall-clock and not CPU-hours; each call "
             "stays within the 4 GiB limit, and the larger peak is an aggregate across parallel jobs. Above about "
             "4,000 multiply terms the cost is flat at 177 to 188 microseconds per term, so cost grows linearly "
             "with the size of the certificate. Layer 2 carries most of it."),
        next="Now the board: what does the certified program cost at run time?",
        detail="Box stage for 06267: 589/589 blocks verified, 689 calls, 2,002 s. Finder time 109–110 s. 04083 is "
               "the most expensive partly because it ran at 12 concurrent jobs under memory contention."),
        "RQ2 · Cost and scalability", "Monolithic BMC stalls; decomposition covers the network")
    rows = [["Configuration", "Neurons", "ESBMC time", "Calls", "Peak RSS", "Outcome"]]
    groups = []
    last = None
    for r in read_csv("rq2_cost.csv"):
        if r["group"] != last:
            groups.append(len(rows))
            rows.append([r["group"], "", "", "", "", ""])
            last = r["group"]
        rows.append([r["configuration"], r["neurons"], r["esbmc_time"], r["calls"], r["peak_rss"], r["outcome"]])
    L.table(s, 0.45, 1.08, 9.1, rows, [2.6, 1.0, 1.75, 1.0, 1.15, 1.6], row_h=0.28, size=11.5, group_rows=groups,
            align=["l", "r", "r", "r", "r", "l"])
    t = s.shapes[-1].table
    for i, r in enumerate(rows):
        if r[5] == "VERIFIED":
            for run in t.cell(i, 5).text_frame.paragraphs[0].runs:
                run.font.color.rgb = L.rgb(BLUE)
                run.font.bold = True
    L.text(s, 0.45, 3.68, 9.1, 0.25, [
        P("ESBMC time: summed over calls, not wall-clock or CPU time. Decomposed RSS: aggregate over parallel jobs; "
          "each call ≤ 4 GiB.")], size=10, color=GREY)
    stats = [("24–48 of 14,123", "neurons reached by monolithic BMC (0.2–0.3%)"),
             ("≈ 49k–51k calls", "and 12–20 h summed ESBMC time per image"),
             ("177–188 µs", "per exported multiply term: cost is linear")]
    for i, (big, small) in enumerate(stats):
        x = 0.45 + i * 3.08
        L.shape(s, x, 4.05, 2.92, 0.95, fill=CARD, line=CARD_LINE, radius=0.08)
        L.text(s, x + 0.12, 4.1, 2.7, 0.35, [P(big)], size=16, bold=True, color=BLUE)
        L.text(s, x + 0.12, 4.47, 2.7, 0.5, [P(small)], size=11, color=GREY)


def s_rq34(D: Deck):
    rows = read_csv("rq3_board.csv")
    s = D.new(dict(
        time=60, message="On the Cortex-A73 the QNN builds are bit-exact but 1.27–1.44× slower than float32; only "
                         "int16 saves memory.",
        say=("On the board we compare three builds of the same network: the float32 reference, the certified "
             "QNN file with int64 storage, and a compact QNN with int16 storage and identical arithmetic. Both QNN "
             "builds reproduce all 43 host logits on all 7,830 validation images, with maximum error zero. But "
             "they are slower: in single-pass medians, 31.7 and 27.9 milliseconds against 22.0 for float32, so "
             "1.44 and 1.27 times slower. p95 stays within 0.2 milliseconds of the median. On memory, only the "
             "compact build is smaller than float32: 1,260 KiB resident against 1,856; the certified file uses "
             "3,132. And the compact build is tied to the certified one only by identical outputs, not by a proof."),
        next="Why is the fixed-point code slower here? We looked at the machine code.",
        detail="Three-pass medians: 21.99, 31.67, 27.75 ms (23,490 inferences per build). Memory from a separate "
               "1,000-pass run. Isolated maxima of 63–70 ms; cause unknown (no frequency/throttling data). "
               "Validation accuracy: float32 90.36%, both QNN builds 90.24%."),
        "RQ3–RQ4 · On-target execution", "Bit-exact on the board, but slower than float32")
    cats = [r["build"] for r in rows]
    colors = [FLOAT_C, INT64_C, INT16_C]
    L.bar_chart(s, 0.3, 1.05, 3.55, 3.15, cats, [("Median latency (ms)", [float(r["latency_median_ms"]) for r in rows])],
                [GREY], number_format="0.0", point_colors=colors, axis_max=40, gap=55,
                title="Single-pass latency, median (ms)", size=11)
    L.bar_chart(s, 3.85, 1.05, 3.55, 3.15, cats, [("Peak RSS (KiB)", [int(r["rss_kib"]) for r in rows])],
                [GREY], number_format="#,##0", point_colors=colors, axis_max=3600, gap=55,
                title="Peak resident memory (KiB)", size=11)
    L.text(s, 7.6, 1.1, 2.0, 0.7, [P("100%", size=36, bold=True, color=BLUE)], anchor="m")
    L.text(s, 7.6, 1.82, 2.0, 1.4, [P("integer parity, host vs. board, both QNN builds"),
                                    P("7,830 images × 43 logits, max error 0", color=GREY, space_before=4)], size=12)
    L.text(s, 7.6, 3.05, 2.0, 1.2, [P("Validation accuracy", bold=True),
                                    P("float32 90.36%"), P("int64 90.24%"), P("int16 90.24%")], size=12)
    takeaway(s, 4.4, "23,490 inferences per build on one pinned A73 core: QNN 1.44× (int64) and 1.27× (int16) "
                     "slower; p95 within 0.2 ms. Parity is measured, not a proof of binary equivalence.", h=0.62)


def s_slowdown(D: Deck):
    s = D.new(dict(
        time=40, message="No build uses NEON; the gap is the 128-bit scalar accumulation on AArch64.",
        say=("We disassembled the exact binaries that ran on the board. None of the three uses NEON in its "
             "multiply-accumulate loops — not even float32, since GCC does not vectorize a float reduction without "
             "fast-math. The float loop needs six scalar instructions per weight. The QNN loop needs ten: the "
             "64-by-64-bit product into 128 bits takes two multiplies, mul and smulh, plus a 128-bit add with "
             "carry. On the x86 host, one imul instruction does that product, and there the compact QNN is faster "
             "than float32. So the slowdown is specific to this generated implementation and platform; it is not "
             "intrinsic to Q7.8 quantization."),
        next="Let me summarize what these results do not show.",
        detail="Measured accumulators stay below 2^35, so a 64-bit accumulator with 32-bit operands (one smaddl "
               "per term) would fit — not 32 bits. That would be a new artifact needing its own certificate; not measured. -ffp-contract=off also prevents fused fmadd in "
               "the float build."),
        "RQ3 · Why slower", "Why the QNN builds are slower on this board")
    loops = [("float32 loop: 6 scalar instructions per weight",
              ["ldr", "ldr", "fmul", "fadd", "cmp", "b.ne"], set()),
             ("QNN loop (int16, int64): 10 scalar instructions per weight",
              ["ldrsh", "ldrsh", "mul", "smulh", "adds", "adc", "mov", "add", "cmp", "b.ne"], {2, 3, 4, 5})]
    y = 1.12
    for h, ins, hi in loops:
        L.text(s, 0.45, y, 9.1, 0.3, [P(h)], size=14, bold=True)
        for k, op in enumerate(ins):
            L.shape(s, 0.45 + k * 0.9, y + 0.38, 0.8, 0.46, fill=BLUE if k in hi else WHITE,
                    line=BLUE if k in hi else LIGHT, paras=[P(op)], size=13, color=WHITE if k in hi else TEXT,
                    radius=0.08)
            s.shapes[-1].text_frame.paragraphs[0].runs[0].font.name = L.MONO
        y += 1.08
    L.text(s, 2.25, y - 0.15, 4.0, 0.28, [P("64×64→128-bit product and 128-bit carry chain")], size=11, color=BLUE)
    facts = [("No NEON", "in any build's multiply-accumulate loop (GCC 13.3, -O2)"),
             ("x86-64 host", "one imul per product; int16 build faster than float32 (1.99 vs. 2.38 ms)"),
             ("Conclusion", "implementation- and platform-specific, not intrinsic to Q7.8")]
    for i, (h, t) in enumerate(facts):
        x = 0.45 + i * 3.08
        L.shape(s, x, 3.55, 2.92, 1.25, fill=CARD, line=CARD_LINE, radius=0.08)
        L.text(s, x + 0.15, 3.63, 2.62, 0.3, [P(h)], size=14, bold=True, color=INDIGO)
        L.text(s, x + 0.15, 3.97, 2.62, 0.8, [P(t)], size=12)


def s_limitations(D: Deck):
    D.section("Conclusions")
    s = D.new(dict(
        time=45, message="The guarantees are local, conditional and costly; the scope is one network, one radius, one board.",
        say=("Let me be explicit about the limits. The finder is the binding stage: 54 pairs failed at the "
             "relaxation, and our validation diagnostics trace most of the loss to loose intermediate bounds at "
             "radius one. Each certificate costs about 50,000 calls and 12 to 20 hours of summed ESBMC time, and "
             "16 pairs were aborted by memory. We studied one CNN, one radius and image crops. The network claim "
             "depends on trusted composition and binding, and we do not verify the compiler or the binary. On "
             "Android Automotive, we ran a native executable through adb shell; no AAOS service, API or HAL is "
             "used or verified. And we did not benchmark optimized integer runtimes, so the slowdown does not "
             "characterize integer inference in general."),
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
        time=40, message="Three findings: composition makes bit-precise network certification feasible; bound "
                         "precision and resources limit it; the certified code runs bit-exactly but slower.",
        say=("Three findings. First, bit-precise certification of a complete deployed fixed-point CNN is feasible "
             "by composition: two of 80 test pairs, where monolithic model checking stops at 24 to 48 neurons. "
             "Second, what limits it is bound precision and resources: no obligation failed, and the inconclusive "
             "pairs tell us nothing about robustness either way. Third, the certified C runs bit-exactly on the Android Automotive board, but its 128-bit "
             "scalar accumulation makes it slower than float32 on the Cortex-A73. Next steps are tighter "
             "intermediate bounds, input splitting with a proved composition rule, and cheaper encodings."),
        next="Thank you; I am happy to take questions."),
        "Conclusions", "Three findings")
    items = [
        ("Feasible by composition", "Bit-precise, complete-network certification of the deployed C: 2 / 80 test pairs, "
                                    "where monolithic BMC stops at 24–48 neurons."),
        ("Limited by bound precision and resources", "54 relaxation gaps and 16 memory aborts; no obligation FAILED. "
                                                    "The pipeline certifies; it does not search for counterexamples."),
        ("Bit-exact on the board, but slower", "Certified C reproduces all host logits on the A73; 128-bit scalar "
                                               "accumulation makes it 1.27–1.44× slower than float32."),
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
        "Backup", "Bit-precise semantics of one neuron")
    code = [
        "for (int o = 0; o < OUT; ++o) {",
        "    __int128 acc = 0;",
        "    for (int i = 0; i < IN; ++i)",
        "        acc = mac_i128(acc, W[o][i], in[i]);   // acc + (__int128)w * a",
        "    __int128 v = div_round_half_away_from_zero_i128(acc, 1 << 8)",
        "                 + (__int128)B[o];",
        "    v = clamp_to_signed_range_i128(v, 16);      // [-32768, 32767]",
        "    if (v < 0) v = 0;                           // hidden layers only",
        "    v = clamp_to_signed_range_i128(v, 16);",
        "    out[o] = (int64_t)v;                        // int16_t in the compact build",
        "}",
    ]
    L.shape(s, 0.45, 1.1, 9.1, 2.85, fill="F4F5FB", line=CARD_LINE, radius=0.06)
    L.text(s, 0.65, 1.2, 8.8, 2.85, [P(c) for c in code], size=12, font=L.MONO, line_spacing=1.05)
    facts = ["Rounding: (n + 128) / 256 for n ≥ 0, mirrored for n < 0 (C truncating division)",
             "Input encoder: nearest-neighbour resize to 32×32, byte → Q7.8 integer, same map as the C encoder",
             "Arg-max: lowest index wins ties; the property's strict inequality excludes ties"]
    L.text(s, 0.45, 4.1, 9.1, 0.95, [P(f, bullet=True, space_before=3) for f in facts], size=12)


def b_harness(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: how a certificate becomes C harnesses.",
        say=("A certificate contains box facts and CROWN chains. The checker renders them into straight-line "
             "harnesses, with constants recomputed in C. Affine chunks assert the exact integer coefficients of a "
             "back-substitution step; ReLU chunks use five shared lemma classes; a rounding lemma is proved on the "
             "deployed kernel; breakpoint checks and a margin clamp-closure finish the chain. All loops are fully "
             "unwound. The per-layer counts on the right are from the validation pilot image, where all 58,690 "
             "harnesses were verified."),
        detail="Validation pilot 3652 is development data, not a test result."),
        "Backup", "From certificate to ESBMC harnesses")
    kinds = [("Box blocks", "interval facts proved on the verbatim deployed C, 24 neurons per block, 120 s"),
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
    L.text(s, 6.0, 4.0, 3.55, 0.7, [P("Validation pilot (image 3652, ε = 1): all harnesses VERIFIED. Development "
                                       "data, not a test result.")], size=11, color=GREY)
    L.text(s, 0.45, 4.75, 9.1, 0.3, [P("Profile paper-z3; loops fully unwound; 60 s and 4 GiB per chain harness; "
                                       "constants recomputed in C.")], size=11, color=GREY)


def b_trust(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: the trust base, and the post-submission coverage re-audit.",
        say=("These are the components the network-level claim relies on but ESBMC does not prove. After "
             "submission we closed the checker's coverage: an independent module compares the assertions each "
             "obligation requires with the labels in the verified harnesses. The only gap in the saved exports "
             "was the zero-product affine columns, which the old renderer skipped. The hardening also closed two "
             "structural gaps — a chain could skip a layer, and a fact could cite another neuron's chain — and both "
             "test exports pass those checks. We checked them in 1,510 "
             "supplementary harnesses with the original settings, and all were verified. This does not change any "
             "reported result; it is supplementary evidence."),
        detail="Seven exports re-audited (2 test, 5 validation); coverage complete in all 35 shards; 241 s summed "
               "ESBMC time for the supplement."),
        "Backup", "Trust base and post-submission re-audit")
    trusted = ["Harness translation: each C expression encodes its obligation",
               "Step linkage and closure arithmetic in the Python checker",
               "Layer-to-C array binding (ESBMC corroborates sampled rows)",
               "Encoder correspondence for the input box",
               "Accumulator overflow: static Python envelope, not an ESBMC proof",
               "ESBMC 7.11 and Z3 under the pinned paper-z3 flags",
               "Compiler, libc and hardware"]
    card(s, 0.45, 1.1, 5.0, 3.85, "Trusted, not proved by ESBMC", trusted, size=12)
    L.shape(s, 5.7, 1.1, 3.85, 3.85, fill=WHITE, line=BLUE, radius=0.08)
    L.text(s, 5.88, 1.2, 3.5, 0.3, [P("Post-submission re-audit")], size=14, bold=True, color=BLUE)
    L.text(s, 5.88, 1.5, 3.5, 0.3, [P("supplementary, not in the paper")], size=11, color=GREY)
    L.text(s, 5.88, 1.95, 3.5, 0.6, [P("1,510", size=30, bold=True, color=BLUE)], anchor="m")
    L.text(s, 5.88, 2.55, 3.5, 2.35, [
        P("supplementary harnesses for zero-product affine columns, **all VERIFIED** (06267: 241; 04083: 264)"),
        P("Closed two structural gaps: a chain skipping a layer; a fact citing another neuron's chain. "
          "Both test exports pass", space_before=5),
        P("Coverage complete in all 35 shards of 7 exports", space_before=5),
        P("No reported outcome changes", space_before=5, bold=True)], size=11)


def b_inconclusive(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: why inconclusive is not non-robust, and what limits the finder.",
        say=("Each outcome class has a precise meaning. Finder-inconclusive means the untrusted CROWN bound stayed "
             "below one for at least one competitor; that is a property of the relaxation, not a reachable "
             "counterexample. Checker-inconclusive means the finder was positive but host free memory fell below "
             "the 6 GiB guard; in-flight obligations were UNKNOWN or MEMOUT, never FAILED. After submission, on "
             "validation data only, we diagnosed two near misses: with exact intermediate bounds the margin loses "
             "a few hundred units, but with the inherited ε = 1 bounds it loses thousands. Several refinements "
             "improved bounds but did not certify any additional image."),
        detail="Validation campaign of 2026-10-14 (n = 20, seed 20261014): 5/20 VERIFIED; it is a separate sample "
               "and is never pooled with the test cohort."),
        "Backup", "Inconclusive outcomes: meaning and causes")
    rows = [["Outcome", "Count", "Meaning"],
            ["Misclassified", "8", "Deployed C wrong at the centre image: nothing to certify"],
            ["Finder inconclusive", "54", "CROWN margin bound < 1 for ≥ 1 competitor (median −6,038.5)"],
            ["Checker inconclusive", "16", "Finder positive; host memory guard stopped the checker"],
            ["Solver counterexample", "0", "No obligation FAILED; the pipeline certifies, it does not refute"],
            ["Certified", "2", "Every obligation VERIFIED and closure complete"]]
    L.table(s, 0.45, 1.1, 9.1, rows, [2.3, 0.8, 6.0], row_h=0.36, size=12, align=["l", "r", "l"], bold_cols=(0,))
    L.text(s, 0.45, 3.4, 9.1, 0.3, [P("Post-submission diagnostics (validation only, supplementary)")], size=13,
           bold=True, color=INDIGO)
    L.text(s, 0.45, 3.75, 9.1, 1.3, [
        P("Finder ceiling: 18 / 80 = 22.5% [14.7, 32.8] if every finder-positive pair verified", bullet=True),
        P("Two near misses: ε = 0 control loses 184–333 units; inherited ε = 1 bounds lose 2,600–4,500", bullet=True),
        P("Slope search, input split and relational facts improved bounds (−876 → −647) but certified no extra image",
          bullet=True)], size=12)


def b_rerun(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: what the disclosed rerun changed, and what it did not.",
        say=("The workstation froze and rebooted three times during the campaign because the Linux page cache "
             "starved host memory. The protocol was amended three times, changing only the number of parallel "
             "ESBMC jobs. Obligations, per-call limits, solver profile, pinned sources, certificates, sample and "
             "outcome rules were unchanged, and a verdict per obligation does not depend on the number of jobs. "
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
                                       "Both reported; 95% Wilson CIs."),
                                     P("Protocol drafted with n = 100, cut to the first 80 of the same seeded draw before "
                                       "any test run (budget).")], size=12, color=GREY)


def b_scal(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: where the verification cost goes, and how it would scale.",
        say=("Checking cost is linear in exported multiply terms: above about 4,000 terms per harness, 177 to 188 "
             "microseconds per term. Layer 2 carries 57 to 69 percent of the cost. Splitting harnesses more finely "
             "adds harnesses and does not lower total time; only fewer exported terms help, which is finder work. "
             "Depth is the harder wall: on a deeper, more accurate model explored during model selection, sound "
             "interval boxes at one byte saturated to the full 16-bit range by block 4. We did not sweep the "
             "radius or the network size, so those dependences are not measured."),
        detail="Wall time per image: screening ≈ 35–45 s; box stage ≈ 650–800 s; checking 3–5 h at 4 jobs. "
               "Deeper model: conv24_48_96_128_dense384, 91.54% test; block 5 gave no verdict after ≈ 22 min at 20.3 GB."),
        "Backup", "Verification scalability")
    stats = [("Linear", "177–188 µs per exported multiply term above ≈ 4k terms per harness"),
             ("Layer 2", "carries 57–69% of the checking cost"),
             ("Caps do not help", "finer harness splits add calls; only fewer exported terms reduce cost"),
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
        P("Monolithic wall: 24 outputs with ≤ 12 free bytes; 18–24 free bytes or 48 outputs exceed ≈ 5 GB.", bullet=True)],
        size=12)


def b_a73(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: complete performance table, A73 and host.",
        say=("This table puts the board and host numbers side by side. The ordering of int16 and float32 flips "
             "between platforms, which is why we do not call the slowdown intrinsic. The certified int64 file has "
             "the largest static size and resident set; only the compact int16 build is smaller than float32."),
        detail="Three-pass medians, 23,490 inferences per build on the A73; memory in a separate 1,000-pass run. "
               "The depthwise 2×2 layer is stored dense in all three builds (767 of 147,456 entries non-zero)."),
        "Backup", "Cortex-A73 and host performance")
    rows = [["Build", "A73 median (ms)", "Host median (ms)", "Peak RSS (KiB)", "Static text+data"]] + \
        [[r["build"], r["a73_3pass_ms"], r["host_ms"], f'{int(r["rss_kib"]):,}', r["static_size"]]
         for r in read_csv("rq3_board.csv")]
    L.table(s, 0.45, 1.1, 9.1, rows, [2.6, 1.6, 1.6, 1.6, 1.7], row_h=0.42, size=13,
            align=["l", "r", "r", "r", "r"], bold_cols=(0,))
    L.text(s, 0.45, 2.95, 9.1, 1.9, [
        P("Host x86-64: int16 is faster than float32 (1.99 vs. 2.38 ms); on the A73 it is slower.", bullet=True),
        P("A73 loops: no NEON in any build; float32 6 scalar instructions per weight, QNN 10.", bullet=True),
        P("A 64-bit accumulator (smaddl) or an optimized runtime (e.g. TFLite int8) would be a different artifact, "
          "not covered by the certificate, and was not benchmarked.", bullet=True),
        P("No warm-up discarded; frequency and throttling not observable; isolated maxima of 63–70 ms unexplained.",
          bullet=True)], size=13)


def b_aaos(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: what the Android Automotive part does and does not claim.",
        say=("Android Automotive is the target deployment environment. We showed that the certified C runs "
             "unmodified, with bit-exact outputs, in the native layer of an AAOS build on real automotive-class "
             "hardware. We did not integrate it into an AAOS service, a vehicle HAL or an app, and we verify none "
             "of the operating system. On the same SoC, embedded Linux would likely give similar latency, but we "
             "did not measure that. NDK or JNI integration and a vehicle HAL are future work."),
        detail="Board image: aosp_yukawa_car, Android 16 (Baklava), BP1A.250505.005.B1, userdebug; kernel 7.1.0 "
               "mainline, 4 KiB pages. Benchmark pinned with taskset to the A73 cluster."),
        "Backup", "Scope of the Android Automotive claims")
    card(s, 0.45, 1.1, 4.45, 3.4, "What was done", [
        "Static AArch64 executable pushed with adb, run from adb shell",
        "Single thread pinned to the Cortex-A73 cluster (taskset)",
        "aosp_yukawa_car, Android 16, userdebug",
        "Binary and data hashes checked against the board manifest"], size=13)
    card(s, 5.1, 1.1, 4.45, 3.4, "What is not claimed", [
        "No AAOS service, API, HAL/VHAL or app framework used",
        "No formal verification of AAOS, kernel, runtime or compiler",
        "No comparison with embedded Linux on the same SoC",
        "No vehicle-level safety claim"], size=13, fill=WHITE, line=LIGHT, head_color=GREY)
    L.text(s, 0.45, 4.65, 9.1, 0.35, [P("Formal results end at the C source; they do not depend on AAOS.")],
           size=13, bold=True, color=INDIGO)


def b_compare(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: how this differs from QNNVerifier, CEG4N and Quadapter.",
        say=("QNNVerifier verifies C implementations of quantized networks with SMT-based model checking; our "
             "monolithic baseline follows that style on our artifact, but we did not run QNNVerifier itself. "
             "CEG4N uses verification to guide quantization refinement and checks classification equivalence "
             "between networks. Quadapter synthesizes layer-wise formats with backward preimages and MILP "
             "under-approximations. Both solve synthesis problems. We take a fixed format and a given generated "
             "C file and certify local robustness of that program."),
        detail="No quantitative comparison with these tools was run; the paper states this as a threat to validity."),
        "Backup", "Differences from QNNVerifier, CEG4N and Quadapter")
    rows = [["", "Input", "Question answered", "Relation to this study"],
            ["QNNVerifier [11]", "QNN C implementation", "Does the program satisfy the property? (one SMT query)",
             "Our monolithic baseline: 24–48 layer-0 neurons"],
            ["CEG4N [12]", "Network + candidate quantization", "Which quantization keeps classification equivalent?",
             "Synthesis; we fix Q7.8 beforehand"],
            ["Quadapter [13]", "Network + property", "Which layer-wise formats preserve the property?",
             "Synthesis via preimages and MILP"],
            ["This study", "Given generated C file", "Is this C program locally robust at ε = 1 byte?",
             "Composed ESBMC-checked obligations"]]
    L.table(s, 0.45, 1.1, 9.1, rows, [1.7, 2.1, 2.9, 2.4], row_h=0.7, size=12, bold_cols=(0,))
    L.text(s, 0.45, 4.7, 9.1, 0.3, [P("None of these tools was run in this study.")], size=11, color=GREY)


def b_flags(D: Deck):
    s = D.new(dict(
        time=0, message="Backup: ESBMC interval-analysis flags and accumulator overflow.",
        say=("Two items in the trust base deserve a direct answer. First, the pinned profile enables ESBMC's "
             "interval analysis and its simplification; ESBMC's abstract interpreter may then add assumptions, so "
             "it is trusted. After the campaign, on one validation image, 66 sampled obligations were still "
             "VERIFIED without those flags; that is reassurance, not a re-proof of the test certificates. Second, "
             "accumulator overflow is excluded by a static envelope computed in Python, not by --overflow-check; "
             "sampled post-hoc checks with --overflow-check and UBSan were clean."),
        detail="Envelope per layer: fan-in × max|input| × max|weight| must stay below 2^127. With fan-in ≤ 6,144, "
               "|input| ≤ 2^15 and |w| ≤ 1,349 it is below 2^39; measured accumulators stay below 2^35. Sources: "
               "src/backends/conv_fixed_point.py (accumulator_envelopes); interval-analysis ablation on image 3652."),
        "Backup", "Interval-analysis flags and overflow")
    card(s, 0.45, 1.1, 4.45, 3.6, "ESBMC interval analysis (trusted)", [
        "Pinned before the campaign: --interval-analysis, --interval-analysis-simplify",
        "The abstract interpreter may add assumptions and simplify assertions",
        "Post-hoc, validation image 3652: 66 sampled obligations still VERIFIED without the flags",
        "Test certificates not re-run without the flags"], size=12)
    card(s, 5.1, 1.1, 4.45, 3.6, "Accumulator overflow (trusted)", [
        "Static Python envelope per layer: fan-in × max|input| × max|weight| < 2^{127}",
        "Here below 2^{39}; measured accumulators below 2^{35}",
        "--overflow-check not in the pinned profile",
        "Post-hoc, sampled: 29 lemmas and 3 ReLU chunks VERIFIED with --overflow-check; UBSan clean on 15 "
        "affine chunks"], size=12)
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
    ]
    L.text(s, 0.45, 1.05, 9.1, 4.1, [P(r, space_before=2.5 if i else 0) for i, r in enumerate(refs)], size=9.5,
           color=TEXT)


SLIDES = [s_title, s_motivation, s_gap, s_related, s_contribution, s_workflow, s_semantics, s_finder,
          s_composition, s_trust, s_setup, s_rq1, s_rq2, s_rq34, s_slowdown, s_limitations, s_conclusion,
          s_questions,
          b_arith, b_harness, b_trust, b_inconclusive, b_rerun, b_scal, b_a73, b_aaos, b_compare, b_flags, references]
MAIN = 18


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

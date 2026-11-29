"""SBESC 2026 SSV talk, v6: GCCE-style academic redesign.

    python build/build_deck_v6.py        # from presentation_sbesc2026/

Main slides are written here. Backup slides reuse the v5 functions in build_deck.py, restyled through the
helpers patched below, so their verified content is unchanged. The GCCE template is only read.
Outputs: SBESC2026_SSV_PreQ-BMC_v6.pptx, SPEAKER_NOTES_V6.md, diagrams/*.drawio.
"""
from __future__ import annotations

from pathlib import Path

from pptx import Presentation

import deck_lib as L
from deck_lib import BLUE, GREY, INDIGO, LIGHT, TEXT, WHITE, P, Diagram
import build_deck as B

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "SBESC2026_SSV_PreQ-BMC_v6.pptx"
NOTES_MD = ROOT / "SPEAKER_NOTES_V6.md"
ASSETS = ROOT / "assets"
MUTED = "5C5C5C"

# ---------------------------------------------------------------- restyle shared helpers (affects reused backups)
L.STYLES["key"] = (WHITE, BLUE, False, BLUE, True)          # outlined, not filled
L.STYLES["soft"] = (WHITE, LIGHT, False, TEXT, True)
L.STYLES["trusted"] = ("F1F1F5", "9A9DB0", False, TEXT, True)
B.CARD, B.CARD_LINE = WHITE, "D9DBE8"


def accent_bar(s, x, y, h):
    """GCCE-style two-tone vertical line at the left of a text group."""
    L.shape(s, x, y, 0.06, h * 0.72, fill=INDIGO, kind="rect")
    L.shape(s, x, y + h * 0.72, 0.06, h * 0.28, fill=BLUE, kind="rect")


def group(s, x, y, w, h, heading, bullets, size=13.5, hsize=15, hcolor=INDIGO, gap=3):
    paras = [P(heading, size=hsize, bold=True, color=hcolor)] if heading else []
    for i, b in enumerate(bullets):
        p = b if isinstance(b, P) else P(b, bullet=True, size=size, space_before=gap if (i or heading) else 0)
        paras.append(p)
    return L.text(s, x, y, w, h, paras, size=size)


def note_line(s, y, text, x=0.5, w=9.0, size=11.5, color=MUTED, h=0.5):
    return L.text(s, x, y, w, h, [P(text)], size=size, color=color)


def card_v6(s, x, y, w, h, head, lines, size=13, head_size=14, fill=None, line=None, head_color=INDIGO):
    accent_bar(s, x, y + 0.05, h - 0.1)
    L.text(s, x + 0.2, y, w - 0.25, 0.32, [P(head)], size=head_size, bold=True, color=head_color)
    L.text(s, x + 0.2, y + 0.38, w - 0.25, h - 0.42,
           [P(t, bullet=True, space_before=3 if i else 0) if isinstance(t, str) else t for i, t in enumerate(lines)],
           size=size)


def takeaway_v6(s, y, msg, h=0.5, x=0.45, w=9.1):
    L.text(s, x, y, w, h, [P(msg)], size=12.5, color=TEXT, anchor="m")


B.card = card_v6
B.takeaway = takeaway_v6


# ---------------------------------------------------------------- deck frame
class Deck:
    def __init__(self):
        self.prs = Presentation(str(B.TEMPLATE))
        L.drop_all_slides(self.prs)
        L.set_theme_fonts(self.prs)
        self.blank = next(l for l in self.prs.slide_layouts if l.name == "Blank")
        self.sections: list[tuple[str, list]] = []
        self.notes: list[dict] = []
        self.diagrams: list[Diagram] = []
        self.number = 0
        self.backup = False

    def section(self, name):
        if self.backup and name not in ("Backup", "References"):
            return
        if name == "Backup":
            self.backup = True
        self.sections.append((name, []))

    def new(self, notes: dict, kicker=None, title=None, footer=True):
        s = self.prs.slides.add_slide(self.blank)
        self.sections[-1][1].append(s)
        self.number += 1
        notes = dict(notes)
        if self.backup:
            notes["time"] = 0
            if title and title != "References" and not title.startswith("Backup"):
                title = "Backup: " + title
        if title:
            L.text(s, 0.45, 0.28, 8.1, 0.62, [P(title)], size=22 if len(title) <= 54 else 19, bold=True, anchor="m", name="Title")
            L.picture(s, ASSETS / "watermark_sidia.png", 8.62, 0.33, h=0.28)
        if footer:
            L.picture(s, ASSETS / "logo_samsung.png", 3.95, 5.27, h=0.13)
            L.picture(s, ASSETS / "logo_sidia.png", 5.0, 5.17, h=0.32)
            L.text(s, 8.95, 5.23, 0.6, 0.22, [P(str(self.number))], size=9, color=GREY, align="r", anchor="m")
        objective = notes.get("objective") or notes.get("message", "")
        deeper = notes.get("deeper") or notes.get("detail")
        parts = [f"[{notes['time']} s] Goal: {objective}" if notes["time"] else f"Goal: {objective}", notes["say"]]
        if notes.get("remember"):
            parts.append(f"Remember: {notes['remember']}")
        if deeper:
            parts.append(f"If asked: {deeper}")
        L.set_notes(s, "\n\n".join(p for p in parts if p))
        self.notes.append(dict(notes, objective=objective, deeper=deeper, number=self.number,
                               title=title or notes.get("title", ""), backup=self.backup))
        return s

    def diagram(self, d: Diagram, slide, ox=0.0, oy=0.0):
        self.diagrams.append(d)
        return d.render(slide, ox, oy)


# ==================================================================== main slides
def s_title(D):
    D.section("Title")
    s = D.new(dict(
        time=20, objective="Introduce the work and the team.",
        say=("Good morning. I am presenting work done at the Sidia Institute in Manaus. We took a traffic-sign "
             "classifier, generated fixed-point C code for it, and asked a simple question: can we prove a "
             "robustness property for that exact C code, and what does it cost?"),
        remember="We verify the C code that runs, not only the trained model.",
        title="Title"), footer=False)
    L.picture(s, ASSETS / "title_photo.jpg", 0, 0, w=10.0)
    veil = L.shape(s, 0, 0, 10.0, 5.625, fill=WHITE, kind="rect")
    clr = veil.fill._xPr.find(L.qn("a:solidFill"))[0]
    L.etree.SubElement(clr, L.qn("a:alpha")).set("val", "55000")
    accent_bar(s, 0.42, 1.15, 2.6)
    L.text(s, 0.65, 0.55, 8.0, 0.35, [P("SBESC 2026 · SSV")], size=13, bold=True, color=INDIGO)
    L.text(s, 0.65, 1.1, 8.8, 1.3, [
        P("Verified Edge AI for Android Automotive:", size=28, bold=True),
        P("Deployment-Aware Verification of Fixed-Point Neural Networks", size=20, bold=True, color=BLUE)])
    L.text(s, 0.65, 2.45, 8.8, 0.75, [
        P("João Victor Lima De Souza, Gustavo Modesto Torres, Wesley Borges Conde,"),
        P("David Alan De Oliveira Ferreira, Janislley Oliveira De Sousa")], size=15)
    L.text(s, 0.65, 3.3, 8.8, 0.35, [P("Sidia Institute of Science and Technology · Manaus, Brazil")],
           size=15, bold=True, color=INDIGO)
    L.picture(s, ASSETS / "logo_samsung.png", 6.55, 4.88, h=0.2)
    L.picture(s, ASSETS / "logo_sidia.png", 8.25, 4.7, h=0.52)


def s_intro(D):
    D.section("Introduction")
    s = D.new(dict(
        time=35, objective="Place the work: quantized perception networks on embedded vehicle hardware.",
        say=("Traffic-sign recognition is one of the perception tasks in driver assistance. On embedded hardware "
             "these networks are often quantized: integer weights can make the model smaller. But a classifier "
             "can change its answer when the input changes a little. On the right is a real test image from our "
             "study, after resizing to 32 by 32 pixels. It is one of the two images we certified."),
        remember="This image, 06267, is one of the two certified regions.",
        deeper="Class 40 is 'roundabout mandatory'. The crop comes from the official GTSRB test set, resized with "
               "the same centre-aligned nearest-neighbour map that the C encoder uses."),
        None, "1. Introduction: neural perception on embedded targets")
    accent_bar(s, 0.5, 1.2, 3.25)
    group(s, 0.75, 1.1, 5.3, 1.05, "Perception in driver assistance",
          ["Traffic-sign recognition runs on embedded automotive hardware [1]."])
    group(s, 0.75, 2.15, 5.3, 1.05, "Quantized inference",
          ["Integer weights and activations can reduce model size and memory traffic [2]."])
    group(s, 0.75, 3.2, 5.3, 1.05, "Small input changes matter",
          ["A classifier's decision can change under small variations of the image [3]."])
    L.picture(s, ASSETS / "gtsrb_06267_32x32.png", 6.55, 1.15, w=2.55)
    note_line(s, 3.8, "Fig. 1. GTSRB test image 06267, resized to 32 × 32 RGB (class 40, roundabout "
                      "mandatory). One of our two certified regions.", x=6.3, w=3.2, size=10.5, h=0.75)


def s_problem(D):
    s = D.new(dict(
        time=55, objective="Show, with a tiny example, why a guarantee for the model does not carry over to the C code.",
        say=("A small example, not experimental data. Two output neurons share the same input. With real weights "
             "0.3010 and 0.2995, class c wins by a small margin. Now quantize to Q7.8: multiply by 256 and round. "
             "Both weights become 77, the two logits are equal, and our property needs a strict win, so it fails. "
             "This tie already happens in a quantized model. The C code adds more: rescaling after each layer, the "
             "rounding mode, a 16-bit clamp, and a finite accumulator. So we want the guarantee about the code "
             "that actually runs."),
        remember="The guarantee must be about the code that runs.",
        deeper="0.3010 × 256 = 77.056 → 77 and 0.2995 × 256 = 76.672 → 77 with round-half-away. With a = 1.0 "
               "(code 256), both logits are 77·256/256 = 77. A model-level quantized verifier would also see this "
               "tie; it might idealize the rounding, clamp or accumulator width."),
        None, "1. Problem: a model guarantee is not a C guarantee")
    accent_bar(s, 0.5, 1.15, 1.3)
    L.text(s, 0.75, 1.05, 3.6, 1.9, [
        P("Real-valued model", size=15, bold=True, color=INDIGO),
        P("w_{c} = 0.3010,  w_{k} = 0.2995,  a = 1.0", space_before=6),
        P("z_{c} − z_{k} = **+0.0015**", space_before=6),
        P("class c wins", color=MUTED, space_before=4)], size=14)
    L.arrow(s, 4.35, 1.95, 5.3, 1.95, color=GREY, width=1.75)
    L.text(s, 4.2, 1.5, 1.3, 0.4, [P("Q7.8: × 256,"), P("round")], size=11, color=MUTED, align="c")
    L.text(s, 5.55, 1.05, 4.0, 1.9, [
        P("Fixed-point C", size=15, bold=True, color=INDIGO),
        P("w_{c} → 77,  w_{k} → 77,  a → 256", space_before=6),
        P("g_{c} − g_{k} = **0**", space_before=6),
        P("tie: the strict property fails", color=BLUE, space_before=4)], size=14)
    group(s, 0.75, 3.15, 8.8, 1.2, "What the deployed C adds", [
        "Rescaling after every layer, round-half-away-from-zero, a 16-bit clamp",
        "A finite accumulator and a fixed evaluation order"])
    note_line(s, 4.5, "Illustrative arithmetic, not measured data: 0.3010·256 = 77.056 → 77; 0.2995·256 = 76.672 → 77. "
                      "This tie already appears in the quantized model; guarantees for a quantized model may not "
                      "transfer to its implementation [4].", size=10.5)


def s_bg_formal(D):
    D.section("Background")
    s = D.new(dict(
        time=40, objective="Explain what a formal proof adds to testing, using our own property.",
        say=("Testing runs chosen inputs and checks the outputs. That is strong evidence, but only for those "
             "inputs. Formal verification asks a different question: does a property hold for every input in a "
             "domain? In our case the domain is this crop, where every colour value may change by one level, all "
             "at the same time. That is up to 3 to the 3,072 images. The property is that the true class keeps a "
             "strictly higher score than all 42 other classes. A proof covers the whole region, but only that "
             "region, and only under the stated model."),
        remember="A proof covers every input in one small region, not every traffic sign.",
        deeper="A coordinate at 0 or 255 has only two admissible values, so 3^3072 is an upper bound. ε = 1 byte "
               "is 1/256 after normalization; the region is defined on the resized 32×32 RGB bytes."),
        None, "2. Background: formal verification goes beyond testing")
    accent_bar(s, 0.5, 1.15, 2.95)
    group(s, 0.75, 1.05, 4.6, 1.35, "Testing", [
        "Runs selected inputs and checks the outputs.",
        "Strong evidence, but only for the inputs that were run."])
    group(s, 0.75, 2.5, 4.6, 1.6, "Formal verification", [
        "Asks whether a property holds for every input in a specified domain.",
        "A valid proof covers all of them, under the stated model and assumptions."])
    L.picture(s, ASSETS / "gtsrb_06267_32x32.png", 5.75, 1.1, w=1.25)
    L.text(s, 7.15, 1.1, 2.45, 1.25, [
        P("Region B_{1}(x)", bold=True, color=INDIGO),
        P("each of the 3,072 channel values may move by ±1 level, simultaneously", space_before=3),
        P("up to 3^{3072} images", color=MUTED, space_before=3)], size=12)
    L.arrow(s, 7.6, 2.5, 7.6, 2.95, color=GREY, width=1.5)
    L.text(s, 5.75, 3.0, 3.85, 1.1, [
        P("Property for every x′ in B_{1}(x):", size=12, color=MUTED),
        P("g_{c}(x′) > g_{k}(x′)   for all k ≠ c", size=15, font="Cambria", space_before=4),
        P("the true class keeps a strictly positive margin", size=12, color=MUTED, space_before=4)], size=13)
    note_line(s, 4.45, "The proof is local: it covers this region of this image under the C semantics. It says "
                       "nothing about other signs, the camera pipeline or the vehicle.", size=11.5)


def s_bg_tools(D):
    s = D.new(dict(
        time=55, objective="Give each tool one clear role, and show which parts are trusted.",
        say=("Four names will come up. CROWN is a bound-propagation method: it relaxes ReLUs with linear bounds "
             "and substitutes backwards to bound a neuron or a margin. In our pipeline it only proposes "
             "candidates. Bounded model checking turns a program into logical constraints, within fixed limits, "
             "and an SMT solver, here Z3, decides those constraints with exact machine integers. ESBMC is the "
             "model checker that does this for C. The flow on the right is the whole idea: candidate bounds "
             "become small C proof obligations, ESBMC checks each one, and a Python step composes them. That "
             "composition and the binding to the weights are trusted, not proved by ESBMC."),
        remember="CROWN proposes, ESBMC checks small C obligations, and Python composes them.",
        deeper="ESBMC never checks the whole CNN in the successful runs: alone, it stopped at 24 first-layer "
               "outputs (RQ2). A FAILED obligation means the candidate was wrong or too loose, not that the "
               "network is wrong."),
        None, "2. Background: CROWN, BMC, SMT and ESBMC")
    accent_bar(s, 0.5, 1.15, 3.0)
    L.text(s, 0.75, 1.05, 4.9, 3.2, [
        P("CROWN", size=14, bold=True, color=INDIGO),
        P("Linear relaxations and back-substitution give bounds and relations between neurons. Here it only "
          "proposes candidates.", size=12.5),
        P("BMC", size=14, bold=True, color=INDIGO, space_before=7),
        P("Writes program behaviour, within explicit limits, as logical constraints.", size=12.5),
        P("SMT (Z3)", size=14, bold=True, color=INDIGO, space_before=7),
        P("Decides those constraints, including exact finite-width integer arithmetic.", size=12.5),
        P("ESBMC", size=14, bold=True, color=INDIGO, space_before=7),
        P("SMT-based bounded model checker for C. It checks our generated C harnesses.", size=12.5)])
    note_line(s, 4.3, "CROWN does not prove the code correct. ESBMC does not check the whole CNN in one run.",
              x=0.75, w=4.9, size=11)
    d = Diagram("tool_roles", "Roles of CROWN, ESBMC/Z3 and the trusted composition")
    steps = [("cand", "Candidate interval bounds", "finder"),
             ("crown", "CROWN-style integer analysis", "finder"),
             ("obl", "Generated C proof obligations", "box"),
             ("esbmc", "ESBMC + Z3", "key"),
             ("ver", "Verified local obligations", "key"),
             ("comp", "Trusted composition and binding", "trusted"),
             ("out", "Certificate, or inconclusive", "soft")]
    y = 1.05
    for nid, label, st in steps:
        d.node(nid, 6.2, y, 3.3, 0.4, [P(label, bold=nid in ("esbmc", "out"))], style=st, size=11.5)
        y += 0.5
    for a, b in zip(steps, steps[1:]):
        d.edge(a[0], b[0], side="v")
    D.diagram(d, s)
    note_line(s, 4.6, "dashed: untrusted finder · blue: checked by ESBMC · grey: trusted Python", x=6.2, w=3.4,
              size=9.5)


def s_contrib(D):
    D.section("Contribution")
    s = D.new(dict(
        time=45, objective="State what is new and what is reused, without overclaiming.",
        say=("We did not invent CROWN, model checking or fixed-point formats. What we did is put them together "
             "around the deployed code. First, an untrusted integer version of CROWN proposes bounds, and ESBMC "
             "checks each generated obligation on the fixed-point arithmetic. Second, we state a certification "
             "criterion, and we list what it trusts. Third, we evaluated it on 80 pre-registered test regions, "
             "and we ran the same C code on an Android Automotive board. The closest related tool, QNNVerifier, "
             "checks C code as one query; CEG4N and Quadapter choose quantization formats."),
        remember="The contribution is the integration and its measured cost, not a new algorithm.",
        deeper="Unlike our earlier PreQ-BMC work on small dense networks, the Q7.8 format is fixed before "
               "verification; there is no per-layer format synthesis here. We did not run QNNVerifier, CEG4N or "
               "Quadapter (qualitative comparison, backup)."),
        None, "3. Objectives and contributions")
    accent_bar(s, 0.5, 1.15, 3.2)
    L.text(s, 0.75, 1.05, 5.55, 3.4, [
        P("1. Check candidate bounds against the C arithmetic", size=15, bold=True, color=INDIGO),
        P("An untrusted integer CROWN finder proposes bounds; ESBMC checks each generated obligation.",
          bullet=True, space_before=3),
        P("2. Make the certification criterion explicit", size=15, bold=True, color=INDIGO, space_before=9),
        P("Encoding, layer obligations, composition and strict margins must all hold; trusted steps are listed.",
          bullet=True, space_before=3),
        P("3. Evaluate on test data and on the board", size=15, bold=True, color=INDIGO, space_before=9),
        P("80 pre-registered GTSRB test regions; native AAOS run for latency, memory and output parity.",
          bullet=True, space_before=3)], size=13)
    L.text(s, 6.65, 1.05, 2.95, 3.6, [
        P("Reused", size=13, bold=True, color=MUTED),
        P("CROWN [8], ESBMC [14], layer contracts, ⟨Q, I, F⟩ formats", size=11.5, space_before=2),
        P("Closest related work", size=13, bold=True, color=MUTED, space_before=10),
        P("QNNVerifier [11]: C code, one SMT query", size=11.5, bullet=True, space_before=2),
        P("CEG4N [12], Quadapter [13]: format synthesis", size=11.5, bullet=True, space_before=2),
        P("Mistry et al. [9], QEBVerif [10]: quantized model", size=11.5, bullet=True, space_before=2),
        P("Comparison table in backup.", size=10.5, color=MUTED, space_before=8)], size=11.5)


def s_workflow(D):
    D.section("Methodology")
    s = D.new(dict(
        time=45, objective="Show the two paths and where the formal claim ends.",
        say=("This is Figure 1 of the paper. We quantize the trained CNN to Q7.8 and generate one C file, "
             "identified by its hash. On the left, the generated harnesses are checked off-line by ESBMC; that "
             "path gives the formal result. On the right, the same source is compiled and run on the VIM3 board; "
             "that path gives measurements. The proof covers the C source, from the resized byte image to the "
             "comparison of the 43 scores. It does not cover the compiled binary."),
        remember="Left path: proof about the C source. Right path: measurements on the board.",
        deeper="The 8-bit Q3.4 variant was only evaluated for accuracy on validation (80.75%, below the 90% gate). "
               "The compact int16 build is a separate file with the same arithmetic; it is not certified."),
        None, "4. Methodology: one C source, two evaluation paths")
    L.picture(s, ASSETS / "paper_fig1_pipeline.png", 0.45, 1.0, w=9.1)
    note_line(s, 3.33, "Fig. 2. PreQ-BMC workflow (Fig. 1 of the paper).", size=10.5, x=0.45)
    accent_bar(s, 0.5, 3.72, 0.85)
    group(s, 0.75, 3.62, 8.8, 1.35, None, [
        "Left: generated harnesses are checked off-line by ESBMC; this gives the formal result.",
        "Right: the same int64 C source is compiled and run on the VIM3; this gives measurements, not proofs.",
        "Verification boundary: from the resized 32 × 32 byte crop to the comparison of the 43 logits."], size=13)


def s_semantics(D):
    s = D.new(dict(
        time=50, objective="Make the verified arithmetic and the property concrete.",
        say=("This is what every neuron in the C file computes. The input byte b becomes the Q7.8 code b. The dot "
             "product is accumulated in a signed 128-bit integer, divided by 256 with rounding half away from "
             "zero, the bias is added, the value is clamped to 16 bits, and hidden layers apply ReLU. The property "
             "below is exactly the one from the background slide, now written for the program g: the true class "
             "must strictly beat every other class for every input in the region."),
        remember="We verify this integer arithmetic, clamp and rounding included.",
        deeper="Accumulator overflow is excluded by a static Python envelope: the largest layer bound is "
               "33,948,696,576, below 2^35. The int64 and int16 builds differ only in storage type."),
        None, "4. Methodology: what the C program computes")
    d = Diagram("fixed_point_semantics", "Fixed-point neuron semantics in the deployed C")
    steps = [("enc", "Encode", "byte b → code b"),
             ("mac", "Accumulate", "Σ w·a, signed __int128"),
             ("rnd", "Rescale", "÷ 2^{8}, round half away"),
             ("clp", "Bias, clamp", "+ b, clamp to 16 bits"),
             ("relu", "ReLU", "hidden layers only")]
    for i, (nid, h, t) in enumerate(steps):
        d.node(nid, 0.45 + i * 1.86, 1.1, 1.6, 0.78, [P(h), P(t, size=11, bold=False)], style="box", size=13)
    for a, b in zip(steps, steps[1:]):
        d.edge(a[0], b[0])
    D.diagram(d, s)
    note_line(s, 1.98, "Q7.8 = ⟨16, 7, 8⟩: code n represents n·2^{−8}, range [−128, 128 − 2^{−8}]. Same arithmetic in "
                       "the int64_t and int16_t builds.", size=11, x=0.45, w=9.1)
    accent_bar(s, 0.5, 2.6, 1.75)
    L.text(s, 0.75, 2.5, 5.0, 1.95, [
        P("Local robustness of the program g", size=15, bold=True, color=INDIGO),
        P("B_{ε}(x) = { x′ ∈ X : ‖x′ − x‖_{∞} ≤ ε },   ε = 1", size=15, font="Cambria", space_before=8),
        P("g_{c}(Q_{in}(x′)) > g_{k}(Q_{in}(x′))   ∀x′ ∈ B_{ε}(x), ∀k ≠ c", size=15, font="Cambria",
          space_before=8)], size=15)
    group(s, 5.95, 2.55, 3.6, 1.9, None, [
        "Strict inequality: a tie counts as a failure",
        "Overflow excluded by a static bound (trusted Python)",
        "Pixel-level variation only; not physical attacks or blur"], size=12.5)


def s_stages(D):
    s = D.new(dict(
        time=60, objective="Explain the two proof stages, and why a FAILED box margin is not a counterexample.",
        say=("For each certified image the proof has two stages. First, interval boxes for every neuron, in "
             "blocks of 24. ESBMC verified all 589 blocks. But with boxes alone, all 42 margin checks failed. "
             "That is expected: a box allows a low score for the true class and a high score for a rival at the "
             "same time, even if no input produces both. Second, integer CROWN chains relate each margin to "
             "earlier layers. About 49 to 51 thousand small C harnesses check these chains, and all 42 margins "
             "were verified. The rules on the right compose the pieces into one network-level claim."),
        remember="The boxes could not prove the margins; the relational chains could.",
        deeper="The 84 FAILED box obligations per image (42 margins + 42 abstract witnesses) are marked "
               "required_for_certificate = false; the witnesses do not imply a real input. A concrete "
               "counterexample would be a byte image in the region that the C program misclassifies."),
        None, "4. Methodology: interval boxes, then relational chains")
    d = Diagram("proof_stages", "Box stage, chain stage and composition for a certified image")
    d.node("box", 0.5, 1.05, 4.75, 1.0, [P("1. Box stage: interval facts"),
                                         P("blocks of 24 neurons; ESBMC replays endpoints, checks monotonicity",
                                           size=11, bold=False),
                                         P("589 / 589 blocks VERIFIED · 42 margins FAILED", size=11.5, bold=True,
                                           color=BLUE)], style="box", size=13, align="l")
    d.node("chain", 0.5, 2.4, 4.75, 1.0, [P("2. Chain stage: integer CROWN"),
                                          P("relates each margin to earlier layers; ≈49k–51k C harnesses",
                                            size=11, bold=False),
                                          P("all 42 margins VERIFIED", size=11.5, bold=True, color=BLUE)],
           style="key", size=13, align="l")
    d.node("comp", 0.5, 3.75, 4.75, 0.7, [P("3. Composition (trusted Python)"),
                                          P("one verified source per fact; binding to the C arrays", size=11,
                                            bold=False)], style="trusted", size=13, align="l")
    d.edge("box", "chain", label="boxes forget correlations", side="v").edge("chain", "comp", side="v")
    D.diagram(d, s)
    L.text(s, 5.65, 1.05, 3.95, 0.3, [P("Composition rules")], size=15, bold=True, color=INDIGO)
    rows = [("Q_{in}(B_{ε}(x)) ⊆ A_{1}", "input coverage"),
            ("∀a ∈ A_{l}: f_{l}^{C}(a) ∈ G_{l}", "each layer, per block or chain"),
            ("G_{l} ⊆ A_{l+1}", "layers link"),
            ("G_{L} ⊆ { z : z_{c} > z_{k} }", "strict margins")]
    for i, (eq, lab) in enumerate(rows):
        y = 1.45 + i * 0.5
        L.text(s, 5.65, y, 2.4, 0.42, [P(eq)], size=13.5, font="Cambria", anchor="m")
        L.text(s, 8.05, y, 1.55, 0.42, [P(lab)], size=10.5, color=MUTED, anchor="m")
    note_line(s, 3.6, "A FAILED box margin is an abstract obligation that intervals could not prove. It is not an "
                      "input that breaks the network.", x=5.65, w=3.95, size=11.5, h=0.85)
    note_line(s, 4.62, "Counts per certified image (06267 and 04083).", x=0.5, w=4.75, size=10)


def s_trust(D):
    s = D.new(dict(
        time=45, objective="Separate what ESBMC proves, what we trust, and what is outside.",
        say=("This slide is the honest summary of the proof. ESBMC proves each obligation: the box arithmetic, "
             "every chain step, the rounding and clamp lemmas, and the margin closure. A Python checker composes "
             "them and binds the certificate to the weights in the C file; ESBMC only spot-checks that binding. "
             "So the network-level claim depends on that Python step. After submission we also found that zero-"
             "product columns had not been asserted; we checked them separately, and they passed. The compiler, "
             "the board, Android Automotive and the int16 build are outside the guarantee."),
        remember="The network claim is conditional on a trusted Python composition.",
        deeper="Post-submission audit: 241 (06267) + 264 (04083) supplementary harnesses, all VERIFIED; the added "
               "structural checks (layer skipping, wrong-neuron citation) pass for both test exports."),
        None, "4. Methodology: what is proved, trusted, and outside")
    cols = [("Proved by ESBMC", BLUE, ["Box facts: endpoint arithmetic and monotonicity lemmas",
                                       "Affine and ReLU chain steps", "Rounding and clamp lemmas",
                                       "Output-margin closure"]),
            ("Trusted (Python, tools)", INDIGO, ["Dependency closure and chain-step linkage",
                                                 "Binding to the C arrays (ESBMC on sampled rows)",
                                                 "Interval argument; static overflow bound",
                                                 "ESBMC 7.11 + Z3, pinned flags"]),
            ("Outside the guarantee", MUTED, ["Compiler and binary", "AAOS, kernel, hardware",
                                              "Inputs outside B_{ε}(x)", "Compact int16 build"])]
    for i, (h, col, items) in enumerate(cols):
        x = 0.5 + i * 3.05
        L.shape(s, x, 1.15, 0.06, 2.75, fill=col, kind="rect")
        L.text(s, x + 0.2, 1.05, 2.75, 0.35, [P(h)], size=15, bold=True, color=col)
        L.text(s, x + 0.2, 1.5, 2.75, 2.5, [P(t, bullet=True, space_before=4 if k else 0)
                                            for k, t in enumerate(items)], size=12.5)
    note_line(s, 4.15, "Python links the harnesses to the stored weights and to each other. After submission, the "
                       "original exports needed supplementary checks for omitted zero-product columns (backup).",
              size=12, color=TEXT, h=0.7)


def s_setup(D):
    D.section("Evaluation")
    s = D.new(dict(
        time=40, objective="Give the experimental setting in one look.",
        say=("We used GTSRB. Training and validation images are split by sign track, so the same physical sign "
             "never appears in both; the official test set is separate. The CNN has about 14 thousand neurons, "
             "and the C code reaches 91.35 percent test accuracy. Before running any verification on test data, "
             "we fixed 80 test images, the radius, the source hashes, the limits and the outcome rules in a "
             "versioned protocol. Verification ran on an x86 host; the board is a Khadas VIM3."),
        remember="80 test images were fixed before any verification run.",
        deeper="Protocol drafted with n = 100 and cut to the first 80 of the same seeded draw before any test run "
               "(budget). RQ1 certification, RQ2 cost, RQ3 latency and memory, RQ4 host-to-board parity."),
        None, "5. Experimental setup")
    accent_bar(s, 0.5, 1.15, 3.3)
    group(s, 0.75, 1.05, 4.4, 1.75, "Model and data", [
        "GTSRB: 31,379 train / 7,830 validation (split by sign track); 12,630 official test",
        "5-layer CNN, 14,123 neurons, global Q7.8",
        "Test accuracy: float32 91.32%, C 91.35%"], size=12.5)
    group(s, 0.75, 2.9, 4.4, 1.6, "Pre-registered protocol", [
        "80 test images (seed 20260925), ε = 1 byte",
        "Sample, hashes, limits and outcome rules fixed before any test run"], size=12.5)
    L.shape(s, 5.45, 1.15, 0.06, 3.3, fill=INDIGO, kind="rect")
    group(s, 5.7, 1.05, 3.9, 1.75, "Verification host", [
        "x86-64, 20 GB RAM (WSL2)",
        "ESBMC 7.11.0 + Z3; 60 s and 4 GiB per chain harness"], size=12.5)
    group(s, 5.7, 2.9, 3.9, 1.6, "Board", [
        "Khadas VIM3, one thread on the Cortex-A73 cluster",
        "AAOS userdebug (Baklava pre-release); GCC 13.3, -O2, static"], size=12.5)
    note_line(s, 4.6, "RQ1 certification · RQ2 cost · RQ3 latency and memory · RQ4 host-to-board parity",
              size=12, color=INDIGO)


def s_rq1(D):
    D.section("Results")
    rows = B.read_csv("rq1_outcomes.csv")[::-1]
    s = D.new(dict(
        time=65, objective="Report the certification outcome with the full denominator.",
        say=("All 80 regions stay in the denominator. In the pre-registered primary run, one region was certified. "
             "Sixteen checks had been stopped by the host memory guard, so we resumed them with the same "
             "certificates and limits, but fewer parallel jobs. One more completed: 2 of 80. Eight images are "
             "already wrong at the centre. For 54 the finder could not bound the margin above zero, and 16 were "
             "stopped again by memory. Those 70 are unresolved: we found no counterexample, but we also did not "
             "search for one."),
        remember="1 of 80 in the primary run, 2 of 80 after the rerun; 70 unresolved, not non-robust.",
        deeper="Wilson 95% CIs: 1.25% [0.2, 6.7] and 2.5% [0.7, 8.7]. Among the 72 correctly classified: 1/72 "
               "and 2/72. Ceiling of this finder: 18/80 = 22.5%. Median worst screen margin of the 54: −6,038.5."),
        None, "6. Results (RQ1): 1/80 certified, 2/80 after rerun")
    cats = [r["run"] for r in rows]
    series = [("Certified", [int(r["certified"]) for r in rows]),
              ("Checker inconclusive (memory guard)", [int(r["checker_inconclusive"]) for r in rows]),
              ("Finder inconclusive (relaxation gap)", [int(r["finder_inconclusive"]) for r in rows]),
              ("Misclassified at centre", [int(r["misclassified"]) for r in rows])]
    gf = L.bar_chart(s, 0.35, 1.0, 5.9, 3.1, cats, series, [BLUE, "8C88F8", "C9CCDA", GREY], horizontal=True,
                     stacked=True, legend=True, label_colors=[WHITE, WHITE, TEXT, WHITE], axis_max=80, gap=45,
                     size=11, show_val_axis=False)
    gf.chart.plots[0].series[0].data_labels.show_value = False
    note_line(s, 4.15, "n = 80, ε = 1 byte, 95% Wilson CIs. Rerun: same certificates, harnesses and per-call "
                       "limits; fewer parallel jobs.", x=0.45, w=5.8, size=10)
    accent_bar(s, 6.5, 1.1, 3.4)
    L.text(s, 6.75, 1.0, 2.85, 3.6, [
        P("1 / 80", size=28, bold=True, color=INDIGO),
        P("pre-registered primary run", size=11), P("1.25%, 95% CI [0.2, 6.7]", size=11, color=MUTED),
        P("2 / 80", size=28, bold=True, color=BLUE, space_before=8),
        P("after the disclosed rerun", size=11), P("2.5%, 95% CI [0.7, 8.7]", size=11, color=MUTED),
        P("8 wrong at the centre", size=12.5, bold=True, space_before=12),
        P("70 unresolved: 54 relaxation gaps, 16 memory aborts", size=12),
        P("No concrete counterexample; no falsification search was run.", size=11, color=MUTED,
          space_before=6)])


def s_rq2(D):
    s = D.new(dict(
        time=55, objective="Show what the verification cost and where direct checking stopped.",
        say=("The table has two different experiments. On top, ESBMC directly on a C file: the compact int16 build, "
             "a validation image, and a simpler interval property. The whole network timed out; 24 first-layer "
             "outputs verified, and more ran out of memory. Below, the composed proof for the two certified test "
             "images. The box stage verified its blocks but not the margins; the chain stage proved them with "
             "about 49 to 51 thousand calls, and 12 to 20 hours of ESBMC time summed over calls. This is not a "
             "controlled comparison; it shows where each configuration stopped."),
        remember="About 50 thousand checks and 12–20 hours of summed ESBMC time per certified image.",
        deeper="Summed time is not wall-clock or CPU time; on validation images checking took 3–5 h at 4 jobs. "
               "04083 partly ran at 12 jobs, hence its larger time and aggregate RSS. Layer 2 took 56–58% of the "
               "chain time."),
        None, "6. Results (RQ2): verification cost")
    rows = [["Configuration", "Neurons", "ESBMC time", "Calls", "Peak RSS", "Outcome"]]
    groups, last = [], None
    for r in B.read_csv("rq2_cost.csv"):
        if r["group"] != last:
            groups.append(len(rows))
            rows.append([r["group"], "", "", "", "", ""])
            last = r["group"]
        rows.append([r["configuration"], r["neurons"], r["esbmc_time"], r["calls"], r["peak_rss"], r["outcome"]])
    L.table(s, 0.45, 1.0, 9.1, rows, [2.75, 0.85, 1.6, 0.85, 1.0, 2.05], row_h=0.255, size=10.5,
            group_rows=groups, align=["l", "r", "r", "r", "r", "l"])
    t = s.shapes[-1].table
    for i, r in enumerate(rows):
        if r[5] == "VERIFIED":
            for run in t.cell(i, 5).text_frame.paragraphs[0].runs:
                run.font.color.rgb = L.rgb(BLUE)
                run.font.bold = True
    note_line(s, 3.6, "¹ Box stage: 589/589 blocks VERIFIED; its 42 interval-margin and 42 abstract-witness checks "
                      "FAILED; the chain stage then proved all 42 margins. ESBMC time is summed over calls; chain RSS "
                      "is aggregated over parallel jobs, each call ≤ 4 GiB. Different file, image and property: not a "
                      "controlled comparison.", size=9.5, x=0.45, w=9.1, h=0.55)
    accent_bar(s, 0.5, 4.27, 0.55)
    group(s, 0.75, 4.18, 8.8, 0.95, None, [
        "Direct ESBMC verified at most 24 layer-0 outputs; 48 outputs ran out of memory.",
        "Chain checking cost 177–188 µs per exported multiply term above ≈4k terms per harness."], size=12.5)


def s_rq34(D):
    rows = B.read_csv("rq3_board.csv")
    s = D.new(dict(
        time=65, objective="Report the board results, including the unfavourable latency.",
        say=("This is Figure 2 of the paper, side by side. Three builds: float32, the int64 file linked to the "
             "certificates, and a compact int16 file with the same arithmetic. Accuracy on validation is almost the "
             "same: nine images apart; note the axis starts at 89.5. Both integer builds gave exactly the host "
             "scores on all 7,830 images. But they were slower: 31.7 and 27.9 milliseconds against 22.0 for "
             "float32. And only the compact int16 build used less memory than float32."),
        remember="Bit-exact on the board, but the certificate-linked build is 1.44 times slower than float32.",
        deeper="Single pass, encode + forward, one thread with affinity to CPUs 2–5. Three passes give 1.44× and "
               "1.26×. Memory comes from a separate one-image × 1,000 run. Parity is measured, not a proof of "
               "binary equivalence."),
        None, "6. Results (RQ3–RQ4): execution on the Cortex-A73")
    cats = [r["build"] for r in rows]
    colors = [B.FIG_FLOAT, B.FIG_INT64, B.FIG_INT16]
    w, x0, gap = 2.98, 0.32, 0.08
    L.bar_chart(s, x0, 1.0, w, 2.62, cats, [("Accuracy (%)", [float(r["val_accuracy"].rstrip("%")) for r in rows])],
                [B.FIG_FLOAT], number_format='0.00"%"', axis_format="0.0", point_colors=colors, axis_min=89.5,
                axis_max=90.7, major_unit=0.5, gap=45, title="(a) Validation accuracy (%)", size=10)
    L.bar_chart(s, x0 + w + gap, 1.0, w, 2.62, cats,
                [("Median", [float(r["latency_median_ms"]) for r in rows]),
                 ("P95", [float(r["latency_p95_ms"]) for r in rows])],
                [B.FIG_FLOAT, B.FIG_P95], number_format="0.00", axis_format="0", axis_max=40, major_unit=10,
                gap=60, legend=True, legend_pos="top", patterns=[None, "wdUpDiag"],
                title="(b) Inference latency (ms)", size=10, label_size=7)
    L.bar_chart(s, x0 + 2 * (w + gap), 1.0, w, 2.62, cats, [("Peak RSS (KiB)", [int(r["rss_kib"]) for r in rows])],
                [B.FIG_FLOAT], number_format="#,##0", point_colors=colors, axis_max=3600, major_unit=1000, gap=45,
                title="(c) Peak resident memory (KiB)", size=10)
    note_line(s, 3.63, "Fig. 3. (a) 7,075 / 7,066 / 7,066 of 7,830 correct; axis starts at 89.5%. (b) One pass, "
                       "encode + forward, one thread on the A73 cluster. (c) Separate run, one image × 1,000.",
              size=9.5, x=0.45, w=9.1, h=0.4)
    accent_bar(s, 0.5, 4.15, 0.55)
    group(s, 0.75, 4.07, 8.8, 1.0, None, [
        "Both integer builds matched all 43 host logits on 7,830 validation images (measured, not a proof).",
        "Certificate-linked int64: 1.44× slower than float32; compact int16: 1.27×. Only int16 reduced RSS."],
          size=12.5)


def s_slow(D):
    s = D.new(dict(
        time=40, objective="Explain the slowdown with the machine code, without overclaiming a cause.",
        say=("We disassembled the binaries that ran on the board. No inspected loop uses NEON, not even float32. "
             "The float loop is six scalar instructions per weight. Our integer loop is ten, because the C "
             "accumulates in 128 bits: the product needs mul and smulh, and the sum needs adds and adc. On the x86 "
             "host, the int16 build was faster than float32. So this longer loop is a likely reason for the gap on "
             "the A73, but we measured whole inferences, not cycles."),
        remember="No NEON anywhere; the 128-bit accumulation makes the integer loop longer.",
        deeper="GCC 13.3 -O2 does not vectorize a float reduction without -ffast-math; -ffp-contract=off also blocks "
               "fmadd. The static envelope (< 2^35) would allow a 64-bit accumulator (smaddl), but that is a new "
               "file with its own certificate; not measured."),
        None, "6. Results: why the integer builds are slower")
    L.text(s, 0.5, 1.0, 3.6, 0.3, [P("float32 loop (6 instructions)")], size=13.5, bold=True, color=INDIGO)
    fl = ["ldr   s0, [x0], #4", "ldr   s2, [x1], #172", "fmul  s0, s0, s2", "fadd  s1, s1, s0", "cmp   x0, x2",
          "b.ne  <loop>"]
    L.text(s, 0.5, 1.38, 3.6, 2.6, [P(c) for c in fl], size=12, font=L.MONO, line_spacing=1.05)
    L.shape(s, 4.35, 1.05, 0.03, 2.85, fill=LIGHT, kind="rect")
    L.text(s, 4.6, 1.0, 5.0, 0.3, [P("int16 loop (10 instructions)")], size=13.5, bold=True, color=INDIGO)
    il = [("ldrsh x7, [x26, x11, lsl #1]", None), ("add   x11, x11, #0x1", None), ("ldrsh x8, [x28], #48", None),
          ("mul   x0, x7, x8", "low 64 bits"), ("smulh x7, x7, x8", "high 64 bits"),
          ("adds  x0, x0, x1", "128-bit add"), ("mov   x1, x0", None), ("adc   x10, x7, x10", "with carry"),
          ("cmp   x11, #0x3", None), ("b.ne  <loop>", None)]
    L.text(s, 4.6, 1.38, 5.0, 2.6, [P(f"{c:<20} // {n}" if n else c, bold=bool(n), color=BLUE if n else TEXT)
                                    for c, n in il], size=11.5, font=L.MONO, line_spacing=1.0)
    note_line(s, 3.95, "Excerpts from objdump of the board binaries (int64: same loop with ldr).", size=10, x=0.5)
    accent_bar(s, 0.5, 4.32, 0.55)
    group(s, 0.75, 4.25, 8.8, 0.85, None, [
        "No NEON in the inspected loops of any build. On x86-64 the int16 build was faster (1.99 vs. 2.38 ms).",
        "A likely contributor to the A73 gap, not a measured cause: we timed whole inferences, not cycles."],
          size=12)


def s_limits(D):
    D.section("Conclusions")
    s = D.new(dict(
        time=40, objective="State the main limits plainly.",
        say=("Three limits matter most. First, bound precision: for 54 test regions the finder could not prove the "
             "margin. Second, cost: about 50 thousand checks and 12 to 20 hours of summed ESBMC time per certified "
             "image, and 16 regions were stopped by host memory. Third, scope: one network, one radius, resized "
             "crops, and a claim that depends on trusted composition. On the right is what we do not claim."),
        remember="Local, conditional and costly: one network, one radius, one board.",
        deeper="On two validation images, most of the margin loss came from loose intermediate bounds at ε = 1; we "
               "have not shown that this explains all 54 test cases."),
        None, "7. Limitations")
    accent_bar(s, 0.5, 1.15, 3.3)
    group(s, 0.75, 1.05, 5.1, 1.1, "Bound precision", [
        "54 of 80 test regions stopped at the CROWN relaxation."], size=12.5)
    group(s, 0.75, 2.15, 5.1, 1.15, "Cost and resources", [
        "≈50k checks and 12–20 h summed per certified image; 16 regions aborted by host memory."], size=12.5)
    group(s, 0.75, 3.3, 5.1, 1.2, "Scope and trust", [
        "One CNN, one radius (ε = 1 byte), resized crops; composition, binding and overflow bound are trusted "
        "Python steps."], size=12.5)
    L.shape(s, 6.2, 1.15, 0.06, 3.3, fill=GREY, kind="rect")
    group(s, 6.45, 1.05, 3.15, 3.5, "Not established", [
        "Verification of the compiled binary", "AAOS or its services", "Automotive functional safety",
        "The full perception pipeline", "Worst-case execution time",
        "Sensor faults or physical perturbations"], size=12, hcolor=MUTED)


def s_conclusion(D):
    s = D.new(dict(
        time=40, objective="Close with what the evidence supports, and what comes next.",
        say=("To conclude. By composing ESBMC-checked obligations we certified the complete deployed C for one "
             "test region, and for two after the rerun; ESBMC alone stopped at 24 first-layer outputs. Bound "
             "precision and host memory stopped the others, and those remain unresolved. On the board, both integer "
             "builds matched the host exactly, but the certified code was slower than float32. Next, we want "
             "tighter intermediate bounds, input splitting with a proved composition rule, and a leaner build that "
             "is itself certified."),
        remember="Whole-network proofs of the C code are possible, but bounds and cost limit them today.",
        deeper="Directions supported by the diagnostics: optimized relaxations in the bound chains, MILP- or "
               "ESBMC-tightened box facts, and cheaper harness encodings."),
        None, "8. Conclusions and future work")
    accent_bar(s, 0.5, 1.15, 1.7)
    group(s, 0.75, 1.05, 8.8, 2.35, "Conclusions", [
        "Composing ESBMC-checked obligations certified the complete deployed C for 1 / 80 test regions, and 2 / 80 "
        "after the rerun; direct ESBMC verified at most 24 layer-0 outputs.",
        "Bound precision (54) and host memory (16) left 70 regions unresolved; no concrete counterexample was "
        "produced, and none was searched for.",
        "Both integer builds matched the host logits on the AAOS board; the certificate-linked build took 31.7 ms "
        "against 22.0 ms for float32."], size=13)
    accent_bar(s, 0.5, 3.6, 1.05)
    group(s, 0.75, 3.5, 8.8, 1.45, "Future work", [
        "Tighter intermediate bounds (optimized relaxations; MILP- or ESBMC-tightened facts)",
        "Input splitting with a proved composition rule",
        "A certified lean build (64-bit accumulator, int16 storage)"], size=13)


def s_thanks(D):
    s = D.new(dict(
        time=10, objective="Thank the audience and open questions.",
        say="Thank you. I am happy to take questions.",
        deeper="Backups: ESBMC harness, intervals vs. linear bounds, related work, composition, arithmetic, "
               "harness kinds, trust base and re-audit, inconclusive outcomes, rerun, scalability, A73 table, AAOS "
               "scope, tool comparison, flags and overflow."),
        None, "Thank you")
    L.text(s, 0.45, 1.3, 9.1, 0.8, [P("Questions?", size=36, bold=True, color=INDIGO)], align="c", anchor="m")
    L.text(s, 0.45, 2.25, 9.1, 0.4,
           [P("{souza.joao, gustavo.torres, wesley.borges, david.ferreira, janislley.sousa}@sidia.com")],
           size=13, color=MUTED, align="c")
    L.text(s, 1.2, 3.25, 7.6, 1.0, [
        P("Acknowledgment", bold=True, color=INDIGO, size=12),
        P("This work was supported by the Sidia Institute of Science and Technology, in partnership with Samsung "
          "Eletrônica da Amazônia LTDA, under Informatics Law n. 8387/91 and Art. 39 of Decree 10.521/2020.",
          size=11)], align="c")


# ==================================================================== backups
def b_esbmc_check(D):
    D.section("Backup")
    s = D.new(dict(
        time=0, objective="How ESBMC checks one C obligation.",
        say=("This is a simplified version of one generated ReLU lemma. Assumptions restrict the domain: a "
             "pre-activation value in a range, and an upper fact that was already proved. The code then uses the "
             "deployed clamp helper and ReLU. ESBMC turns this into a verification condition, and Z3 looks for "
             "values that satisfy the assumptions but break the assertion. If there are none, the obligation is "
             "VERIFIED."),
        deeper="Toy run with ESBMC 7.11: y = (77x + 128)/256 for any byte x; assert y ≤ 77 → VERIFIED; assert "
               "y ≤ 76 → FAILED with x = 255 (data/esbmc_demo)."),
        "Backup", "How ESBMC checks a C property")
    code = ["int32_t raw   = nondet();     // any pre-activation",
            "int32_t upper = nondet();     // any upper fact",
            "__ESBMC_assume(-R <= raw && raw <= R);",
            "__ESBMC_assume(raw <= upper); // fact already VERIFIED",
            "__int128 z = clamp_to_signed_range_i128(raw, 16);",
            "__int128 h = z > 0 ? z : 0;   // deployed clamp + ReLU",
            "__ESBMC_assert((upper > 0 ? upper : 0) - h >= 0,",
            "    \"upper fact bounds ReLU output\");"]
    L.text(s, 0.45, 1.0, 5.4, 0.3, [P("Simplified ReLU lemma harness (from the generated checker)")], size=11.5,
           bold=True, color=INDIGO)
    L.shape(s, 0.45, 1.32, 5.4, 2.55, fill="F4F5FB", line="D9DBE8", radius=0.04)
    L.text(s, 0.55, 1.38, 5.25, 2.45, [P(c) for c in code], size=10.5, font=L.MONO, line_spacing=1.05)
    steps = ["Assumptions restrict the domain.", "The harness encodes one proof obligation.",
             "ESBMC builds a verification condition.", "Z3 searches for a violating assignment.",
             "VERIFIED: the obligation holds under the assumptions.",
             "FAILED needs interpretation: a wrong or loose candidate, or an abstract margin; only an input "
             "replayed through the C is a counterexample.", "UNKNOWN (timeout, memout) is not a proof."]
    L.text(s, 6.1, 1.0, 3.5, 3.9, [P(f"{i + 1}. {t}", space_before=3 if i else 0) for i, t in enumerate(steps)],
           size=11.5)
    note_line(s, 4.05, "Toy run (ESBMC 7.11): y = (77·x + 128)/256 for any byte x — assert y ≤ 77: VERIFIED; "
                       "assert y ≤ 76: FAILED with x = 255.", x=0.45, w=5.4, size=10.5, h=0.7)


BACKUPS = [b_esbmc_check, B.s_bound_primer, B.s_related, B.s_composition, B.b_arith, B.b_harness, B.b_trust,
           B.b_inconclusive, B.b_rerun, B.b_scal, B.b_a73, B.b_aaos, B.b_compare, B.b_flags]
MAIN = [s_title, s_intro, s_problem, s_bg_formal, s_bg_tools, s_contrib, s_workflow, s_semantics, s_stages,
        s_trust, s_setup, s_rq1, s_rq2, s_rq34, s_slow, s_limits, s_conclusion, s_thanks]


def references_v6(D):
    D.section("References")
    B.references(D)


def write_notes(D, path):
    main = [n for n in D.notes if not n["backup"]]
    total = sum(n["time"] for n in main)
    words = sum(len(n["say"].split()) for n in main)
    out = ["# Speaker notes — SBESC 2026 SSV talk (v6)", "",
           f"Main talk: {len(main)} slides, planned {total // 60} min {total % 60:02d} s; about {words} spoken "
           f"words (≈ {words / max(total, 1) * 60:.0f} words per allocated minute). The same notes are in each "
           "slide's PowerPoint notes (Presenter View). Backup slides are not timed.", "",
           "| # | Slide | Time (s) | Cumulative | Words |", "|---|---|---:|---:|---:|"]
    cum = 0
    for n in main:
        cum += n["time"]
        out.append(f"| {n['number']} | {n['title']} | {n['time']} | {cum // 60}:{cum % 60:02d} | "
                   f"{len(n['say'].split())} |")
    out.append("")
    for n in D.notes:
        if n["backup"] and not any(o["backup"] for o in D.notes[:D.notes.index(n)]):
            out += ["---", "", "# Backup slides (for questions; not timed)", ""]
        if n["title"] == "References":
            continue
        out += [f"## {n['number']}. {n['title']}", ""]
        out += [f"**Goal.** {n['objective']}", ""]
        if n["time"]:
            out += [f"**Time.** about {n['time']} s", ""]
        out += [f"**Say.** {n['say']}", ""]
        if n.get("remember"):
            out += [f"**Remember.** {n['remember']}", ""]
        if n.get("deeper"):
            out += [f"**If asked.** {n['deeper']}", ""]
    path.write_text("\n".join(out), encoding="utf-8")
    return total, words


def main():
    D = Deck()
    for f in MAIN:
        f(D)
    for f in BACKUPS:
        f(D)
    references_v6(D)
    L.add_sections(D.prs, D.sections)
    D.prs.core_properties.title = "Verified Edge AI for Android Automotive"
    D.prs.core_properties.author = "Sidia Institute of Science and Technology"
    D.prs.core_properties.subject = "SBESC 2026 SSV presentation (v6)"
    D.prs.save(str(OUT))
    for d in D.diagrams:
        d.save_drawio(ROOT / "diagrams")
    total, words = write_notes(D, NOTES_MD)
    print(f"wrote {OUT.name}: {len(D.notes)} slides ({len(MAIN)} main, {total} s, {words} words); "
          f"{len(D.diagrams)} diagrams")


if __name__ == "__main__":
    main()

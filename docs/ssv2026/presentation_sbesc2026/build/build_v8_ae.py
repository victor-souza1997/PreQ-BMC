"""v8 (assertion-evidence): edits SBESC2026_SSV_PreQ-BMC_v7.pptx in place-copy; v7 is never written.

    python build/build_v8_ae.py      # from presentation_sbesc2026/

- Keeps every slide the user edited in v7 (their shapes, logos, header symbol, styling).
- Rewrites titles as assertions with a small section label, rewrites speaker notes.
- Adds 3 background slides (intervals, ESBMC/SMT, CROWN->ESBMC pipeline), a concise RQ2 slide and a
  notation backup; moves 3 dense v7 slides to backup.
"""
from __future__ import annotations

import copy
import re
from io import BytesIO
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.util import Inches, Pt

import deck_lib as L
from deck_lib import BLUE, GREY, INDIGO, LIGHT, TEXT, WHITE, P, Diagram

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "SBESC2026_SSV_PreQ-BMC_v7.pptx"
OUT = ROOT / "SBESC2026_SSV_PreQ-BMC_v8_AE.pptx"
NOTES_MD = ROOT / "SPEAKER_NOTES_SSV_V8.md"
MUTED = "5C5C5C"
E = 914400

L.STYLES["key"] = (WHITE, BLUE, False, BLUE, True)
L.STYLES["soft"] = (WHITE, LIGHT, False, TEXT, True)
L.STYLES["trusted"] = ("F1F1F5", "9A9DB0", False, TEXT, True)

EQ_HDR = "Equation Notation — Presenter Reference (not to be spoken)"


# ==================================================================== helpers on the v7 package
def find(prs, prefix):
    for s in prs.slides:
        for sh in s.shapes:
            if sh.has_text_frame and sh.name == "Title" and sh.text_frame.text.startswith(prefix):
                return s
    raise KeyError(prefix)


def title_shape(slide):
    for sh in slide.shapes:
        if sh.has_text_frame and sh.name == "Title":
            return sh
    return None


def set_title(slide, title, kicker=None, size=19, two_lines=False):
    sh = title_shape(slide)
    if sh is None:
        sh = L.text(slide, 0.45, 0.32, 8.1, 0.55, [P(" ")], size=size, bold=True, anchor="m", name="Title")
    tf = sh.text_frame
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    for r in list(tf.paragraphs[0].runs):
        r._r.getparent().remove(r._r)
    L.fill_frame(tf, [P(title)], size=size, bold=True)
    if two_lines:
        sh.top, sh.height = Inches(0.3), Inches(0.72)
    else:
        sh.top, sh.height = Inches(0.32), Inches(0.55)
    for old in [x for x in slide.shapes if x.name == "Kicker"]:
        old._element.getparent().remove(old._element)
    if kicker:
        L.text(slide, 0.45, 0.1, 6.0, 0.22, [P(kicker)], size=9, color=MUTED, bold=True, name="Kicker")


def notes(slide, d):
    parts = [f"[{d['time']} s] Assertion: {d['assertion']}" if d.get("time") else f"Assertion: {d['assertion']}"]
    if d.get("evidence"):
        parts.append(f"Evidence on the slide: {d['evidence']}")
    parts.append(d["say"])
    if d.get("remember"):
        parts.append(f"Remember: {d['remember']}")
    if d.get("deeper"):
        parts.append(f"If asked: {d['deeper']}")
    if d.get("eq"):
        parts.append(EQ_HDR + "\n" + "\n".join(f"- {x}" for x in d["eq"]))
    L.set_notes(slide, "\n\n".join(parts))
    slide._v8 = d


def chrome_from(src, dst):
    """Copy header symbol, footer logos and page-number box (with image relationships) from src to dst."""
    tree = dst.shapes._spTree
    for sh in src.shapes:
        top = sh.top / E
        is_pic = sh.shape_type == 13
        is_num = sh.has_text_frame and sh.text_frame.text.strip().isdigit() and top > 5.0
        if not ((is_pic and (top < 0.6 or top > 5.0)) or is_num):
            continue
        el = copy.deepcopy(sh._element)
        for blip in el.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
            rid = blip.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
            part = src.part.related_part(rid)
            blip.set("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed",
                     dst.part.relate_to(part, RT.IMAGE))
        tree.append(el)


def new_slide(prs, template_slide):
    s = prs.slides.add_slide(template_slide.slide_layout)
    chrome_from(template_slide, s)
    return s


def accent_bar(s, x, y, h):
    L.shape(s, x, y, 0.06, h * 0.72, fill=INDIGO, kind="rect")
    L.shape(s, x, y + h * 0.72, 0.06, h * 0.28, fill=BLUE, kind="rect")


def note_line(s, y, text, x=0.5, w=9.0, size=10.5, color=MUTED, h=0.45):
    return L.text(s, x, y, w, h, [P(text)], size=size, color=color)


# ==================================================================== new slides
def slide_intervals(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Independent interval bounds lose relationships between neurons", "Background")
    d = Diagram("v8_intervals", "Interval vs. relational bounds on a toy network")
    d.node("x1", 0.5, 1.15, 1.3, 0.5, [P("x_{1} ∈ [−1, 2]")], style="soft", size=12)
    d.node("x2", 0.5, 2.05, 1.3, 0.5, [P("x_{2} ∈ [−2, 1]")], style="soft", size=12)
    d.node("z1", 2.2, 1.15, 1.55, 0.5, [P("z_{1} = x_{1} − x_{2}")], style="box", size=12)
    d.node("z2", 2.2, 2.05, 1.55, 0.5, [P("z_{2} = 2x_{1} − x_{2}")], style="box", size=12)
    d.node("y", 4.15, 1.6, 1.25, 0.5, [P("y = z_{1} − z_{2}")], style="key", size=12)
    d.edge("x1", "z1").edge("x2", "z2").edge("x1", "z2", side="h").edge("x2", "z1", side="h")
    d.edge("z1", "y").edge("z2", "y")
    d.render(s)
    d.save_drawio(ROOT / "diagrams")
    accent_bar(s, 0.5, 2.85, 1.45)
    L.text(s, 0.75, 2.75, 4.8, 1.6, [
        P("One neuron at a time (intervals)", size=13, bold=True, color=INDIGO),
        P("z_{1} ∈ [−2, 4],  z_{2} ∈ [−3, 6]   ⇒   y ∈ [−8, 7]", size=13, space_before=3),
        P("Keeping the relation (substitution)", size=13, bold=True, color=INDIGO, space_before=8),
        P("y = (x_{1} − x_{2}) − (2x_{1} − x_{2}) = −x_{1}   ⇒   y ∈ [−2, 1]", size=13, space_before=3)])
    # range comparison
    x0, x1_ = 5.95, 9.4
    lo, hi = -8, 7

    def X(v):
        return x0 + (v - lo) / (hi - lo) * (x1_ - x0)
    L.text(s, x0, 1.1, 3.6, 0.3, [P("Range of y")], size=13, bold=True, color=INDIGO)
    for label, a, b, col, yy in [("Independent intervals: [−8, 7]", -8, 7, "B3B7C6", 1.75),
                                 ("Relation kept: [−2, 1]", -2, 1, BLUE, 2.45)]:
        L.text(s, x0, yy - 0.32, 3.6, 0.28, [P(label)], size=11.5)
        L.shape(s, X(a), yy, X(b) - X(a), 0.18, fill=col, kind="rect")
    for v in (-8, -2, 0, 1, 7):
        L.text(s, X(v) - 0.2, 2.72, 0.4, 0.22, [P(str(v).replace("-", "−"))], size=9.5, color=MUTED, align="c")
    L.text(s, x0, 3.1, 3.6, 1.25, [
        P("y = 7 needs z_{1} = 4 (x_{1} = 2) and z_{2} = −3 (x_{1} = −1) at the same time.", size=11.5),
        P("No single input does both: the box contains impossible combinations.", size=11.5, bold=True,
          color=BLUE, space_before=4)])
    note_line(s, 4.5, "Illustrative example adapted from H. Zhang's neural-network verification lecture notes [16]; "
                      "not an experimental result. Exact here because the toy network is linear; across uncertain "
                      "ReLUs, CROWN-style bounds relax and stay conservative.", h=0.6, size=10)
    notes(s, dict(
        time=45, assertion="Independent interval bounds lose relationships between neurons.",
        evidence="A two-input toy network: interval range [−8, 7] versus the true range [−2, 1].",
        say=("Why are intervals not enough? In this small network, bounding each neuron alone gives y between minus 8 and 7. But y is really minus x1, so the true range is minus 2 to 1. The box allows z1 equal to 4 and z2 equal to minus 3 together, and no single input does that. Keeping the relation, as CROWN does, removes those impossible combinations. In our CNN, the boxes could not prove the margins for this reason."),
        remember="Interval boxes may be too loose because they discard dependencies.",
        deeper=("In this linear example substitution is exact. With ReLUs whose sign is not fixed, CROWN replaces "
                "ReLU by linear upper and lower bounds, so it is sound but can still be conservative; it does not "
                "always give the exact range. Example adapted from H. Zhang, ECE598HZ lecture 7."),
        eq=["x1, x2: the two inputs, each in its own interval", "z1, z2: hidden neurons (linear, no ReLU here)",
            "y: the output; [a, b] means every value between a and b",
            "⇒: 'therefore, by interval arithmetic' (top line) or 'by substitution' (bottom line)"]))
    return s


def slide_smt(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "ESBMC checks each C obligation as one SMT query", "Background")
    L.text(s, 0.5, 1.0, 4.6, 0.28, [P("A minimal C obligation (run with ESBMC 7.11)")], size=12, bold=True,
           color=INDIGO)
    code = ["int32_t x = nondet_uchar();          // any byte",
            "__ESBMC_assume(x >= 200);            // assumption",
            "int32_t y = (77 * x + 128) / 256;    // C arithmetic",
            "__ESBMC_assert(y <= 76, \"bound\");    // property"]
    L.shape(s, 0.5, 1.32, 4.75, 1.3, fill="F4F5FB", line="D9DBE8", radius=0.04)
    L.text(s, 0.6, 1.4, 4.6, 1.2, [P(c) for c in code], size=10.5, font=L.MONO, line_spacing=1.05)
    L.text(s, 0.5, 2.72, 4.75, 0.7, [
        P("assert y ≤ 76:  **FAILED**, assignment x = 255", color=BLUE),
        P("assert y ≤ 77:  **VERIFIED** for every x in [200, 255]", color=BLUE, space_before=3)], size=12)
    accent_bar(s, 0.5, 3.55, 0.85)
    L.text(s, 0.75, 3.45, 4.5, 1.1, [
        P("BMC: write the program, with bounded loops, as logical constraints.", size=11.5),
        P("SMT (Z3): decide those constraints over exact bit-vectors.", size=11.5, space_before=2),
        P("ESBMC: the C model checker that does both.", size=11.5, space_before=2)])
    d = Diagram("v8_smt", "How ESBMC decides one obligation")
    d.node("c", 5.6, 1.0, 3.9, 0.48, [P("C harness: assumptions + assertion")], style="box", size=12)
    d.node("bmc", 5.6, 1.75, 3.9, 0.48, [P("ESBMC: unroll, symbolic execution")], style="key", size=12)
    d.node("f", 5.6, 2.5, 3.9, 0.55, [P("Program ∧ Assumptions ∧ ¬Property", font="Cambria", size=13.5,
                                        bold=False)], style="soft", size=13)
    d.node("z3", 5.6, 3.32, 3.9, 0.48, [P("Z3: is this formula satisfiable?")], style="key", size=12)
    d.edge("c", "bmc", side="v").edge("bmc", "f", side="v").edge("f", "z3", side="v")
    d.render(s)
    d.save_drawio(ROOT / "diagrams")
    outs = [("UNSAT", "VERIFIED", BLUE), ("SAT", "FAILED + assignment", INDIGO), ("timeout / memout", "inconclusive", MUTED)]
    for i, (a, b, col) in enumerate(outs):
        x = 5.6 + i * 1.32
        L.text(s, x, 3.95, 1.26, 0.55, [P(a, bold=True, color=col, size=11), P(b, size=10.5)], align="c")
    note_line(s, 4.55, "A FAILED abstract obligation (e.g. an interval-box margin) has an assignment inside the "
                       "abstraction; it is not necessarily an input that breaks the full C inference.", size=10.5,
              h=0.5)
    notes(s, dict(
        time=45, assertion="ESBMC checks each C obligation as one SMT query.",
        evidence="A four-line harness actually run with ESBMC 7.11, and the formula it builds.",
        say=("Each check is a small C program: assumptions restrict the inputs, the code does the integer arithmetic, and the assertion is the property. ESBMC asks Z3 whether the program, the assumptions and the negated property can all hold. UNSAT means VERIFIED for every allowed input. SAT gives a violating assignment: here x equals 255. A timeout gives no answer. And a FAILED check on an abstraction is not an input that breaks the real network."),
        remember="UNSAT means VERIFIED; SAT gives an assignment for that obligation; timeout is no answer.",
        deeper=("BMC is the technique, SMT the solving framework, ESBMC the C model checker, Z3 the SMT solver in "
                "the reported runs (profile paper-z3). Files: data/esbmc_demo/demo_assume.c and demo_assume77.c. "
                "Loops are fully unwound in our harnesses, so the bound is not a limitation there."),
        eq=["Program: the constraints that describe the C code after unrolling",
            "Assumptions: the __ESBMC_assume conditions (the allowed inputs)",
            "Property: the __ESBMC_assert condition; ¬Property is its negation",
            "∧: logical AND. Satisfiable means some input meets all three, i.e. violates the property"]))
    return s


def slide_pipeline(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "CROWN-style analysis proposes relational bounds that ESBMC checks against the C arithmetic",
              "Background", size=18, two_lines=True)
    accent_bar(s, 0.5, 1.25, 3.05)
    L.text(s, 0.75, 1.15, 4.7, 3.3, [
        P("CROWN-style analysis (untrusted)", size=13.5, bold=True, color=INDIGO),
        P("Our exact-integer variant of CROWN back-substitution [8] proposes bounds and relations between "
          "neurons. It is Python code, not the original library, and it is not trusted.", size=11.5),
        P("Generated C obligations, checked by ESBMC", size=13.5, bold=True, color=BLUE, space_before=7),
        P("Each proposed step becomes a small C harness in the deployed integer arithmetic; a fact is used only "
          "after ESBMC returns VERIFIED.", size=11.5),
        P("Composition and binding (trusted)", size=13.5, bold=True, color=MUTED, space_before=7),
        P("Python links the verified facts across layers and to the stored weights.", size=11.5)])
    d = Diagram("v8_pipeline", "CROWN-style candidates, ESBMC checks, trusted composition")
    steps = [("in", "Input region B_{1}(x)", "soft"), ("crown", "CROWN-style relational analysis", "finder"),
             ("obl", "Generated C proof obligations", "key"), ("esbmc", "ESBMC + Z3", "key"),
             ("ver", "Verified local facts", "key"), ("comp", "Composition and binding", "trusted"),
             ("out", "Local certificate, or inconclusive", "soft")]
    y = 1.12
    for nid, label, st in steps:
        d.node(nid, 5.85, y, 3.65, 0.4, [P(label, bold=nid in ("esbmc", "out"))], style=st, size=11.5)
        y += 0.5
    for a, b in zip(steps, steps[1:]):
        d.edge(a[0], b[0], side="v")
    d.render(s)
    d.save_drawio(ROOT / "diagrams")
    note_line(s, 4.62, "dashed: untrusted candidates · blue: checked by ESBMC · grey: trusted Python", x=5.85, w=3.7,
              size=9.5, h=0.3)
    note_line(s, 4.55, "The result is a certificate for one region of the C source, not for the binary or the "
                       "vehicle.", x=0.75, w=4.8, size=10.5, color=TEXT)
    notes(s, dict(
        time=45, assertion="CROWN-style analysis proposes relational bounds that ESBMC checks against the C arithmetic.",
        evidence="The pipeline from the input region to a local certificate, with untrusted, checked and trusted steps.",
        say=("We combine the two. Our integer version of CROWN proposes bounds and relations. We do not trust it: it is Python, and CROWN reasons over real numbers, not our rounding and clamps. Each proposed step becomes a small C harness that ESBMC checks with the real integer arithmetic, and only verified facts are used. Python then composes them and binds them to the weights; that step is trusted. The result is a local certificate, or no conclusion."),
        remember="CROWN proposes, ESBMC checks, and Python composes.",
        deeper=("CROWN (Zhang et al., NeurIPS 2018) propagates linear lower and upper bounds backwards with ReLU "
                "relaxations. Ours writes every coefficient, relaxation constant and rounding residual as an integer "
                "into a certificate (crown_chain_v2). CROWN itself never checks the C; ESBMC never checks the whole "
                "CNN in one query."),
        eq=["B_1(x): the local region, all byte images within one level of x per channel (ε = 1)"]))
    return s


def slide_rq2(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Compositional checking reached the full CNN at substantial verification cost",
              "Results: certification and cost", size=18, two_lines=True)
    accent_bar(s, 0.5, 1.25, 2.9)
    L.text(s, 0.75, 1.15, 4.1, 3.3, [
        P("Direct ESBMC on one C query", size=14, bold=True, color=INDIGO),
        P("compact int16 C · validation image · interval property", size=10.5, color=MUTED),
        P("24 of 14,123", size=26, bold=True, color=BLUE, space_before=8),
        P("layer-0 outputs verified, with 12 free input bytes", size=12),
        P("48 outputs: out of memory (≈ 5 GB)", size=12, bullet=True, space_before=8),
        P("Whole network, concrete input: timeout at 600 s", size=12, bullet=True, space_before=2)])
    L.text(s, 5.15, 1.15, 4.4, 0.6, [
        P("Composed proof per certified test image", size=14, bold=True, color=INDIGO),
        P("int64 reference C · robustness property", size=10.5, color=MUTED)])
    L.bar_chart(s, 5.05, 1.75, 4.5, 2.05, ["04083", "06267"], [("Summed ESBMC time (h)", [20.5, 11.8])],
                [BLUE], number_format='0.0" h"', axis_max=24, major_unit=8, gap=70,
                title="Chain stage: ESBMC time summed over calls (h)", size=10, horizontal=True)
    L.text(s, 5.15, 3.82, 4.4, 0.6, [
        P("48,871 and 50,851 chain calls; box stage 689 calls, 2,002 s (06267); 4.1 / 8.4 GiB aggregate RSS.",
          size=11)])
    note_line(s, 4.55, "Summed over calls: not wall-clock or CPU time. Per-call limit 60 s, 4 GiB. The two columns "
                       "use different C files, images and properties, so this is not a controlled comparison. Full "
                       "table in backup.", size=10, h=0.55)
    notes(s, dict(
        time=50, assertion="Compositional checking reached the full CNN at substantial verification cost.",
        evidence="Left: where one direct ESBMC query stopped. Right: summed chain-stage time per certified image.",
        say=("On the left, ESBMC run directly on one C file, with a simpler interval property: it verified 24 first-layer outputs and ran out of memory beyond that. On the right, the composed proof for the two certified images: about 50 thousand checks and 12 to 20 hours of ESBMC time, summed over calls, not wall-clock. The two sides use different files, images and properties, so this shows where each approach stopped, not a race."),
        remember="About 50 thousand checks and 12 to 20 summed hours per certified image.",
        deeper=("Wall-clock on validation images was about 3–5 h of checking at 4 jobs. 04083 partly ran at 12 jobs, "
                "hence more time and 8.4 GiB aggregate RSS. Cost was 177–188 µs per exported multiply term above "
                "≈4k terms; layer 2 took 56–58% of chain time. Full Table IV: backup.")))
    return s


def slide_glossary(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Backup: mathematical notation", None)
    rows = [["Symbol", "Meaning in this talk"],
            ["B_{ε}(x)", "Local region: byte images whose channels differ from x by at most ε (here ε = 1)"],
            ["Q_{in}", "Input encoder: byte b → Q7.8 code b, which represents b/256"],
            ["Q7.8 = ⟨16, 7, 8⟩", "16-bit signed code n representing n·2^{−8}, range [−128, 128 − 2^{−8}]"],
            ["g_{c}, g_{k}", "Logits of the C program for the true class c and a competitor k"],
            ["g_{c} − g_{k} ≥ 1", "Strict margin in integer units (the property needs g_{c} > g_{k} for every k ≠ c)"],
            ["A_{l}, G_{l}", "Admissible input region and proved output region of layer l"],
            ["f_{l}^{C}", "The C computation of layer l (deployed integer arithmetic)"],
            ["Relational bound", "Linear lower or upper bound of a neuron or margin in terms of an earlier layer"],
            ["Program ∧ Assumptions ∧ ¬Property", "Formula ESBMC sends to Z3; unsatisfiable means VERIFIED"]]
    L.table(s, 0.45, 1.0, 9.1, rows, [2.7, 6.4], row_h=0.37, size=11.5, bold_cols=(0,))
    notes(s, dict(
        assertion="Backup: one place for all the notation used on the slides.",
        say="Use this slide if someone asks what a symbol means.",
        eq=["All symbols are explained in the table itself."]))
    return s


# ==================================================================== main
def main():
    prs = Presentation(str(SRC))
    S = list(prs.slides)
    tpl = S[2]                                 # v7 slide 3: header symbol + footer to copy
    title, agenda, intro, problem, formal, roles, contrib, workflow, semantics, stages, trust, setup, rq1, rq2_tab, \
        board, asm, limits, concl, refs, ack, thanks = S[:21]
    backups_v7 = S[21:]                        # 22..35 in v7

    # ---- agenda (keep user formatting, new items)
    box = next(sh for sh in agenda.shapes if sh.has_text_frame and sh.text_frame.text.startswith("1."))
    tf = box.text_frame
    first_r = tf.paragraphs[0].runs[0]._r
    rpr = copy.deepcopy(first_r.find("{http://schemas.openxmlformats.org/drawingml/2006/main}rPr"))
    ppr = tf.paragraphs[0]._p.find("{http://schemas.openxmlformats.org/drawingml/2006/main}pPr")
    items = ["1. Motivation and automotive context", "2. Local robustness and verification background",
             "3. CROWN, SMT/BMC and ESBMC", "4. PreQ-BMC verification workflow", "5. Experimental setup",
             "6. Certification and verification cost", "7. On-target evaluation",
             "8. Limitations, conclusions and future work"]
    box.width = Inches(6.8)
    txBody = tf._txBody
    for p in txBody.findall("{http://schemas.openxmlformats.org/drawingml/2006/main}p"):
        txBody.remove(p)
    A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    for it in items:
        p = etree.SubElement(txBody, A + "p")
        if ppr is not None:
            p.append(copy.deepcopy(ppr))
        r = etree.SubElement(p, A + "r")
        if rpr is not None:
            r.append(copy.deepcopy(rpr))
        etree.SubElement(r, A + "t").text = it
    notes(agenda, dict(
        time=15, assertion="The talk follows one argument: from the numerical gap to what we could prove and measure.",
        say=("I will first show why the arithmetic of the deployed code matters, then give a short background on "
             "the verification tools, describe our workflow, and report certification, cost and on-target results. "
             "I will finish with the limits of what we proved.")))

    # ---- retitle and re-note existing main slides
    set_title(intro, "Perception networks run as quantized code on vehicle hardware", "Motivation")
    notes(intro, dict(
        time=30, assertion="Perception networks run as quantized code on vehicle hardware.",
        evidence="A real test image from our study (06267), after resizing to 32 × 32.",
        say=("Traffic-sign recognition is one of the perception tasks in driver assistance. On embedded hardware "
             "these networks are often quantized, so the model is smaller and uses integer arithmetic. But a "
             "classifier can change its answer when the input changes a little. This image is from our test set; "
             "it is one of the two regions we certified."),
        remember="The question is about the code that runs on the car's computer.",
        deeper="Class 40 (roundabout mandatory); resized with the same centre-aligned nearest-neighbour map as the C encoder."))
    set_title(problem, "A margin that holds for the real-valued model can vanish in fixed-point C", "Motivation")
    notes(problem, dict(
        time=50, assertion="A margin that holds for the real-valued model can vanish in fixed-point C.",
        evidence="Two weights that differ in the real model become the same Q7.8 integer.",
        say=("A small example, not experimental data. With real weights 0.3010 and 0.2995, class c wins by a small "
             "margin. In Q7.8 we multiply by 256 and round: both become 77. The two scores are now equal, and our "
             "property needs a strict win, so it fails. The deployed C adds more effects: rescaling after every "
             "layer, the rounding mode, a 16-bit clamp and a finite accumulator. So the guarantee we want is about "
             "the C code that runs."),
        remember="A guarantee must be about the code that runs.",
        deeper=("0.3010 × 256 = 77.056 → 77 and 0.2995 × 256 = 76.672 → 77 (round half away from zero). A "
                "model-level quantized verifier would also see this tie; it may idealize rounding, clamp or "
                "accumulator width."),
        eq=["w_c, w_k: weights of the true class c and a competitor k for the same input",
            "a: the shared input activation (1.0, i.e. Q7.8 code 256)",
            "z_c − z_k: margin of the real-valued model; g_c − g_k: margin of the fixed-point C program",
            "Q7.8: 16-bit fixed point with 8 fractional bits; a value v is stored as round(256·v)",
            "→: 'is stored as'"]))
    set_title(formal, "A proof must cover every input in the region, not a sample of it", "Background")
    notes(formal, dict(
        time=40, assertion="A proof must cover every input in the region, not a sample of it.",
        evidence="The same test image and its region: every channel may move by one level, up to 3^3072 images.",
        say=("Testing runs chosen inputs; that is good evidence, but only for those inputs. Formal verification asks "
             "whether a property holds for every input in a domain. Our domain is this crop, where every colour "
             "value may change by one level, all at once: up to 3 to the 3,072 images. The property is that the "
             "true class keeps a strictly higher score than all 42 others. A proof covers that whole region, and "
             "only that region."),
        remember="A proof covers every input in one small region, not every traffic sign.",
        deeper="Channels at 0 or 255 have two admissible values, so 3^3072 is an upper bound. ε = 1 byte is 1/256 after normalization.",
        eq=["B_1(x): all byte images whose channels differ from image x by at most 1",
            "x′: any image in that region", "g_c(x′), g_k(x′): scores (logits) of the C program for the true class c and a class k",
            "k ≠ c: every other class (42 competitors)"]))

    set_title(contrib, "Our contribution: check candidate bounds against the generated C, then measure the cost",
              "Contribution", size=18, two_lines=False)
    title_shape(contrib).text_frame.paragraphs[0].runs[0].font.size = Pt(17)
    notes(contrib, dict(
        time=35, assertion="Our contribution is the integration: candidates checked against the C, with an explicit criterion and a measured cost.",
        evidence="Three contributions on the left; reused tools and closest related work on the right.",
        say=("We did not invent CROWN, model checking or fixed-point formats. Our contribution is to check CROWN-"
             "style candidates against the generated fixed-point C, to state the certification criterion and what "
             "it trusts, and to evaluate it on 80 pre-registered test regions and on an Android Automotive board."),
        remember="The contribution is the integration and its measured cost, not a new algorithm.",
        deeper=("QNNVerifier checks C code as one SMT query; CEG4N and Quadapter synthesize quantization formats; we "
                "fix Q7.8 before verification. None of these tools was run here (qualitative comparison, backup).")))
    set_title(workflow, "Proofs cover the C source; the board run gives measurements", "PreQ-BMC workflow")
    notes(workflow, dict(
        time=40, assertion="Proofs cover the C source; the board run gives measurements.",
        evidence="Fig. 1 of the paper: one C file feeds off-line verification and on-target execution.",
        say=("This is our workflow, Figure 1 of the paper. One C file, identified by its hash, feeds two paths. On "
             "the left, ESBMC checks the generated harnesses off-line: that gives the formal result. On the right, "
             "the same source is compiled and run on the VIM3 under Android Automotive: that gives latency, memory "
             "and output parity. The board path measures; it does not prove the binary or the operating system."),
        remember="Left path proves things about the C source; right path measures the binary.",
        deeper="The compact int16 build is a separate file with the same arithmetic; it is measured, not certified."))
    set_title(stages, "Boxes could not prove the 42 margins; relational chains did", "PreQ-BMC workflow")
    notes(stages, dict(
        time=55, assertion="Boxes could not prove the 42 margins; relational chains did.",
        evidence="Per certified image: 589/589 box blocks verified, 42 box margins failed, all 42 chain margins verified.",
        say=("This is the background example inside our network. First, interval boxes for every neuron: ESBMC verified all 589 blocks, but with boxes alone all 42 margin checks failed. That says the abstraction is too loose, not that the network is wrong. Second, CROWN-style chains relate each margin to earlier layers; about 50 thousand C harnesses check them, and all 42 margins were verified. That is the method; next, what it may claim, and then the results."),
        remember="A failed box margin is the abstraction failing, not the network.",
        deeper=("Per certified image the box stage had 84 FAILED obligations (42 margins + 42 abstract witnesses), "
                "marked required_for_certificate = false. A concrete counterexample would be a byte image in the "
                "region that the C program misclassifies; none was produced, and none was searched for."),
        eq=["Q_in(B_ε(x)) ⊆ A_1: the encoded input region fits the first layer's assumption",
            "∀a ∈ A_l: f_l^C(a) ∈ G_l: the C code of layer l maps every allowed input into its proved output region",
            "G_l ⊆ A_{l+1}: each layer's guarantee implies the next layer's assumption",
            "G_L ⊆ {z : z_c > z_k}: every reachable output vector z keeps the true class c strictly ahead",
            "L: the last layer; l: a layer index"]))
    set_title(trust, "ESBMC proves local obligations; composition is trusted", "PreQ-BMC workflow")
    notes(trust, dict(
        time=40, assertion="ESBMC proves local obligations; composition and binding are trusted.",
        evidence="Three columns: proved by ESBMC, trusted Python and tools, outside the guarantee.",
        say=("This is the honest boundary. ESBMC proves each obligation: box arithmetic, chain steps, rounding and "
             "clamp lemmas, and the margin closure. A Python checker composes them and binds them to the weights in "
             "the C file; ESBMC only spot-checks that binding. After submission we found that zero-product columns "
             "had not been asserted; we checked them separately, and they passed. The compiler, the board, Android "
             "Automotive and the int16 build are outside the guarantee."),
        remember="The network-level claim is conditional on a trusted Python composition.",
        deeper="Post-submission supplement: 241 (06267) + 264 (04083) harnesses, all VERIFIED; status 'accepted with supplement'."))
    set_title(setup, "80 GTSRB test regions were fixed before any verification run", "Experimental setup")
    notes(setup, dict(
        time=35, assertion="80 GTSRB test regions were fixed before any verification run.",
        evidence="Model and data, protocol, verification host and board.",
        say=("We used GTSRB, with training and validation split by sign track and the official test set kept apart. "
             "The C code reaches 91.35 percent test accuracy. Before any verification on test data, we fixed 80 "
             "test images, the radius, the source hashes, the limits and the outcome rules in a versioned protocol."),
        remember="The 80 regions and the rules were fixed before any run.",
        deeper="The protocol draft had n = 100; it was cut to the first 80 of the same seeded draw before any test run (budget)."))
    set_title(rq1, "1/80 regions certified in the primary run, 2/80 after the rerun", "Results: certification and cost")
    notes(rq1, dict(
        time=60, assertion="1/80 regions certified in the primary run, 2/80 after the rerun.",
        evidence="Stacked bars for both runs with the full denominator of 80.",
        say=("All 80 regions stay in the denominator. In the pre-registered primary run, one region was certified. "
             "Sixteen checks had been stopped by the host memory guard, so we resumed them with the same "
             "certificates and limits, but fewer parallel jobs; one more completed. Eight images are already wrong "
             "at the centre. For 54 the finder could not bound the margin above zero, and 16 stopped again on "
             "memory. Those 70 are unresolved: not robust, not non-robust, just undecided."),
        remember="1 of 80 primary, 2 of 80 after the rerun; 70 unresolved, not non-robust.",
        deeper=("Wilson 95% CIs: 1.25% [0.2, 6.7] and 2.5% [0.7, 8.7]. Among the 72 correctly classified: 1/72 and "
                "2/72. Finder ceiling 18/80 = 22.5%. No concrete counterexample was produced; no falsification "
                "search was run.")))
    set_title(board, "The certified int64 build was 1.44× slower than float32",
              "Results: on-target evaluation")
    notes(board, dict(
        time=55, assertion="The certificate-linked int64 build was 1.44 times slower than float32 on the Cortex-A73.",
        evidence="Fig. 2 of the paper: accuracy, latency (median, p95) and peak RSS for three builds.",
        say=("Three builds: float32, the int64 file linked to the certificates, and a compact int16 file with the "
             "same arithmetic. Accuracy is almost the same, nine images apart; note the axis starts at 89.5. Both "
             "integer builds gave exactly the host scores on all 7,830 images. But they were slower: 31.7 and 27.9 "
             "milliseconds against 22.0 for float32. Only the compact build used less memory than float32."),
        remember="Bit-exact on the board, but 1.44 times slower than float32 for the certified file.",
        deeper=("Single pass, encode + forward, one thread with affinity to CPUs 2–5. Three passes give 1.44× and "
                "1.26×. Output parity is measured, not a proof of binary equivalence.")))
    set_title(asm, "No inspected loop uses NEON; the integer loops are longer", "Results: on-target evaluation")
    notes(asm, dict(
        time=30, assertion="No inspected loop uses NEON; the integer loops are longer.",
        evidence="objdump excerpts of the board binaries: 6 scalar instructions per weight for float32, 10 for int16.",
        say=("We looked at the machine code. No inspected loop uses NEON, not even float32. Our integer loop has ten "
             "scalar instructions per weight against six, because the C accumulates in 128 bits. On x86 the int16 "
             "build was faster than float32. So this is a likely reason on the A73, but we measured whole "
             "inferences, not cycles."),
        remember="The longer 128-bit loop is a plausible contributor, not a measured cause.",
        deeper="The static envelope (< 2^35) would allow a 64-bit accumulator (smaddl); that would be a new file with its own certificate."))
    set_title(limits, "The guarantee is local, conditional on trusted steps, and costly", "Limitations")
    notes(limits, dict(
        time=35, assertion="The guarantee is local, conditional on trusted steps, and costly.",
        evidence="Three limits on the left; what is not established on the right.",
        say=("Three limits matter most. Bound precision: 54 test regions stopped at the relaxation. Cost: about 50 "
             "thousand checks and 12 to 20 summed hours per certified image, and 16 regions aborted on memory. "
             "Scope: one network, one radius, resized crops, and a claim that depends on trusted composition. On "
             "the right is what we do not claim, including the binary, AAOS, functional safety and timing."),
        remember="Local, conditional and costly: one network, one radius, one board.",
        deeper="The loose-intermediate-bound diagnosis comes from two validation images; it is not shown for all 54 test cases."))
    old = concl.notes_slide.notes_text_frame.text
    body = re.sub(r"^\[\d+ s\] Goal:.*?(?=\d\.|$)", "", old, count=1, flags=re.S).strip()
    notes(concl, dict(
        time=40, assertion="Whole-network proofs of the deployed C are possible today, but bounds and cost limit them.",
        say=("To conclude. By composing ESBMC-checked obligations we certified the complete deployed C for one test "
             "region, and two after the rerun; a direct ESBMC query stopped at 24 first-layer outputs. Bound "
             "precision and memory left 70 regions unresolved. On the board, both integer builds matched the host "
             "exactly, but the certified code was slower than float32."),
        remember="Relational bounds and bit-precise checking complement each other; precision and cost are the limits.",
        deeper=("Future work (presenter's notes from v7): " + body) if body else None))
    set_title(concl, "Conclusions and future work", "Conclusions")
    notes(title, dict(time=20, assertion="We verify the C code that runs, not only the trained model.",
                       say=("Good morning. I am presenting work done at the Sidia Institute in Manaus. We took a "
                            "traffic-sign classifier, generated fixed-point C code for it, and asked: can we prove a "
                            "robustness property for that exact C code, and what does it cost?")))
    notes(thanks, dict(time=10, assertion="Thank the audience.", say="Thank you. I am happy to take questions.",
                       deeper="Backup map: see QA_PREPARATION_SSV_V8.md."))
    for s in (refs, ack):
        s._v8 = dict(time=0, assertion=title_shape(s).text_frame.text if title_shape(s) else "",
                     say=s.notes_slide.notes_text_frame.text if s.has_notes_slide else "")

    # ---- slides moved to backup
    set_title(roles, "Backup: roles of CROWN, BMC, SMT and ESBMC", None, size=19)
    set_title(semantics, "Backup: what the C program computes, and the property", None, size=19)
    set_title(rq2_tab, "Backup: verification cost in detail (paper Table IV)", None, size=19)
    for s, a in ((roles, "Backup: one-line role of each tool."),
                 (semantics, "Backup: neuron arithmetic and the formal property."),
                 (rq2_tab, "Backup: full cost table with both experiments.")):
        prev = s.notes_slide.notes_text_frame.text
        prev = re.sub(r"^\[\d+ s\] ", "", prev)
        L.set_notes(s, prev)
        s._v8 = dict(time=0, assertion=a, say=prev)
    prev = semantics.notes_slide.notes_text_frame.text
    L.set_notes(semantics, prev + "\n\n" + EQ_HDR + "\n- B_ε(x): byte images within ε of x per channel (ε = 1)\n"
                "- Q_in(x′): the encoded input (byte b → code b)\n- g_c, g_k: C-program logits for true class c and "
                "competitor k\n- ‖x′ − x‖_∞: the largest change over all channels")

    # ---- new slides
    s_int = slide_intervals(prs, tpl)
    s_smt = slide_smt(prs, tpl)
    s_pipe = slide_pipeline(prs, tpl)
    s_rq2 = slide_rq2(prs, tpl)
    s_glo = slide_glossary(prs, tpl)

    # equation notes on existing backups with math
    for s in backups_v7:
        t = title_shape(s).text_frame.text if title_shape(s) else ""
        add = None
        if t.startswith("Backup: Intervals forget"):
            set_title(s, "Backup: interval vs. linear bounds, full worked example", None, size=19)
            add = ["x1 ∈ [−1, 2], x2 ∈ [−2, 1]: input intervals; z1, z2: hidden neurons; y: output",
                   "Linear (CROWN-style) bound: y written as a linear function of the inputs, here y = −x1"]
        elif t.startswith("Backup: Composition"):
            add = ["(3) Q_in(B_ε(x)) ⊆ A_1; (4) ∀a ∈ A_l: f_l^C(a) ∈ G_l; (5) G_l ⊆ A_{l+1}; (6) G_L ⊆ {z : z_c > z_k}",
                   "A_l: assumed input region of layer l; G_l: proved output region; f_l^C: the C code of layer l"]
        elif t.startswith("Backup: Interval-analysis flags"):
            add = ["Σ|w|·|a|: sum over a neuron's terms of |weight| × |input|, the overflow envelope",
                   "2^35 ≈ 3.4 × 10^10; 2^127: the largest signed __int128 value (approximately)"]
        if add:
            prev = s.notes_slide.notes_text_frame.text
            L.set_notes(s, prev + "\n\n" + EQ_HDR + "\n" + "\n".join(f"- {x}" for x in add))
        if not hasattr(s, "_v8"):
            s._v8 = dict(time=0, assertion=t, say=s.notes_slide.notes_text_frame.text)

    # ---- order
    main_order = [title, agenda, intro, problem, formal, s_int, s_smt, s_pipe, contrib, workflow, stages, trust,
                  setup, rq1, s_rq2, board, asm, limits, concl, refs, ack, thanks]
    backup_order = [s_glo] + [b for b in backups_v7 if title_shape(b) and title_shape(b).text_frame.text.startswith(
        ("Backup: How ESBMC", "Backup: interval vs."))] + [roles, semantics, rq2_tab] + \
        [b for b in backups_v7 if not title_shape(b).text_frame.text.startswith(("Backup: How ESBMC",
                                                                                   "Backup: interval vs."))]
    order = main_order + backup_order
    assert len(order) == len(prs.slides) and len({id(s) for s in order}) == len(order)
    lst = prs.slides._sldIdLst
    by_part = {sid.rId: sid for sid in lst}
    ids = [next(sid for sid in lst if prs.part.related_part(sid.rId) is s.part) for s in order]
    for sid in list(lst):
        lst.remove(sid)
    for sid in ids:
        lst.append(sid)

    # ---- page numbers
    for i, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            if sh.has_text_frame and sh.top / E > 5.0 and sh.text_frame.text.strip().isdigit():
                r = sh.text_frame.paragraphs[0].runs
                r[0].text = str(i)
                for extra in r[1:]:
                    extra.text = ""

    # ---- sections
    sections = [("Title", main_order[:1]), ("Motivation", main_order[1:4]), ("Background", main_order[4:8]),
                ("Contribution and method", main_order[8:12]), ("Evaluation", main_order[12:17]),
                ("Conclusions", main_order[17:19]), ("Closing", main_order[19:22]), ("Backup", backup_order)]
    L.add_sections(prs, sections)

    # ---- metadata and layout name
    cp = prs.core_properties
    cp.subject = "SBESC 2026 SSV presentation (v8, assertion-evidence)"
    cp.keywords = "SBESC 2026; SSV 2026; PreQ-BMC; ESBMC; CROWN; fixed-point CNN; Android Automotive"
    cp.last_modified_by = ""
    for lay in prs.slide_layouts:
        cs = lay._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}cSld")
        if cs is not None and cs.get("name", None) == "":
            cs.set("name", "Agenda")

    prs.save(str(OUT))
    write_notes_md(prs, len(main_order))
    print("wrote", OUT.name, len(prs.slides), "slides")


def write_notes_md(prs, n_main):
    rows, out, total, words = [], [], 0, 0
    for i, s in enumerate(prs.slides, 1):
        d = getattr(s, "_v8", None)
        txt = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        t = title_shape(s).text_frame.text if title_shape(s) else ("Title" if i == 1 else next((sh.text_frame.text.split("\n")[0] for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), ""))
        if i <= n_main:
            tm = d.get("time", 0) if d else 0
            w = len(d["say"].split()) if d and tm else 0
            total += tm
            words += w
            rows.append(f"| {i} | {t} | {tm} | {total // 60}:{total % 60:02d} | {w} |")
        out += [f"## {i}. {t}", "", txt, ""]
        if i == n_main:
            out += ["---", "", "# Backup slides (not timed)", ""]
    head = ["# Speaker notes — SBESC 2026 SSV talk (v8, assertion–evidence)", "",
            f"Main talk: slides 1–{n_main}; planned {total // 60} min {total % 60:02d} s; about {words} spoken words "
            f"(≈ {words / max(total, 1) * 60:.0f} words per planned minute). References and acknowledgment are shown, "
            "not read. The same text is in each slide's PowerPoint notes.", "",
            "| # | Slide | Time (s) | Cumulative | Words |", "|---|---|---:|---:|---:|"] + rows + [""]
    NOTES_MD.write_text("\n".join(head + out), encoding="utf-8")
    print(f"planned {total} s, {words} words")


if __name__ == "__main__":
    main()

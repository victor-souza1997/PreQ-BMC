"""LADC v9 = v7 + redrawn slides 13 and 14 (build_v8) + redrawn slide 21. v7 and v8 are read, never written."""
from pptx import Presentation
from pptx.util import Inches, Pt

import ladc_lib as L
from build_v8 import ROOT, SRC, rm, set_run, tx, math, notes, slide13, slide14

OUT = ROOT / "LADC2026_PreQ-BMC_UFAM_v9.pptx"


def dot(s, cx, cy, d, fill):
    return L.shape(s, cx - d / 2, cy - d / 2, d, d, fill, None, kind="oval")


def lattice(s, x0, y0, nx, ny, step, d, fill):
    for i in range(nx):
        for j in range(ny):
            dot(s, x0 + i * step, y0 + j * step, d, fill)


def lead(s, y, head, rest, ink):
    box = tx(s, 0.55, y, 8.90, 0.46, f"**{head}**{rest}", 13, L.TEXT)
    box.text_frame.paragraphs[0].runs[0].font.color.rgb = L.rgb(ink)
    return box


# ---------------------------------------------------------------- slide 21
def slide21(s):
    shapes = list(s.shapes)
    title, rule, source, number, label, formula, left, right, bottom = shapes
    for sh in (left, right, bottom):
        rm(sh)
    set_run(source, "Conceptual illustration, not experimental data · LADC §5.3 and conclusions · input-coverage audit")

    tx(s, 0.55, 0.86, 8.90, 0.22, "Conceptual illustration, not experimental data", 11, L.GREY, align="r")

    top, side = 1.45, 1.25                    # common frame for the three elements
    mid = top + side / 2
    # 1. continuous real-valued region
    x1 = 0.75
    L.shape(s, x1, top, side, side, L.CARD, L.BLUE, line_w=1.75, kind="rect")
    dot(s, x1 + side / 2, mid, 0.12, L.INDIGO)
    math(s, x1 + side / 2 - 0.30, mid + 0.06, 0.60, 0.30, "x_{0}", 16)
    tx(s, x1 - 0.25, 1.14, side + 0.50, 0.30, "Real input region", 14, L.INDIGO, True, "c")
    math(s, x1 - 0.25, top + side + 0.06, side + 0.50, 0.36, "B_{ε}(x_{0})", 18)

    # encoder arrow
    L.arrow(s, x1 + side + 0.12, mid, 3.55, mid, L.INDIGO, 2.0)
    tx(s, x1 + side + 0.05, mid - 0.58, 1.20, 0.50, ["Input", "encoder q"], 12.5, L.INDIGO, True, "c")

    # 2. discrete encoded points (no enclosing box: nothing is claimed about their extent)
    x2, step = 3.85, 0.29
    lattice(s, x2 + 0.15, top + 0.19, 4, 4, step, 0.11, L.INDIGO)
    tx(s, x2 - 0.30, 1.14, 1.75, 0.30, "Encoded inputs", 14, L.INDIGO, True, "c")
    math(s, x2 - 0.30, top + side + 0.06, 1.75, 0.36, "q(B_{ε}(x_{0}))", 18)

    # dashed, open arrow: coverage not established
    L.arrow(s, 5.40, mid, 6.85, mid, L.AMBER, 2.0, dash=True)
    tx(s, 5.30, mid - 0.62, 1.65, 0.56, ["Coverage not", "independently established"], 11.5, L.AMBER, True, "c")
    tx(s, 5.30, mid + 0.08, 1.65, 0.30, "?", 18, L.AMBER, True, "c")

    # 3. assumed integer domain: bounded integer grid
    x3, w3 = 7.05, 2.20
    L.shape(s, x3, top, w3, side, L.WHITE, L.GREEN, line_w=1.75, kind="rect")
    lattice(s, x3 + 0.23, top + 0.19, 7, 4, 0.29, 0.08, L.LIGHT)
    tx(s, x3 - 0.15, 1.14, w3 + 0.30, 0.30, "Assumed integer domain", 14, L.GREEN, True, "c")
    math(s, x3, top + side + 0.06, w3, 0.36, "A_{in}^{[1]}", 18, L.GREEN)

    # preserved coverage obligation (existing shapes, moved and resized)
    label.left, label.top, label.width = Inches(0.55), Inches(3.14), Inches(8.90)
    label.text_frame.paragraphs[0].alignment = L.ALIGN["c"]
    formula.left, formula.top = Inches(0.55), Inches(3.42)
    formula.width, formula.height = Inches(8.90), Inches(0.50)
    formula.text_frame.paragraphs[0].alignment = L.ALIGN["c"]
    for r in formula.text_frame.paragraphs[0].runs:
        r.font.size = Pt(26)

    lead(s, 4.05, "Established:", " C-level robustness over the assumed integer domain, subject to the "
         "documented proof assumptions.", L.GREEN)
    lead(s, 4.58, "Remaining obligation:", " independently establish coverage of all encoded inputs from the "
         "original real-valued region.", L.AMBER)

    notes(s, "18:20–19:05 · 45 s",
          "This is a conceptual picture, not data. On the left is the real input region around x zero. The input "
          "encoder maps it to a set of integer points. On the right is the integer box that the first C harness "
          "assumes, and over that box the C-level robustness result is established, under the stated proof "
          "assumptions. The dashed arrow is the open step: we have not independently shown that every encoded "
          "point lies inside that box. That inclusion, written below, is the remaining obligation.\n\n"
          "It is also the first item of future work on the final slide.",
          "Conceptual illustration · LADC §5.3 and conclusions · input-coverage audit")


def build():
    p = Presentation(SRC)
    slide13(p.slides[12])
    slide14(p.slides[13])
    slide21(p.slides[20])
    p.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()

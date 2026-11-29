"""LADC v8: redraw slides 13 and 14 of v7 only. v7 is read, never written."""
from pathlib import Path

from pptx import Presentation

import ladc_lib as L

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "LADC2026_PreQ-BMC_UFAM_v7.pptx"
OUT = ROOT / "LADC2026_PreQ-BMC_UFAM_v8.pptx"
KEEP = 4  # title, rule, source line, slide number


def rm(sh):
    sh._element.getparent().remove(sh._element)


def set_run(shape, value):
    runs = shape.text_frame.paragraphs[0].runs
    assert len(shape.text_frame.paragraphs) == 1 and len(runs) == 1
    runs[0].text = value


def clear(slide, title, source):
    shapes = list(slide.shapes)
    for sh in shapes[KEEP:]:
        rm(sh)
    set_run(shapes[0], title)
    set_run(shapes[2], source)


def tx(s, x, y, w, h, body, size=14, ink=L.TEXT, bold=False, align="l", font=L.FONT, anchor="m"):
    return L.text(s, x, y, w, h, body if isinstance(body, list) else [body], size=size, color=ink,
                  bold=bold, align=align, anchor=anchor, font=font)


def math(s, x, y, w, h, body, size=20, ink=L.INDIGO, align="c"):
    return tx(s, x, y, w, h, body, size=size, ink=ink, align=align, font=L.MATH)


def node(s, cx, cy, d=0.27, fill=L.WHITE, line=L.INDIGO):
    return L.shape(s, cx - d / 2, cy - d / 2, d, d, fill, line, line_w=1.25, kind="oval")


def notes(slide, timing, speech, source):
    L.set_notes(slide, f"{timing}\n\n{speech}\n\nSource: {source}")


# ---------------------------------------------------------------- slide 13
def slide13(s):
    src = "Zhang et al., Quadapter, FM 2024 [27] · LADC §4.2, Alg. 1"
    clear(s, "Preimage-Guided Quantization", src)

    cols = [1.30, 3.70, 6.10, 8.30]
    ys = {3: [1.72, 2.10, 2.48], 4: [1.53, 1.91, 2.29, 2.67]}
    sizes = [3, 4, 4, 3]

    # regions first (behind edges and nodes)
    L.shape(s, cols[1] - 0.36, 1.30, 0.72, 1.60, L.CARD, L.BLUE, line_w=1.5, dash=True, radius=0.12)
    L.shape(s, cols[3] - 0.36, 1.45, 0.72, 1.30, L.GREEN_TINT, L.GREEN, line_w=1.5, radius=0.12)
    tx(s, cols[1] - 1.20, 0.98, 2.40, 0.30, "Admissible region P^{[l]}", 14, L.BLUE, True, "c")
    tx(s, cols[3] - 1.10, 0.98, 2.20, 0.30, "Safe output region O", 14, L.GREEN, True, "c")

    for a in range(3):
        for y1 in ys[sizes[a]]:
            for y2 in ys[sizes[a + 1]]:
                L.arrow(s, cols[a] + 0.14, y1, cols[a + 1] - 0.14, y2, L.LIGHT, 0.75, head=False)
    for c, n in zip(cols, sizes):
        for y in ys[n]:
            node(s, c, y)

    tx(s, cols[0] - 0.70, 2.93, 1.40, 0.24, "Input", 12, L.GREY, align="c")
    tx(s, cols[1] - 0.70, 2.93, 1.40, 0.24, "Layer l", 12, L.GREY, align="c")
    # bracket over the suffix network f^[l+1:L]
    L.poly(s, [(cols[1] + 0.45, 2.95), (cols[1] + 0.45, 3.03), (cols[3] + 0.40, 3.03), (cols[3] + 0.40, 2.95)],
           L.GREY, 1.0, head=False)
    tx(s, cols[1] + 0.45, 3.05, cols[3] - cols[1] - 0.05, 0.24, "f^{[l+1:L]}: layers l+1 to L", 12, L.GREY,
       align="c")

    # backward (inherited) and forward (PreQ-BMC) passes
    L.arrow(s, 8.75, 3.45, 0.85, 3.45, L.BLUE, 2.25)
    tx(s, 0.55, 3.51, 8.90, 0.26, "Backward preimage computation (MILP)", 14, L.BLUE, True, "c")
    tx(s, 0.55, 3.76, 8.90, 0.24, "Inherited from Quadapter [27]: backward analysis derives admissible "
       "intermediate regions.", 12, L.TEXT, align="c")
    L.arrow(s, 0.85, 4.10, 8.75, 4.10, L.GREEN, 2.25)
    tx(s, 0.55, 4.16, 8.90, 0.26, "Forward quantization and C verification", 14, L.GREEN, True, "c")
    tx(s, 0.55, 4.41, 8.90, 0.24, "Forward synthesis selects candidate formats; PreQ-BMC adds verification of "
       "the generated fixed-point C.", 12, L.TEXT, align="c")

    math(s, 0.55, 4.69, 8.90, 0.36, "P^{[l]} ⊆ (f^{[l+1:L]})^{−1}(O)", 20)

    notes(s, "10:20–11:10 · 50 s",
          "This idea comes from Quadapter. Start from the safe output region O, where the target logit is "
          "strictly above every rival. Working backwards, the MILP analysis derives for each layer l an "
          "admissible region P of l: every value in it is mapped by the remaining layers into O. That is the "
          "containment at the bottom, and it is sufficient, not exact.\n\n"
          "The forward pass, in green, selects a candidate format layer by layer, as in Quadapter. What PreQ-BMC "
          "adds is implementation-level verification: it rounds the region outward to integers, reserves an "
          "implementation-error budget, generates the fixed-point C and asks ESBMC to verify it. The preimage only proposes targets; it is never an "
          "assumption of the final proof.\n\n"
          "The next slide shows how one verified layer hands its guarantee to the next.",
          src)


# ---------------------------------------------------------------- slide 14
def slide14(s):
    src = "LADC Eqs. 6–8, §4.2 · illustrative integer intervals · implementation soundness audit"
    clear(s, "Layer-Wise Contract Verification", src)

    # flow: assumption -> C layer -> guarantee -> next assumption
    labels = [("Layer input assumption", "A_{in}^{[l]}"),
              ("Fixed-point C layer", "computes ẑ^{[l]} (Eq. 5)"),
              ("Verified post-activation guarantee", "G_{act}^{[l]}"),
              ("Next-layer assumption", "A_{in}^{[l+1]}")]
    bw, gap, x0, y0, bh = 1.98, 0.327, 0.55, 0.98, 0.82
    fills = [L.CARD, L.WHITE, L.GREEN_TINT, L.CARD]
    lines = [L.CARD_LINE, L.INDIGO, L.GREEN, L.CARD_LINE]
    for k, (head, sym) in enumerate(labels):
        x = x0 + k * (bw + gap)
        L.shape(s, x, y0, bw, bh, fills[k], lines[k], line_w=1.25, kind="rect")
        tx(s, x + 0.08, y0 + 0.03, bw - 0.16, 0.42, head, 11.5, L.INDIGO, True, "c")
        math(s, x + 0.05, y0 + 0.46, bw - 0.10, 0.32, sym, 15, L.INDIGO)
        if k < 3:
            L.arrow(s, x + bw + 0.03, y0 + bh / 2, x + bw + gap - 0.03, y0 + bh / 2, L.INDIGO, 1.75)

    # who does what
    xe = x0 + 3 * bw + 2 * gap      # right edge of box 3
    L.poly(s, [(x0, 1.86), (x0, 1.93), (xe - 0.04, 1.93), (xe - 0.04, 1.86)], L.GREEN, 1.25, head=False)
    tx(s, x0, 1.96, xe - x0, 0.26, "ESBMC checks the generated C obligation, one query per neuron block",
       12, L.GREEN, True, "c")
    xs = xe + 0.04
    L.poly(s, [(xs, 1.86), (xs, 1.93), (9.45, 1.93), (9.45, 1.86)], L.BLUE, 1.25, head=False)
    tx(s, xs, 1.96, 9.45 - xs, 0.26, "Python links contracts", 12, L.BLUE, True, "c")

    # Eq. 7 and Eq. 8
    L.shape(s, 0.55, 2.30, 4.35, 0.80, L.WHITE, L.CARD_LINE, line_w=1.0, kind="rect")
    tx(s, 0.65, 2.33, 4.15, 0.24, "Layer obligation (Eq. 7)", 11.5, L.GREY, True)
    math(s, 0.65, 2.60, 4.15, 0.42, "∀ â^{[l−1]} ∈ A_{in}^{[l]}:  ẑ^{[l]} ∈ G_{pre}^{[l]}", 18)
    L.shape(s, 5.10, 2.30, 4.35, 0.80, L.WHITE, L.CARD_LINE, line_w=1.0, kind="rect")
    tx(s, 5.20, 2.33, 4.15, 0.24, "Composition condition (Eq. 8),  G_{act}^{[l]} = ρ^{[l]}(G_{pre}^{[l]})",
       11.5, L.GREY, True)
    math(s, 5.20, 2.60, 4.15, 0.42, "G_{act}^{[l]} ⊆ A_{in}^{[l+1]}", 18)

    # tightened propagation (evaluated configuration) + illustrative intervals
    tx(s, 0.55, 3.27, 4.35, 0.26, "Verified bound tightening enabled (replaces Eq. 8)", 12.5, L.INDIGO, True)
    math(s, 0.55, 3.58, 4.35, 0.42, "A_{in}^{[l+1]} = ReLU(G_{pre}^{[l]} ∩ E^{[l]})", 18, L.INDIGO, "l")
    tx(s, 0.55, 4.08, 4.35, 0.92,
       ["The same harness also checks ẑ^{[l]} ∈ E^{[l]}.",
        "Python builds the next box from the checked intervals; ESBMC does not verify this step."],
       12, L.TEXT)

    def xv(v):
        return 6.20 + (v + 3) * 0.29          # −3 → 6.20, 8 → 9.39
    rows = [("G_{pre}^{[l]}", -3, 8, L.BLUE, 3.58), ("E^{[l]}", -1, 5, L.BLUE, 4.05), ("A_{in}^{[l+1]}", 0, 5, L.GREEN, 4.52)]
    for lab, lo, hi, ink, y in rows:
        tx(s, 5.00, y - 0.16, 1.05, 0.32, lab, 14, ink, True, "r", L.MATH)
        L.arrow(s, xv(lo), y, xv(hi), y, ink, 3.0, head=False)
        for v in (lo, hi):
            L.arrow(s, xv(v), y - 0.11, xv(v), y + 0.11, L.INDIGO, 1.5, head=False)
            tx(s, xv(v) - 0.25, y + 0.12, 0.50, 0.22, "−" + str(-v) if v < 0 else str(v), 12, L.GREY, align="c")
    tx(s, 5.10, 3.20, 4.35, 0.22, "One hidden neuron · illustrative integers", 11.5, L.GREY, align="r")

    notes(s, "11:10–12:20 · 70 s",
          "Each hidden layer is a contract. Under the input assumption A in of l, the generated fixed-point C "
          "layer must keep every clamped pre-activation inside G pre: that is Eq. 7, and ESBMC checks it on "
          "the C code, one query per neuron block, never the whole network at once. Applying ReLU gives the "
          "post-activation guarantee G act, and Eq. 8 says it must fit inside the next layer's assumption.\n\n"
          "In our evaluated configuration, verified bound tightening is on. Python also proposes a reachable "
          "enclosure E, and the same harness checks it. For this illustrative neuron the contract is minus "
          "three to eight and E is minus one to five. Python then passes ReLU of the intersection, zero to "
          "five, at the matching scale. That composition step is Python code linking verified contracts; "
          "ESBMC does not verify it.\n\n"
          "Each layer obligation can be split into neuron blocks, which is the next slide.",
          src)


def build():
    p = Presentation(SRC)
    slide13(p.slides[12])
    slide14(p.slides[13])
    p.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()

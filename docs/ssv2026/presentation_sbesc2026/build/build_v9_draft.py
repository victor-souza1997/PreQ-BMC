"""v9 draft (part 1): didactic revision of slides 1-17, built from v8_AE (v8 is never written).

    python build/build_v9_draft.py        # from presentation_sbesc2026/

Adds: adversarial-example motivation, objective/contributions, local-robustness slide with margins,
fixed-point C arithmetic, CROWN relaxation (native XY chart), CROWN backward propagation, refined
SMT/BMC slide, CROWN->ESBMC slide, and 'what ESBMC checks' with code taken from crown_chain_v2.py.
Results (v8 slides 13-19), references, acknowledgment and backups are kept.
"""
from __future__ import annotations

import copy
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_LINE
from pptx.util import Inches, Pt

import deck_lib as L
from deck_lib import BLUE, GREY, INDIGO, LIGHT, TEXT, WHITE, P, Diagram
import build_v8_ae as V8
from build_v8_ae import accent_bar, new_slide, note_line, notes, set_title, title_shape

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "SBESC2026_SSV_PreQ-BMC_v8_AE.pptx"
OUT = ROOT / "SBESC2026_SSV_PreQ-BMC_v9_draft.pptx"
NOTES_MD = ROOT / "SPEAKER_NOTES_SSV_V9_draft.md"
ASSETS = ROOT / "assets"
MUTED = "5C5C5C"
CODEBG, CODELN = "F4F5FB", "D9DBE8"
E = 914400


def find(prs, prefix):
    for s in prs.slides:
        t = title_shape(s)
        if t is not None and t.text_frame.text.startswith(prefix):
            return s
    raise KeyError(prefix)


def mini_net(s, x, y, w, h, layers=(3, 4, 4, 2), color=INDIGO):
    """Small editable network icon: circles and plain lines."""
    xs = [x + i * (w / (len(layers) - 1)) for i in range(len(layers))]
    pts = []
    d = min(0.16, h / 6)
    for xi, n in zip(xs, layers):
        col = [(xi, y + h * (j + 0.5) / n) for j in range(n)]
        pts.append(col)
    for a, b in zip(pts, pts[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                L.arrow(s, x1, y1, x2, y2, color=LIGHT, width=0.6, head=False)
    for col in pts:
        for (xi, yi) in col:
            L.shape(s, xi - d / 2, yi - d / 2, d, d, fill=WHITE, line=color, line_w=1.0, kind="oval")


def code_panel(s, x, y, w, h, lines, size=9.5, title=None):
    if title:
        L.text(s, x, y - 0.3, w, 0.28, [P(title)], size=11, bold=True, color=INDIGO)
    L.shape(s, x, y, w, h, fill=CODEBG, line=CODELN, radius=0.04)
    paras = []
    for item in lines:
        text, color = (item if isinstance(item, tuple) else (item, TEXT))
        paras.append(P(text, color=color, bold=color != TEXT))
    L.text(s, x + 0.08, y + 0.06, w - 0.12, h - 0.1, paras, size=size, font=L.MONO, line_spacing=1.02)


# ==================================================================== new slides
def s_adversarial(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Small physical changes can make a sign classifier fail", "Motivation")
    L.picture(s, ASSETS / "gtsrb_test_00251_stop.png", 0.55, 1.2, w=1.75, h=1.75)
    L.text(s, 0.45, 3.0, 1.95, 0.5, [P("Stop sign"), P("(GTSRB test image 00251)", size=9.5, color=MUTED)],
           size=11.5, align="c")
    L.arrow(s, 2.42, 2.08, 2.85, 2.08, color=GREY, width=1.75)
    L.picture(s, ASSETS / "eykholt2018_fig1_right_stickers.png", 2.95, 1.2, w=1.7, h=1.77)
    L.text(s, 2.75, 3.0, 2.1, 0.5, [P("Stop sign with stickers"), P("Eykholt et al. [17], Fig. 1", size=9.5,
                                                                    color=MUTED)], size=11.5, align="c")
    L.arrow(s, 4.75, 2.08, 5.15, 2.08, color=GREY, width=1.75)
    mini_net(s, 5.3, 1.45, 1.5, 1.25)
    L.text(s, 5.15, 3.0, 1.85, 0.5, [P("Road-sign classifier"), P("(LISA-CNN)", size=9.5, color=MUTED)],
           size=11.5, align="c")
    L.arrow(s, 6.95, 2.08, 7.35, 2.08, color=GREY, width=1.75)
    L.text(s, 7.4, 1.6, 2.2, 1.0, [P("“Speed Limit 45”", size=17, bold=True, color=BLUE),
                                   P("targeted attack: 100% of lab images (Eykholt et al., Table 1)", size=10.5,
                                     color=MUTED, space_before=4)])
    accent_bar(s, 0.5, 3.75, 0.95)
    L.text(s, 0.75, 3.65, 8.8, 1.2, [
        P("A motivational example from the literature, not one of our experiments.", bullet=True),
        P("Our study checks bounded byte-level changes of the resized 32 × 32 crop (each channel ±1); "
          "it does not test stickers or other physical attacks.", bullet=True, space_before=3)], size=12.5)
    note_line(s, 4.88, "[17] K. Eykholt et al., Robust Physical-World Attacks on Deep Learning Visual Classification, "
                       "CVPR 2018. Image reproduced from Fig. 1 for academic illustration.", size=9, h=0.3)
    notes(s, dict(
        time=30, assertion="Small physical changes can make a sign classifier fail.",
        evidence="Eykholt et al. (CVPR 2018): black and white stickers made a road-sign classifier read a Stop sign "
                 "as Speed Limit 45.",
        say=("Why do we care? This is a well-known result from the literature. With a few black and white stickers "
             "on a real Stop sign, a road-sign classifier read it as Speed Limit 45, in all of their lab images. "
             "This is not our experiment, and we do not test stickers. It shows that a network can be right on the "
             "normal image and wrong on a slightly changed one. Our question is smaller and exact: for one image, "
             "does the class stay the same for every small byte change?"),
        remember="Networks can fail on small input changes; we ask a smaller, exact question.",
        deeper=("Eykholt et al., Table 1: 100% targeted-attack success for 'Camouflage Art' against LISA-CNN in the "
                "lab; 84.8% in drive-by tests (abstract). The clean sign shown is a different photo (GTSRB test "
                "image 00251), used only to show a normal Stop sign.")))
    return s


def s_objective(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Research objective and contributions", "Motivation")
    accent_bar(s, 0.5, 1.15, 0.85)
    L.text(s, 0.75, 1.05, 8.8, 1.0, [
        P("Objective", size=14, bold=True, color=INDIGO),
        P("Investigate whether local robustness properties can be established for a generated fixed-point C "
          "implementation, and evaluate its execution on an Android Automotive platform.", size=13.5)])
    accent_bar(s, 0.5, 2.3, 2.15)
    L.text(s, 0.75, 2.2, 8.8, 2.4, [
        P("Contributions", size=14, bold=True, color=INDIGO),
        P("1. A deployment-aware workflow that checks candidate bounds against the explicit fixed-point C "
          "arithmetic, with the Q7.8 format fixed before verification.", space_before=4),
        P("2. A certification criterion: input encoding, ESBMC-checked layer obligations, contract composition "
          "and output margins, with explicit arithmetic assumptions.", space_before=4),
        P("3. A pre-registered verification campaign, and a native Android Automotive evaluation of latency, "
          "memory and integer-output parity.", space_before=4)], size=13)
    note_line(s, 4.6, "We combine existing techniques (CROWN [8], SMT-based model checking with ESBMC [14], "
                      "fixed-point formats); the contribution is their integration and its evaluation.", size=11,
              h=0.5)
    notes(s, dict(
        time=40, assertion="We study whether the generated C can be certified, and how it runs on AAOS.",
        evidence="Objective and the three contributions of the paper.",
        say=("Our objective: can we establish local robustness for the generated fixed-point C code, and how does "
             "that code run on Android Automotive? We make three contributions: a workflow that checks candidate "
             "bounds against the real C arithmetic, with the format fixed before verification; a certification "
             "criterion that says exactly what must hold; and a pre-registered campaign plus native measurements "
             "on the board. We did not invent CROWN or model checking; the contribution is how we combine and "
             "evaluate them."),
        remember="The contribution is the integration and its evaluation.",
        deeper=("Unlike our LADC work, there is no per-layer format synthesis and no MILP in this campaign. "
                "Closest related tools: QNNVerifier (C code, one SMT query), CEG4N and Quadapter (format "
                "synthesis); none was run here (backup).")))
    return s


def s_robustness(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "Robustness: all 42 margins stay positive over the region", "Formal verification")
    # visual: region -> network -> margins
    L.shape(s, 0.45, 1.1, 2.15, 1.75, fill=None, line=INDIGO, dash=True, kind="rect")
    L.picture(s, ASSETS / "gtsrb_06267_32x32.png", 0.62, 1.2, w=1.05)
    L.text(s, 1.72, 1.2, 0.85, 1.1, [P("B_{1}(x)", bold=True, color=INDIGO, size=12),
                                    P("each channel ±1", size=9.5), P("≤ 3^{3072} images", size=9.5)])
    L.text(s, 0.5, 2.32, 2.05, 0.5, [P("3,072 byte values may change at once", size=9.5, color=MUTED)])
    L.arrow(s, 2.65, 1.98, 3.05, 1.98, color=GREY, width=1.75)
    mini_net(s, 3.15, 1.3, 1.45, 1.35)
    L.text(s, 3.0, 2.68, 1.8, 0.3, [P("C program g", size=11)], align="c")
    L.arrow(s, 4.7, 1.98, 5.1, 1.98, color=GREY, width=1.75)
    bars = [("g_{c}", 1.6, BLUE), ("g_{k1}", 0.9, LIGHT), ("g_{k2}", 0.55, LIGHT), ("…", 0.0, None),
            ("g_{k42}", 0.75, LIGHT)]
    for i, (lab, v, col) in enumerate(bars):
        yy = 1.15 + i * 0.32
        L.text(s, 5.15, yy, 0.6, 0.28, [P(lab)], size=11, anchor="m")
        if col:
            L.shape(s, 5.8, yy + 0.05, v * 1.55, 0.18, fill=col, kind="rect")
    L.text(s, 5.15, 2.8, 4.4, 0.3, [P("true class c ahead of all 42 others", size=10.5, color=MUTED)])
    # equations
    accent_bar(s, 0.5, 3.25, 1.3)
    L.text(s, 0.75, 3.15, 5.9, 1.45, [
        P("B_{ε}(x) = { x′ ∈ X : ‖x′ − x‖_{∞} ≤ ε },   ε = 1", font="Cambria", size=14),
        P("m_{k}(x′) = g_{c}(Q_{in}(x′)) − g_{k}(Q_{in}(x′))", font="Cambria", size=14, space_before=5),
        P("∀x′ ∈ B_{ε}(x),  ∀k ≠ c :   m_{k}(x′) > 0", font="Cambria", size=14, bold=True, space_before=5)])
    L.text(s, 6.8, 3.15, 2.8, 1.5, [
        P("Strict > : a tie fails", bullet=True),
        P("43 classes → 42 margins", bullet=True, space_before=3),
        P("Reasoned about symbolically, not by enumerating images", bullet=True, space_before=3)], size=11.5)
    note_line(s, 4.72, "Testing checks a few points of the region; a proof must cover all of them. The region is "
                       "local: it says nothing about other signs, the camera or the vehicle.", size=10.5, h=0.45)
    notes(s, dict(
        time=50, assertion="Local robustness: every input in the region keeps a positive margin.",
        evidence="Region around test image 06267 → C program → 43 scores; the three formulas below.",
        say=("Here is the property, first as a picture. Around this test image we take every image whose 3,072 "
             "colour values each change by at most one level, all at the same time: up to 3 to the 3,072 images. "
             "Each goes through the C program and gives 43 scores. The margin m k is the true class score minus "
             "the score of class k. Robustness means all 42 margins stay strictly positive for every image in the "
             "region; a tie counts as a failure. Testing can only try some of these images. Verification reasons "
             "about all of them symbolically."),
        remember="All 42 margins must stay strictly positive for every image in the region.",
        deeper=("Channels at 0 or 255 have only two admissible values, so 3^3072 is an upper bound. ε = 1 byte is "
                "1/256 after normalization. The region is defined on the resized 32×32 RGB bytes."),
        eq=["x: the resized test image (3,072 byte values); x′: any image in the region",
            "‖x′ − x‖_∞ ≤ ε: no single value changes by more than ε = 1 level; X: valid byte images",
            "Q_in: the input encoder (byte b → Q7.8 code b)",
            "g_c, g_k: scores (logits) of the C program for the true class c and a competitor k",
            "m_k(x′): margin of the true class over class k; '> 0' excludes ties"]))
    return s


def s_c_arith(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "The generated C computes each neuron in Q7.8 integers", "Formal verification")
    d = Diagram("v9_c_arith", "Fixed-point neuron arithmetic in the generated C")
    steps = [("in", "Integer codes", "inputs and weights in Q7.8"),
             ("mac", "Multiply-accumulate", "Σ w·a in signed __int128"),
             ("rnd", "Rescale and round", "÷ 256, half away from 0"),
             ("bias", "Add bias", "after rescaling"),
             ("clp", "Clamp", "to [−32768, 32767]"),
             ("relu", "ReLU", "hidden layers only")]
    w, gap = 1.38, 0.17
    for i, (nid, h, t) in enumerate(steps):
        d.node(nid, 0.45 + i * (w + gap), 1.12, w, 0.9, [P(h), P(t, size=10.5, bold=False)], style="box", size=12)
    for a, b in zip(steps, steps[1:]):
        d.edge(a[0], b[0])
    d.render(s)
    d.save_drawio(ROOT / "diagrams")
    accent_bar(s, 0.5, 2.4, 1.6)
    L.text(s, 0.75, 2.3, 4.2, 1.8, [
        P("Numerical format", size=14, bold=True, color=INDIGO),
        P("Q7.8 = ⟨16, 7, 8⟩, one global format", bullet=True, space_before=3),
        P("Integer code n represents n · 2^{−8}", bullet=True, space_before=2),
        P("Real range [−128, 128 − 2^{−8}]", bullet=True, space_before=2)], size=12.5)
    L.shape(s, 5.2, 2.4, 0.06, 1.6, fill=INDIGO, kind="rect")
    L.text(s, 5.45, 2.3, 4.1, 1.8, [
        P("Storage (same Q7.8 semantics)", size=14, bold=True, color=INDIGO),
        P("Certificate-linked reference C: int64_t", bullet=True, space_before=3),
        P("Compact build: int16_t (separate file, not certified)", bullet=True, space_before=2),
        P("Input encoder: byte b → code b", bullet=True, space_before=2)], size=12.5)
    note_line(s, 4.35, "Accumulator overflow is excluded by a static Python bound (largest layer envelope "
                       "33,948,696,576 < 2^{35}); this step is trusted, not proved by ESBMC.", size=11, color=TEXT,
              h=0.5)
    notes(s, dict(
        time=40, assertion="The generated C computes each neuron in Q7.8 integer arithmetic.",
        evidence="The six steps of every neuron in the generated C, and the format/storage facts.",
        say=("This is what the C code actually computes for every neuron. Inputs and weights are Q7.8 integer "
             "codes. The products are summed in a signed 128-bit integer, divided by 256 with rounding half away "
             "from zero, the bias is added, the value is clamped to the 16-bit range, and hidden layers apply ReLU. "
             "Precision and storage are different things: the certified file stores values as int64, the compact "
             "build as int16, with the same Q7.8 arithmetic. Overflow of the accumulator is ruled out by a static "
             "bound computed in Python."),
        remember="This exact integer arithmetic is what we verify.",
        deeper=("Generator: c_qnn_generator.py (mac_i128, div_round_half_away_from_zero_i128, "
                "clamp_to_signed_range_i128). After ReLU the value is clamped again. The output layer has no ReLU."),
        eq=["⟨16, 7, 8⟩: 16 bits in total, 7 integer bits (plus sign), 8 fractional bits",
            "n · 2^−8: the real value represented by the integer code n (so 256 means 1.0)",
            "2^35 ≈ 3.4 × 10^10: the largest per-layer sum of |w|·|a|, far below the __int128 limit"]))
    return s


def relu_chart(s, x, y, w, h):
    cd = XyChartData()
    ser = cd.add_series("ReLU(z)")
    for px, py in [(-1.5, 0), (0, 0), (2.5, 2.5)]:
        ser.add_data_point(px, py)
    up = cd.add_series("upper bound (2/3)(z + 1)")
    for px in (-1, 2):
        up.add_data_point(px, 2 / 3 * (px + 1))
    lo = cd.add_series("lower bound 0")
    for px in (-1, 2):
        lo.add_data_point(px, 0)
    gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    ch = gf.chart
    L.style_chart_text(ch, 10)
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(10)
    styles = [(TEXT, 2.75, None), (BLUE, 2.0, MSO_LINE.DASH), (INDIGO, 2.0, MSO_LINE.SQUARE_DOT)]
    for ser, (col, wd, dash) in zip(ch.plots[0].series, styles):
        ser.format.line.color.rgb = L.rgb(col)
        ser.format.line.width = Pt(wd)
        if dash:
            ser.format.line.dash_style = dash
        ser.smooth = False
    from pptx.enum.chart import XL_AXIS_CROSSES
    ch.category_axis.crosses = XL_AXIS_CROSSES.MINIMUM
    ch.value_axis.crosses = XL_AXIS_CROSSES.MINIMUM
    for ax, lo_, hi_ in ((ch.category_axis, -1.5, 2.5), (ch.value_axis, -0.5, 2.5)):
        ax.minimum_scale, ax.maximum_scale, ax.major_unit = lo_, hi_, 0.5
        ax.has_major_gridlines = True
        ax.major_gridlines.format.line.color.rgb = L.rgb("E6E7EF")
        ax.tick_labels.font.size = Pt(9)
        ax.tick_labels.font.color.rgb = L.rgb(MUTED)
        ax.tick_labels.number_format = "0.0"
        ax.tick_labels.number_format_is_linked = False
    return gf


def s_crown_relax(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "CROWN: linear bounds for nonlinear activations", "Relational bounds")
    relu_chart(s, 0.4, 1.0, 5.0, 3.55)
    L.text(s, 0.55, 4.5, 4.8, 0.3, [P("Uncertain ReLU with l = −1, u = 2; upper line through (−1, 0) and (2, 2)")],
           size=10, color=MUTED)
    accent_bar(s, 5.65, 1.15, 3.35)
    L.text(s, 5.9, 1.05, 3.7, 3.6, [
        P("Three cases for a pre-activation z ∈ [l, u]", size=13, bold=True, color=INDIGO),
        P("u ≤ 0: stable inactive, ReLU(z) = 0", bullet=True, space_before=4, size=12),
        P("l ≥ 0: stable active, ReLU(z) = z", bullet=True, space_before=2, size=12),
        P("l < 0 < u: uncertain, enclose it:", bullet=True, space_before=2, size=12),
        P("0 ≤ ReLU(z) ≤ u/(u − l) · (z − l)", font="Cambria", size=14, space_before=6),
        P("Example: ReLU(z) ≤ (2/3)(z + 1)", font="Cambria", size=13, space_before=4),
        P("The bounds enclose the function; they do not approximate it. 0 is one valid lower bound; CROWN may "
          "also use αz with 0 ≤ α ≤ 1.", size=11, color=MUTED, space_before=8)])
    note_line(s, 4.83, "Conventional CROWN (Zhang et al., NeurIPS 2018 [8]) works over real numbers. PreQ-BMC uses an "
                       "exact-integer variant whose ReLU cases are clamp-aware and checked in C.", size=9.5, h=0.35)
    notes(s, dict(
        time=45, assertion="CROWN replaces each nonlinear ReLU by two linear bounds that enclose it.",
        evidence="A plot of ReLU on [−1, 2] with its linear upper bound (2/3)(z + 1) and lower bound 0.",
        say=("The difficulty is the ReLU. If its input is always negative, ReLU is zero; if always positive, it "
             "is the identity. The hard case is when the input can be both, here between minus 1 and 2. CROWN "
             "then encloses ReLU between two lines: below by zero, and above by the line through minus 1, 0 and "
             "2, 2, which is two thirds of z plus 1. Every true value lies between them. That turns a nonlinear "
             "network into linear inequalities, which are easy to propagate. In our tool the same idea is done in "
             "exact integers, and the cases also include the 16-bit clamp."),
        remember="Linear bounds enclose the ReLU; they never cut it.",
        deeper=("Our finder uses five ReLU classes (bound-free, no-saturation, lower, upper, two-sided), with "
                "integer constants recomputed in C. The choice of lower slope α is what α-CROWN optimizes; our "
                "reported campaign does not use α-CROWN."),
        eq=["z: pre-activation of one neuron; [l, u]: its proven lower and upper bound",
            "u/(u − l) · (z − l): the line through (l, 0) and (u, u), the upper chord",
            "α: slope of an alternative lower bound αz, any value from 0 to 1 is valid"]))
    return s


def s_crown_back(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "CROWN: backward propagation of the classification margin", "Relational bounds")
    d = Diagram("v9_crown_back", "Forward inference and backward bound propagation")
    nodes = [("x", "x′ ∈ B_{ε}(x)", "soft"), ("l1", "Layer 1 affine + ReLU", "box"), ("l2", "Layer 2 …", "box"),
             ("lg", "Logits g", "box"), ("m", "Margin m_{k}", "key")]
    w, gap = 1.55, 0.36
    for i, (nid, t, st) in enumerate(nodes):
        d.node(nid, 0.45 + i * (w + gap), 1.38, w, 0.6, [P(t, bold=False)], style=st, size=11.5)
    for a, b in zip(nodes, nodes[1:]):
        d.edge(a[0], b[0])
    d.render(s)
    d.save_drawio(ROOT / "diagrams")
    L.arrow(s, 0.6, 1.17, 9.4, 1.17, color=GREY, width=1.25)
    L.text(s, 3.5, 0.92, 3.0, 0.24, [P("inference: forward")], size=10, color=MUTED, align="c")
    L.arrow(s, 9.4, 2.2, 0.6, 2.2, color=BLUE, width=2.0)
    L.text(s, 1.8, 2.25, 6.4, 0.28, [P("bounds: backward, replacing each layer by its linear bounds")], size=10.5,
           color=BLUE, align="c")
    accent_bar(s, 0.5, 2.75, 1.55)
    L.text(s, 0.75, 2.65, 5.4, 1.75, [
        P("m_{k}(x′) ≥ a_{k}^{T} x′ + b_{k}", font="Cambria", size=14),
        P("L_{k} = min ( a_{k}^{T} x′ + b_{k} )  over  x′ ∈ B_{ε}(x)", font="Cambria", size=14, space_before=4),
        P("L_{k} > 0: margin established (if the bound is valid)", size=12, space_before=6),
        P("L_{k} ≤ 0: inconclusive, not an adversarial example", size=12, bold=True, color=BLUE),
        P("Sign rule: a positive coefficient takes the ReLU lower bound, a negative one the upper bound.", size=10.5,
          color=MUTED, space_before=4)])
    L.shape(s, 6.4, 2.7, 3.15, 1.65, fill=CODEBG, line=CODELN, radius=0.04)
    L.text(s, 6.5, 2.75, 3.0, 1.6, [
        P("Worked example", size=11.5, bold=True, color=INDIGO),
        P("m(z) = 3 − ReLU(z),  z ∈ [−1, 2]", font="Cambria", size=12, space_before=2),
        P("coefficient −1 → upper bound:", size=10.5, space_before=2),
        P("m(z) ≥ 3 − (2/3)(z + 1)", font="Cambria", size=12),
        P("minimum at z = 2:  3 − 2 = 1 > 0", font="Cambria", size=12, bold=True, color=BLUE)])
    note_line(s, 4.6, "In the test campaign, 54 regions stopped here: the finder's lower bound did not reach the "
                      "required margin. That says the relaxation was too loose, not that the network is wrong.",
              size=10.5, h=0.5)
    notes(s, dict(
        time=50, assertion="CROWN starts from the margin and substitutes linear bounds backwards to the input.",
        evidence="Forward inference vs backward bound propagation; the bound L_k; a worked one-neuron example.",
        say=("Inference runs forward. CROWN runs backward from the property: it starts from the margin and "
             "replaces each layer by its linear bounds, one layer at a time, until the margin is a linear function "
             "of the input. The minimum of that linear function over the region, L k, is easy to compute. If L k is "
             "positive, the margin is established. If not, we only know the relaxation was too loose; it is not an "
             "attack. Small example: 3 minus ReLU of z, with z between minus 1 and 2. ReLU has a negative sign "
             "here, so we use its upper bound; the worst case is 1, still positive."),
        remember="L_k > 0 proves the margin; L_k ≤ 0 proves nothing either way.",
        deeper=("Over a box, min of aᵀx′ + b takes each x′_i at its lower end if a_i > 0, upper end if a_i < 0. In "
                "PreQ-BMC margins are integer, so the finder needs L_k ≥ 1; the division by 256 at each layer is "
                "carried exactly as a rounding residual (next slides)."),
        eq=["a_k, b_k: coefficients and constant of the final linear lower bound for margin k",
            "a_kᵀ x′: the weighted sum of the input values; L_k: its minimum over the region",
            "m(z) = 3 − ReLU(z): a one-neuron toy margin; (2/3)(z + 1): the upper bound of ReLU from the previous slide"]))
    return s


def s_smt(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "SMT-based BMC decides one C obligation at a time", "SMT, BMC and ESBMC")
    code_panel(s, 0.5, 1.32, 4.6, 1.2, [
        "int32_t x = nondet_uchar();          // any byte",
        ("__ESBMC_assume(x >= 200);", INDIGO),
        "int32_t y = (77 * x + 128) / 256;    // C arithmetic",
        ("__ESBMC_assert(y <= 76, \"bound\");", BLUE)], size=10, title="Minimal obligation, run with ESBMC 7.11")
    L.text(s, 0.5, 2.6, 4.6, 0.55, [P("y ≤ 76: SAT, assignment x = 255 (FAILED)"),
                                   P("y ≤ 77: UNSAT for every x in [200, 255] (VERIFIED)", space_before=2)],
           size=11.5, color=BLUE)
    accent_bar(s, 0.5, 3.35, 1.15)
    L.text(s, 0.75, 3.25, 4.4, 1.35, [
        P("BMC: bounded program executions become logical constraints", size=11.5),
        P("SMT: decides satisfiability over bit-vectors and integers", size=11.5, space_before=2),
        P("ESBMC: the C model checker that builds these conditions", size=11.5, space_before=2),
        P("Z3: the SMT solver in the reported runs", size=11.5, space_before=2)])
    L.text(s, 5.45, 1.0, 4.1, 0.55, [P("A ∧ C_{k} ∧ ¬G", font="Cambria", size=22, bold=True, color=INDIGO)],
           align="c", anchor="m")
    L.text(s, 5.45, 1.6, 4.1, 0.85, [P("A: input assumptions;  C_{k}: the C execution, loops bounded by k;  "
                                       "G: the property")], size=11, color=MUTED, align="c")
    rows = [("UNSAT", "VERIFIED: no violating assignment within the assumptions and bounds", BLUE),
            ("SAT", "FAILED: a violating assignment exists for this obligation", INDIGO),
            ("UNKNOWN / timeout / memout", "not established", MUTED)]
    for i, (a, b, col) in enumerate(rows):
        yy = 2.45 + i * 0.62
        L.shape(s, 5.45, yy + 0.05, 0.06, 0.45, fill=col, kind="rect")
        L.text(s, 5.6, yy, 3.95, 0.58, [P(a, bold=True, color=col, size=12), P(b, size=10.5)])
    note_line(s, 4.6, "Our generated harnesses are straight-line or fully unwound. A FAILED abstract obligation is "
                      "not necessarily a concrete violation of network robustness.", size=10.5, h=0.45)
    notes(s, dict(
        time=45, assertion="SMT-based BMC decides one C obligation at a time.",
        evidence="A four-line harness run with ESBMC 7.11; the formula A ∧ C_k ∧ ¬G; the three outcomes.",
        say=("How is one check decided? Each check is a small C program. The assumptions restrict the inputs, "
             "the code does the integer arithmetic, and the assertion is the property. Bounded model checking "
             "writes the program as constraints; ESBMC builds the formula: assumptions, and the C execution, and "
             "not the property. An SMT solver, Z3, looks for a solution. None, UNSAT, means the obligation is "
             "verified. A solution, SAT, is a violating assignment for that obligation, like x equals 255 here. A "
             "timeout gives no answer."),
        remember="UNSAT = verified; SAT = an assignment for that obligation; timeout = no answer.",
        deeper=("Files: data/esbmc_demo/demo_assume.c and demo_assume77.c. In our harnesses loops are fully "
                "unwound, so the bound k cuts nothing. FAILED on an abstract obligation (e.g. an interval-box "
                "margin) is an assignment of the abstraction, not a byte image that breaks the C inference."),
        eq=["A: the __ESBMC_assume conditions (input assumptions)",
            "C_k: constraints describing the C code, with loops unrolled up to k",
            "G: the __ESBMC_assert property; ¬G its negation; ∧: AND",
            "Satisfiable: some input meets A and C_k but violates G"]))
    return s


def s_combine(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "From CROWN candidate bounds to verified C obligations", "Combining CROWN and ESBMC")
    accent_bar(s, 0.5, 1.15, 3.2)
    L.text(s, 0.75, 1.05, 4.75, 3.45, [
        P("Integer CROWN finder (untrusted)", size=13, bold=True, color=INDIGO),
        P("Proposes candidate interval bounds, affine relations and ReLU relaxation steps, as exact integers.",
          size=11.5),
        P("Generated C harnesses", size=13, bold=True, color=BLUE, space_before=6),
        P("Encode each step with the deployed arithmetic: rounding, clamp, __int128.", size=11.5),
        P("ESBMC + Z3", size=13, bold=True, color=BLUE, space_before=6),
        P("Checks each assertion under its assumptions; a fact is used only when all its obligations are "
          "VERIFIED.", size=11.5),
        P("Trusted composition and binding", size=13, bold=True, color=MUTED, space_before=6),
        P("Python links verified facts across layers and to the deployed parameter arrays.", size=11.5)])
    d = Diagram("v9_combine", "CROWN candidates, ESBMC-checked obligations, trusted composition")
    steps = [("in", "Input region B_{1}(x)", "soft"), ("crown", "Integer CROWN finder", "finder"),
             ("obl", "Generated C harnesses", "key"), ("esbmc", "ESBMC + Z3", "key"),
             ("ver", "Verified facts", "key"), ("comp", "Trusted composition", "trusted"),
             ("out", "Local robustness certificate", "soft")]
    y = 1.08
    for nid, label, st in steps:
        d.node(nid, 5.85, y, 3.65, 0.4, [P(label, bold=nid in ("esbmc", "out"))], style=st, size=11.5)
        y += 0.5
    for a, b in zip(steps, steps[1:]):
        d.edge(a[0], b[0], side="v")
    d.render(s)
    d.save_drawio(ROOT / "diagrams")
    note_line(s, 4.6, "dashed: candidate generation · blue: ESBMC-checked · grey: trusted", x=5.85, w=3.7, size=9.5,
              h=0.3)
    note_line(s, 4.55, "Why both? CROWN alone reasons over real numbers and is our own untrusted code; ESBMC alone "
                       "did not scale to the whole network.", x=0.75, w=4.8, size=10.5, color=TEXT, h=0.55)
    notes(s, dict(
        time=50, assertion="The CROWN finder proposes; ESBMC checks each proposal in C; Python composes the results.",
        evidence="Pipeline with dashed (candidate), blue (ESBMC-checked) and grey (trusted) steps.",
        say=("This is how the two tools work together. Our integer CROWN finder proposes candidates: bounds for "
             "neurons, linear relations, and ReLU relaxation steps, all as exact integers. We do not trust it. Each "
             "proposed step is written as a small C harness with the real arithmetic, and ESBMC checks it. A fact "
             "is used only after all its checks are verified. Then a Python step composes the facts across layers "
             "and binds them to the weights in the C file; that step is trusted. Why both? CROWN alone works over "
             "real numbers and is our own code; ESBMC alone did not reach the whole network."),
        remember="CROWN proposes, ESBMC checks, Python composes.",
        deeper=("Implementation: crown_chain_export_v2.py (finder), crown_chain_v2.py (harness rendering and "
                "checking), aggregate_crown_chain_v2.py (closure). ESBMC does not check the Python finder or the "
                "translation itself; harness translation is in the trust base."),
        eq=["B_1(x): the region of all images within one byte level of x per channel"]))
    return s


def s_esbmc_checks(prs, tpl):
    s = new_slide(prs, tpl)
    set_title(s, "What ESBMC checks: one shared lemma and one affine step", "Combining CROWN and ESBMC")
    code_panel(s, 0.45, 1.32, 4.5, 2.2, [
        ("int32_t raw   = (int32_t)nondet_long_long();", TEXT),
        ("int32_t upper = (int32_t)nondet_long_long();", TEXT),
        ("__ESBMC_assume(raw >= -R && raw <= R);", INDIGO),
        ("__ESBMC_assume(raw <= upper);", INDIGO),
        ("__int128 z = clamp_to_signed_range_i128(", TEXT),
        ("                 (__int128)raw, 16);", TEXT),
        ("__int128 h = z > 0 ? z : 0;", TEXT),
        ("__int128 ceiling = upper > 0 ? upper : 0;", TEXT),
        ("__ESBMC_assert(ceiling - h >= 0,", BLUE),
        ("    \"upper fact bounds ReLU output\");", BLUE)], size=9.2,
        title="Shared ReLU lemma ('upper' class), proved once")
    L.text(s, 0.45, 3.56, 4.5, 0.35, [P("If r ≤ U, then ReLU(clamp_{16}(r)) ≤ max(0, U)", font="Cambria", size=12)])
    code_panel(s, 5.1, 1.32, 4.45, 2.2, [
        ("// one column j of an affine back-substitution step", MUTED),
        ("__int128 g_0 = ((__int128)(W_1j) * (λ_1))", TEXT),
        ("             + ((__int128)(W_2j) * (λ_2)) + …;", TEXT),
        ("__ESBMC_assert(g_0 == (__int128)(G_j), \"… g j\");", BLUE),
        ("__int128 q_0 = floor_div_i128(g_0, 256);", TEXT),
        ("__ESBMC_assert(q_0 == (__int128)(A_j), \"… floor j\");", BLUE),
        ("__ESBMC_assert(g_0 - 256 * q_0", BLUE),
        ("               == (__int128)(R_j), \"… residual j\");", BLUE)], size=9.2,
        title="Instance check, from _render_affine (template)")
    L.text(s, 5.1, 3.56, 4.45, 0.4, [P("W, λ, G, A, R stand for literal integers from the certificate; real chunks "
                                       "list many terms. Coefficients are passed back through ÷256 exactly.")],
           size=9.5, color=MUTED)
    accent_bar(s, 0.5, 4.05, 0.85)
    L.text(s, 0.75, 3.98, 8.8, 0.95, [
        P("**Shared lemmas** (proved once): five ReLU classes, the rounding bound |256·round(acc/256) − acc| ≤ 128, "
          "multiplication monotonicity.", size=11),
        P("**Instance checks** (per step): affine chunks and their closure, ReLU coefficients and constants, "
          "breakpoint minima, output-margin closure, box endpoints.", size=11, space_before=3)])
    notes(s, dict(
        time=55, assertion="ESBMC checks each candidate step as C assertions with the deployed integer arithmetic.",
        evidence="Two harnesses taken from the generator crown_chain_v2.py: a shared ReLU lemma and the template of "
                 "one affine step.",
        say=("Here is what ESBMC actually sees. On the left, a shared lemma, proved once: if the raw value is "
             "below an upper fact, then ReLU of the clamped value is below that fact too. The blue-purple lines are "
             "assumptions, the black lines are the deployed computation, the blue lines are what must hold. On the "
             "right, one column of a CROWN back-substitution step: the coefficients are multiplied by the real "
             "weights, divided by 256 with floor, and the result and the remainder must equal the numbers in the "
             "certificate. So the integer CROWN step is re-done in C and checked, rounding included."),
        remember="Every CROWN step is re-done in C with the real arithmetic and checked by ESBMC.",
        deeper=("Left: render_relu_class_lemmas (R is the literal raw_abs_limit; a 'lower' variable and its "
                "assumption are omitted here). Right: _render_affine; the affine_close harness then checks "
                "bias_dot, residual_dot and the rounding term 128·‖λ‖₁, and recomputes the output constant. "
                "Shared lemmas and instance checks together give ≈49k–51k harnesses per certified image."),
        eq=["R: the largest raw value the lemma covers; U (upper): an already verified upper fact",
            "clamp_16(r): r limited to [−32768, 32767]; ReLU: max(0, ·)",
            "W_rj: deployed weight; λ_r: coefficient from the next layer; G_j = Σ_r W_rj λ_r",
            "A_j = ⌊G_j / 256⌋: coefficient on the previous layer; R_j = G_j − 256·A_j: the remainder",
            "|256·round(acc/256) − acc| ≤ 128: the rounding error of one rescale is at most half a step"]))
    return s


# ==================================================================== main
def drop(prs, slide):
    lst = prs.slides._sldIdLst
    for sid in list(lst):
        if prs.part.related_part(sid.rId) is slide.part:
            prs.part.drop_rel(sid.rId)
            lst.remove(sid)


def rewrite_frame(sh, paras, size):
    tf = sh.text_frame
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    for r in list(tf.paragraphs[0].runs):
        r._r.getparent().remove(r._r)
    L.fill_frame(tf, paras, size=size)


def main():
    prs = Presentation(str(SRC))
    S = list(prs.slides)
    tpl = S[2]
    title, agenda, intro, problem, formal_old = S[0], S[1], S[2], S[3], S[4]
    intervals = find(prs, "Independent interval bounds")
    smt_old, pipe_old, contrib_old = find(prs, "ESBMC checks each C"), find(prs, "CROWN-style analysis"), \
        find(prs, "Our contribution")
    workflow, stages, trust = find(prs, "Proofs cover the C source"), find(prs, "Boxes could not prove"), \
        find(prs, "ESBMC proves local obligations")
    results = [find(prs, p) for p in ("80 GTSRB", "1/80 regions", "Compositional checking", "The certified int64",
                                      "No inspected loop", "The guarantee is local", "Conclusions and future")]
    refs, ack, thanks = S[19], S[20], S[21]
    backups = S[22:]

    # agenda
    box = next(sh for sh in agenda.shapes if sh.has_text_frame and sh.text_frame.text.startswith("1."))
    A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    items = ["1. Motivation and research objective", "2. Local robustness and fixed-point C",
             "3. Interval bounds and CROWN", "4. SMT, BMC and ESBMC", "5. PreQ-BMC workflow and trust boundary",
             "6. Experimental setup and certification", "7. Verification cost and on-target execution",
             "8. Limitations, conclusions and future work"]
    paras = box.text_frame._txBody.findall(A + "p")
    for p, it in zip(paras, items):
        runs = p.findall(A + "r")
        runs[0].find(A + "t").text = it
        for r in runs[1:]:
            p.remove(r)
    notes(agenda, dict(time=15, assertion="One argument from the numerical gap to what we proved and measured.",
                       say=("I will motivate the problem, define the property, explain intervals, CROWN and ESBMC, "
                            "show how we combine them, and then report certification, cost and on-target results.")))

    # retitle preserved slides into the new section names
    set_title(intro, "Perception networks run as quantized code on vehicle hardware", "Motivation")
    set_title(problem, "A margin that holds for the real-valued model can vanish in fixed-point C", "Motivation")
    set_title(intervals, "Independent interval bounds lose relationships between neurons", "Relational bounds")
    set_title(workflow, "Proofs cover the C source; the board run gives measurements", "PreQ-BMC workflow")
    set_title(stages, "Boxes could not establish the 42 margins; relational chains did", "PreQ-BMC workflow")
    set_title(trust, "ESBMC proves local obligations; composition is trusted", "PreQ-BMC workflow")

    # stages slide: wording + composition definitions
    for sh in stages.shapes:
        if not sh.has_text_frame:
            continue
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if "42 margins FAILED" in r.text:
                    r.text = r.text.replace("589 / 589 blocks VERIFIED · 42 margins FAILED",
                                            "589/589 blocks VERIFIED; could not establish the 42 strict margins")
        if sh.text_frame.text.startswith("A FAILED box margin"):
            rewrite_frame(sh, [P("A_{l}: admissible input region of layer l; G_{l}: its established output region."),
                               P("Verified pieces compose only if each obligation receives facts that satisfy its "
                                 "assumptions and every fact has one verified source.", space_before=3)], 10.5)
    notes(stages, dict(
        time=55, assertion="Independent interval bounds could not establish the 42 margins; relational chains did.",
        evidence="Per certified image: 589/589 box blocks verified, box margins not established, all 42 chain "
                 "margins verified; the four composition rules.",
        say=("This is the interval example from before, inside our real network. Stage one: interval boxes for "
             "every neuron, in blocks of 24. ESBMC verified all 589 blocks, but boxes alone could not establish the "
             "42 strict margins, because they forget the relations. Stage two: integer CROWN chains relate each "
             "margin to earlier layers; about 50 thousand C harnesses check them, and all 42 margins were verified. "
             "Stage three composes the pieces. Composition is not automatic: each layer's established region must "
             "fit the next layer's assumption, and every fact needs exactly one verified source."),
        remember="Boxes were too loose; the relational chains closed the margins.",
        deeper=("Solver outcomes per certified image (06267 and 04083): box stage 689 calls, 605 VERIFIED, 84 FAILED "
                "abstract obligations (42 interval margins + 42 abstract witnesses), marked not required. Detail in "
                "backup (verification cost, Table IV)."),
        eq=["Q_in(B_ε(x)) ⊆ A_1: the encoded input region fits the first layer's assumption",
            "∀a ∈ A_l: f_l^C(a) ∈ G_l: the C code of layer l maps every admissible input into G_l",
            "G_l ⊆ A_{l+1}: each established region implies the next layer's assumption",
            "G_L ⊆ {z : z_c > z_k}: every reachable output keeps the true class strictly ahead",
            "A_l: admissible input region; G_l: established output region; L: last layer"]))

    # trust slide: refresh the two lists
    for sh in trust.shapes:
        if not sh.has_text_frame:
            continue
        t = sh.text_frame.text
        if t.startswith("Dependency closure"):
            rewrite_frame(sh, [P(x, bullet=True, space_before=3 if i else 0) for i, x in enumerate([
                "Harness translation and certificate linkage", "Dependency closure",
                "Parameter binding (ESBMC on sampled rows)", "Input-encoder correspondence",
                "Static accumulator-overflow bound", "ESBMC 7.11 + Z3, pinned flags"])], 12)
        elif t.startswith("Box facts: endpoint"):
            rewrite_frame(sh, [P(x, bullet=True, space_before=3 if i else 0) for i, x in enumerate([
                "Box arithmetic and monotonicity lemmas", "Affine and ReLU chain steps",
                "Rounding and clamp checks", "Required output-margin obligations"])], 12.5)
        elif t.startswith("Compiler and binary"):
            rewrite_frame(sh, [P(x, bullet=True, space_before=3 if i else 0) for i, x in enumerate([
                "Compiled executable and compiler", "AAOS and hardware", "Camera pipeline before the resized crop",
                "Inputs outside B_{ε}(x), physical perturbations", "Compact int16 build (measured parity only)"])],
                12)

    # reference [17]
    rbox = max((sh for sh in refs.shapes if sh.has_text_frame), key=lambda sh: len(sh.text_frame.text))
    if "Eykholt" not in rbox.text_frame.text:
        last = rbox.text_frame.paragraphs[-1]._p
        newp = copy.deepcopy(last)
        rs = newp.findall("{http://schemas.openxmlformats.org/drawingml/2006/main}r")
        rs[0].find("{http://schemas.openxmlformats.org/drawingml/2006/main}t").text = (
            "[17] K. Eykholt, I. Evtimov, E. Fernandes, B. Li, A. Rahmati, C. Xiao, A. Prakash, T. Kohno, D. Song. "
            "Robust physical-world attacks on deep learning visual classification. CVPR 2018.")
        for r in rs[1:]:
            newp.remove(r)
        last.addnext(newp)

    # new slides
    adv = s_adversarial(prs, tpl)
    obj = s_objective(prs, tpl)
    rob = s_robustness(prs, tpl)
    carith = s_c_arith(prs, tpl)
    relax = s_crown_relax(prs, tpl)
    back = s_crown_back(prs, tpl)
    smt = s_smt(prs, tpl)
    comb = s_combine(prs, tpl)
    checks = s_esbmc_checks(prs, tpl)

    # superseded generated slides: drop (still in v8); user-edited v8 slide 5 -> backup
    for sl in (smt_old, pipe_old, contrib_old):
        drop(prs, sl)
    set_title(formal_old, "Backup: testing vs. formal verification (v8 slide 5)", None, size=19)
    for sh in list(formal_old.shapes):
        if sh.name == "Kicker":
            sh._element.getparent().remove(sh._element)

    main_order = [title, agenda, intro, adv, problem, obj, rob, carith, intervals, relax, back, smt, comb, checks,
                  workflow, stages, trust] + results + [refs, ack, thanks]
    backup_order = [b for b in backups] + [formal_old]
    order = main_order + backup_order
    assert len(order) == len(prs.slides), (len(order), len(prs.slides))
    lst = prs.slides._sldIdLst
    ids = [next(sid for sid in lst if prs.part.related_part(sid.rId) is s.part) for s in order]
    for sid in list(lst):
        lst.remove(sid)
    for sid in ids:
        lst.append(sid)
    for i, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            if sh.has_text_frame and sh.top / E > 5.0 and sh.text_frame.text.strip().isdigit():
                r = sh.text_frame.paragraphs[0].runs
                r[0].text = str(i)
                for extra in r[1:]:
                    extra.text = ""
    sections = [("Title", main_order[:2]), ("Motivation", main_order[2:6]),
                ("Formal verification and CROWN", main_order[6:11]), ("SMT, BMC and ESBMC", main_order[11:14]),
                ("Workflow and trust", main_order[14:17]), ("Evaluation (part 2)", main_order[17:24]),
                ("Closing", main_order[24:27]), ("Backup", backup_order)]
    L.add_sections(prs, sections)
    prs.core_properties.subject = "SBESC 2026 SSV presentation (v9 draft, part 1)"
    prs.save(str(OUT))

    # notes markdown for the whole deck
    rows, out, total = [], [], 0
    for i, s in enumerate(prs.slides, 1):
        import re as _re
        t = title_shape(s).text_frame.text if title_shape(s) else ("Title" if i == 1 else next((sh.text_frame.text.split("\n")[0] for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), ""))
        ntxt = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        mm = _re.match(r"\[(\d+) s\]", ntxt)
        tm = int(mm.group(1)) if (mm and i <= len(main_order)) else 0
        if i <= len(main_order):
            total += tm
            rows.append(f"| {i} | {t} | {tm or '—'} | {total // 60}:{total % 60:02d} |")
        out += [f"## {i}. {t}", "", s.notes_slide.notes_text_frame.text if s.has_notes_slide else "", ""]
        if i == len(main_order):
            out += ["---", "", "# Backup slides", ""]
    hdr = ["# Speaker notes — v9 draft (part 1)", "",
           f"Main slides 1–{len(main_order)}; planned {total // 60} min {total % 60:02d} s with the v8 times kept for "
           "slides 18–24 (results; timing is revisited in part 2).", "", "| # | Slide | Time (s) | Cumulative |",
           "|---|---|---:|---:|"]
    NOTES_MD.write_text("\n".join(hdr + rows + [""] + out), encoding="utf-8")
    print(f"wrote {OUT.name}: {len(prs.slides)} slides, {len(main_order)} main, planned {total} s")


if __name__ == "__main__":
    main()

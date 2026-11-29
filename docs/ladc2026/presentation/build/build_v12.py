"""LADC v12 = v11 + manuscript-fidelity revision. v11 is read, never written.

Main talk: 26 slides (two new results slides: Figure 2 and cross-tool comparison). Backups unchanged.
"""
import copy

from pptx import Presentation
from pptx.util import Inches, Pt

import ladc_lib as L
from build_v8 import ROOT, rm, set_run, tx, math, node
from build_v9 import lead
from build_v10 import find, P14

SRC = ROOT / "LADC2026_PreQ-BMC_UFAM_v11.pptx"
OUT = ROOT / "LADC2026_PreQ-BMC_UFAM_v12.pptx"
ASSETS = ROOT / "assets"


def body(slide, speech, source=None):
    """Replace narration, keep the timing line (rewritten later) and the source line."""
    old = slide.notes_slide.notes_text_frame.text
    timing, rest = old.split("\n\n", 1)
    src = source or rest.rsplit("\n\nSource: ", 1)[1]
    L.set_notes(slide, f"{timing}\n\n{speech}\n\nSource: {src}")


def edit_notes(slide, *pairs):
    tf = slide.notes_slide.notes_text_frame
    text = tf.text
    for a, b in pairs:
        assert text.count(a) == 1, a
        text = text.replace(a, b)
    L.set_notes(slide, text)


def paras(shape, values, sizes=None):
    tf = shape.text_frame
    while len(tf.paragraphs) < len(values):
        tf.paragraphs[-1]._p.addnext(copy.deepcopy(tf.paragraphs[-1]._p))
    for k, (p, v) in enumerate(zip(tf.paragraphs, values)):
        p.runs[0].text = v
        if sizes:
            p.runs[0].font.size = Pt(sizes[k])


def content(slide):
    """Shapes other than title, rule, source, number and section label."""
    return [sh for sh in list(slide.shapes)[4:] if sh.name != "Section label"]


# ---------------------------------------------------------------- slide 12
def s12(s):
    paras(find(s, "DeepPoly\nCheck source property"), ["DeepPoly", "Source eligibility", "Forward reachable bounds"],
          [14, 12.5, 12.5])
    paras(find(s, "MILP / CBC\nBackward preimages"), ["MILP / CBC", "Backward preimages:", "admissible regions"],
          [14, 12.5, 12.5])
    tx(s, 0.55, 1.03, 2.64, 0.26, "Not established → Not_Eligible", 11.5, L.AMBER, True, "c")
    tx(s, 6.81, 1.03, 2.64, 0.26, "Search exhausted → Inconclusive", 11.5, L.AMBER, True, "c")
    rm(find(s, "If no candidate verifies", exact=False))
    lead(s, 4.45, "Original integration:", " preimage-guided synthesis + bit-precise C contracts + contract "
         "composition + block-wise verification.", L.INDIGO)
    body(s, "The method starts with an eligibility check. DeepPoly analyses the floating-point source; if it cannot "
         "establish the source robustness property, the case is Not_Eligible and stops. DeepPoly also supplies "
         "forward reachable bounds. CBC then solves MILP problems backwards from the output and returns admissible "
         "regions, the preimages. A candidate format is selected, the backend generates integer C and harnesses, and "
         "ESBMC checks the hidden blocks under bit-vector semantics. A failed check returns to the search; "
         "exhausting it is Inconclusive. On success, Python passes the checked bounds on, and ESBMC finally checks "
         "the output margins. Our contribution is this integration of preimage-guided synthesis, bit-precise C "
         "contracts, contract composition and block-wise checking.\n\n"
         "The next slide shows how the preimages become integer targets.")


# ---------------------------------------------------------------- slide 13
def s13(s):
    for sh in content(s):
        rm(sh)
    set_run(list(s.shapes)[2], "Zhang et al., Quadapter, FM 2024 [27] · LADC §4.2–4.3, Eqs. 9–11, Alg. 1")
    cols = [1.30, 3.70, 6.10, 8.30]
    ys = {3: [1.50, 1.80, 2.10], 4: [1.35, 1.65, 1.95, 2.25]}
    sizes = [3, 4, 4, 3]
    L.shape(s, cols[1] - 0.33, 1.15, 0.66, 1.30, L.CARD, L.BLUE, line_w=1.5, dash=True, radius=0.12)
    L.shape(s, cols[3] - 0.33, 1.27, 0.66, 1.06, L.GREEN_TINT, L.GREEN, line_w=1.5, radius=0.12)
    tx(s, cols[1] - 1.20, 0.88, 2.40, 0.26, "Admissible region P^{[l]}", 13, L.BLUE, True, "c")
    tx(s, cols[3] - 1.10, 0.88, 2.20, 0.26, "Safe output region O", 13, L.GREEN, True, "c")
    for a in range(3):
        for y1 in ys[sizes[a]]:
            for y2 in ys[sizes[a + 1]]:
                L.arrow(s, cols[a] + 0.12, y1, cols[a + 1] - 0.12, y2, L.LIGHT, 0.75, head=False)
    for c, n in zip(cols, sizes):
        for y in ys[n]:
            node(s, c, y, d=0.23)
    tx(s, cols[0] - 0.70, 2.48, 1.40, 0.22, "Input", 11.5, L.GREY, align="c")
    tx(s, cols[1] - 0.70, 2.48, 1.40, 0.22, "Layer l", 11.5, L.GREY, align="c")
    L.poly(s, [(cols[1] + 0.45, 2.48), (cols[1] + 0.45, 2.55), (cols[3] + 0.40, 2.55), (cols[3] + 0.40, 2.48)],
           L.GREY, 1.0, head=False)
    tx(s, cols[1] + 0.45, 2.57, cols[3] - cols[1] - 0.05, 0.22, "f^{[l+1:L]}: layers l+1 to L", 11.5, L.GREY,
       align="c")

    L.arrow(s, 8.75, 2.95, 0.85, 2.95, L.BLUE, 2.25)
    tx(s, 0.55, 3.00, 8.90, 0.25, "Backward preimage computation (MILP)", 13.5, L.BLUE, True, "c")
    tx(s, 0.55, 3.23, 8.90, 0.22, "Inherited from Quadapter [27]: backward analysis derives admissible "
       "intermediate regions.", 11.5, L.TEXT, align="c")
    L.arrow(s, 0.85, 3.55, 8.75, 3.55, L.GREEN, 2.25)
    tx(s, 0.55, 3.60, 8.90, 0.25, "Forward quantization and C verification", 13.5, L.GREEN, True, "c")
    tx(s, 0.55, 3.83, 8.90, 0.22, "Forward synthesis selects candidate formats; PreQ-BMC adds verification of "
       "the generated fixed-point C.", 11.5, L.TEXT, align="c")

    math(s, 0.55, 4.12, 4.35, 0.36, "P^{[l]} ⊆ (f^{[l+1:L]})^{−1}(O)", 18)
    math(s, 5.10, 4.12, 4.35, 0.36, "T^{[l]} = [p^{−} + δ^{[l]}, p^{+} − δ^{[l]}]   (Eq. 11)", 18)
    lead(s, 4.56, "Error budget δ^{[l]}:", " bounds the fixed-point deviation and deflates P^{[l]} to the candidate "
         "target T^{[l]}; an empty T^{[l]} rejects the format. It only filters candidates: ESBMC must still verify "
         "the integer contract (derivation in backup).", L.AMBER)
    body(s, "This structure comes from Quadapter. Starting from the safe output region O, where the target logit "
         "beats every rival, the MILP analysis works backwards and derives an admissible region P of l: everything "
         "in it is mapped by the remaining layers into O.\n\n"
         "The forward pass selects a format per layer. To connect the preimage with an integer contract, PreQ-BMC "
         "derives an implementation-error budget delta from weight quantization, rescaling and inherited error, and "
         "deflates the preimage to the target T of Eq. 11. If T is empty, the format is rejected. The budget only "
         "filters candidates; it proves nothing by itself. The resulting integer contract is generated as C and "
         "verified by ESBMC. The full derivation is in the backup.\n\n"
         "The next slide shows how one verified layer hands its guarantee to the next.",
         "Zhang et al., Quadapter, FM 2024 [27] · LADC §4.2–4.3, Eqs. 9–11, Alg. 1")


# ---------------------------------------------------------------- slide 14
def s14(s):
    g = find(s, "Gact[l]")
    x, y, w, h = g.left, g.top, g.width, g.height
    rm(g)
    m = math(s, 0, 0, 1, 1, "ReLU(G_{pre}^{[l]} ∩ E^{[l]})", 13)
    m.left, m.top, m.width, m.height = x, y, w, h
    rm(find(s, "Composition condition (Eq. 8)", exact=False))
    tx(s, 5.20, 2.33, 4.15, 0.24, "Ordinary composition (Eq. 8), G_{act}^{[l]} = ρ^{[l]}(G_{pre}^{[l]})", 11.5,
       L.GREY, True)
    set_run(find(s, "Contract composition with bound tightening"), "Tightened composition (evaluated runs)")
    body(s, "Each hidden layer is a contract. Under the input assumption A in of l, the generated C layer must keep "
         "every clamped pre-activation inside G pre: that is Eq. 7, checked by ESBMC on the C code, one query per "
         "neuron block. In ordinary composition, Eq. 8, the post-activation guarantee ReLU of G pre must fit inside "
         "the next assumption.\n\n"
         "Our evaluated runs use verified bound tightening. The same harness also checks a reachable enclosure E. "
         "Python defines the propagated guarantee as ReLU of the intersection, here zero to five, and uses exactly "
         "that as the next assumption; the wider ReLU of G pre is not claimed to fit inside it. This composition "
         "is Python code linking ESBMC-verified checks.\n\n"
         "Each layer obligation can be split into neuron blocks.")


# ---------------------------------------------------------------- slide 16
def s16(s):
    set_run(list(s.shapes)[2], "Hidden endpoints, cuts and output margins · LADC §4, Eqs. 13–15, 17")
    set_run(find(s, "For each j ≠ t", exact=False),
            "For each j ≠ t, ESBMC checks that the same vector a gives yₜ(a) > yⱼ(a), assuming only validated cuts.")
    lead(s, 4.00, "Relational cuts:", " each cut (Eq. 14) is first proved by a separate prefix harness over the "
         "encoded inputs (Eq. 15), then used as an assumption.", L.BLUE)
    edit_notes(s, ("subject to any validated cuts.",
                   "subject to relational cuts that a separate prefix harness has already proved over the encoded "
                   "inputs."),
               ("The experimental setup fixes which networks, input boxes and solver configurations enter the "
                "evaluation.", "Next, the experimental setup."))


# ---------------------------------------------------------------- slide 17
def s17(s):
    tb = next(sh for sh in s.shapes if sh.has_table)
    tb.top = Inches(1.08)
    for r in tb.table.rows:
        r.height = Inches(0.38)
    stats = find(s, "16 model/sample centers", exact=False)
    stats.top = Inches(3.45)
    tx(s, 0.55, 3.77, 8.90, 0.28, "Intel Core Ultra 7 155H  ·  ESBMC 7.11.0  ·  20 GiB memory limit per query",
       12.6, L.INDIGO)
    tx(s, 0.55, 4.07, 8.90, 0.28, "Full loop unwinding with unwinding assertions.", 12.6, L.INDIGO)
    find(s, "Bit-vector SMT backends", exact=False).top = Inches(4.38)
    find(s, "This fixed benchmark suite", exact=False).top = Inches(4.72)
    edit_notes(s, ("The principal setting used two neurons per block and 300 seconds per query.",
                   "The principal setting used two neurons per block and 300 seconds per query, on an Intel Core "
                   "Ultra 7 155H with ESBMC 7.11.0, a 20 GiB memory limit per query and full loop unwinding with "
                   "unwinding assertions."))


# ---------------------------------------------------------------- slide 18
def s18(s):
    tx(s, 0.55, 3.80, 8.90, 0.50,
       ["Raw run status: PARTIAL_VERIFIED; the optional no-saturation check was skipped.",
        "The historical 1/10 deployed-transfer result is a separate, earlier campaign (backup)."], 12, L.GREY)
    edit_notes(s, ("Coverage of all original real inputs by the deployed encoder remains open.",
                   "Coverage of all original real inputs by the deployed encoder remains open. The one-of-ten "
                   "deployed-transfer result comes from an earlier, stricter campaign and is not part of this "
                   "denominator."))


# ---------------------------------------------------------------- slide 19
def s19(s):
    body(s, "All five rows use MNIST 10, sample three, raw radius one quarter. The first two rows are historical "
         "controls from a separate campaign with larger per-query limits: beta zero checks the whole hidden layer at "
         "once, and beta ten is one ten-neuron block. Their runtimes are not a controlled speedup. The bottom three "
         "rows share a 300-second limit, one run each. From five neurons per block to one, the maximum hidden-query "
         "time fell from 68.5 to 2.6 seconds and sampled RSS from 610 to 190 MiB, while ESBMC calls rose from "
         "fourteen to twenty-two.\n\n"
         "The manuscript's Figure 2 repeats this comparison at wider hidden layers.")


def s_fig2(s):
    set_run(list(s.shapes)[0], "Block-Size Trend at Hidden Widths 10, 25 and 100")
    set_run(list(s.shapes)[2], "LADC Fig. 2, reproduced from the accepted manuscript")
    tx(s, 0.55, 0.95, 4.35, 0.26, "(a) Maximum hidden-query time (s), log scale", 12.5, L.INDIGO, True, "c")
    tx(s, 5.10, 0.95, 4.35, 0.26, "(b) Sampled process-tree RSS (MiB)", 12.5, L.INDIGO, True, "c")
    L.picture(s, ASSETS / "ladc_fig2a.png", 0.62, 1.27, h=2.95)
    L.picture(s, ASSETS / "ladc_fig2b.png", 5.10, 1.27, h=2.95)
    tx(s, 0.55, 4.32, 8.90, 0.25, "MNIST sample 3  ·  raw ε = 0.25  ·  one run's maximum per point  ·  300 s "
       "per-query limit", 12.5, L.TEXT)
    tx(s, 0.55, 4.62, 8.90, 0.40, "Same trend at hidden widths 25 and 100; this supports query decomposition within "
       "the evaluated fully connected networks only.", 12.5, L.INDIGO, True)
    L.set_notes(s, "00:00–00:00 · 0 s\n\n"
                "This is Figure 2 of the paper: sample three, raw radius one quarter, one run per point under the "
                "300-second limit. Left, maximum hidden-query time on a log scale; right, sampled process-tree "
                "memory. Hidden widths 10, 25 and 100 show the same trend: smaller blocks give smaller individual "
                "queries. This supports decomposition within these fully connected networks, not unrestricted "
                "scalability.\n\nNext, accuracy and storage of the selected formats.\n\n"
                "Source: LADC Fig. 2, reproduced from the accepted manuscript")


# ---------------------------------------------------------------- accuracy
def s20(s, table2):
    for sh in content(s):
        rm(sh)
    set_run(list(s.shapes)[2], "LADC Table 2 (β = 2, 300 s per query), §5.3 and conclusions")
    rows = [["Network", "Selected Q^{[l]}", "C acc. (%)", "Runtime (s), median [Q1, Q3]"]]
    for r in list(table2.rows)[1:6]:
        c = [x.text for x in r.cells]
        rows.append([c[0], c[3], c[4], c[5]])
    L.table(s, 0.55, 0.98, 8.90, rows, [1.75, 2.35, 1.80, 3.00], row_h=0.36, size=12.5,
            align=["l", "l", "r", "r"], bold_cols=(0,))
    lead(s, 3.20, "Nominal packed-parameter reduction: 59.6–78.4%", " relative to float32.", L.INDIGO).text_frame \
        .paragraphs[0].runs[0].font.size = Pt(15)
    tx(s, 0.55, 3.58, 8.90, 0.26, "Representation estimate: int64_t parameter arrays; deployed RAM, latency and "
       "energy unmeasured.", 12, L.TEXT)
    tx(s, 0.55, 3.88, 8.90, 0.42, "Generated C matched the Python fixed-point reference on all full test splits: "
       "empirical agreement, not formal equivalence.", 12, L.TEXT)
    tx(s, 0.55, 4.36, 8.90, 0.42, "MNIST 100 (784→100→10; Q 12 / 8; 97.70%; 3637.7 s) is a separate exploratory "
       "run on one region, outside the 26-region denominator.", 12, L.GREY)
    body(s, "This is Table 2 of the paper for the five primary networks. Selected widths range from 6 to 15 bits "
         "per layer. Mean full-test accuracy of the generated C runs from 89.00 to 91.31 percent, and median "
         "pipeline runtime from about four seconds on Seeds to about 46 minutes on MNIST 10 by 10. Weighted by "
         "parameter count, the widths imply a nominal packed reduction of 59.6 to 78.4 percent against float32, a "
         "representation estimate, since the backend stores int64_t arrays. The generated C matched the Python "
         "fixed-point reference on every full test split, an empirical check rather than formal equivalence. "
         "MNIST 100 is one exploratory region outside the 26.\n\nHow does this relate to other tools?",
         "LADC Table 2, §5.3 and conclusions")


def s_compare(s):
    set_run(list(s.shapes)[0], "Positioning Against Quadapter and CEG4N")
    set_run(list(s.shapes)[2], "LADC §5.2, Table 3 · Zhang et al. [27] · Matos Jr. et al. [19]")
    tx(s, 0.55, 0.95, 8.90, 0.28, "Corresponding saved MNIST cases at raw ε = 0.25  ·  tool-native outcome / "
       "elapsed wall time", 13, L.INDIGO, True)
    rows = [["Model", "Sample", "PreQ-BMC: encoded C contract", "Quadapter: preimage", "CEG4N: equivalence"],
            ["MNIST 10", "3", "Verified / 117.4 s", "Verified / 6.9 s", "Timeout / 1209.9 s"],
            ["MNIST 25", "2228", "Verified / 571.1 s", "Verified / 6.9 s", "Timeout / 1209.5 s"],
            ["MNIST 25", "3", "Verified / 1174.3 s", "Verified / 6.9 s", "Timeout / 1208.8 s"],
            ["MNIST 25", "9389", "Verified / 1702.4 s", "Verified / 8.0 s", "Timeout / 1222.3 s"]]
    L.table(s, 0.55, 1.35, 8.90, rows, [1.10, 0.80, 2.80, 2.05, 2.15], row_h=0.42, size=12.5,
            align=["l", "r", "l", "l", "l"])
    tx(s, 0.55, 3.62, 8.90, 0.48, "Different properties: generated integer C contract, preimage containment in "
       "the quantization model, top-1 equivalence of float and quantized networks.", 12.5, L.TEXT)
    tx(s, 0.55, 4.12, 8.90, 0.48, "Different budgets and precision searches; Keras/ONNX tensor identity was not "
       "independently established.", 12.5, L.TEXT)
    tx(s, 0.55, 4.62, 8.90, 0.30, "These results position the tools; they do not show superiority.", 13.5,
       L.INDIGO, True)
    L.set_notes(s, "00:00–00:00 · 0 s\n\n"
                "This is Table 3: the four MNIST cases at raw radius one quarter that the three tools ran. PreQ-BMC "
                "verified its encoded C contract in 117 to 1702 seconds. Quadapter verified preimage containment in "
                "seven to eight seconds. CEG4N timed out after about twenty minutes on top-1 equivalence. These are "
                "different properties under different budgets and precision searches, and identity between the "
                "Keras and ONNX models was not independently established. The table positions the tools; it does "
                "not rank them.\n\nNow, what exactly does our guarantee cover?\n\n"
                "Source: LADC §5.2, Table 3 · Zhang et al. [27] · Matos Jr. et al. [19]")


# ---------------------------------------------------------------- limitations, conclusions
def s_limits(s):
    tx(s, 0.55, 4.70, 8.90, 0.34, "Measured: cut validation took 82.3% of recorded ESBMC time, without more verified "
       "regions in the evaluated ablation.", 12, L.GREY)
    edit_notes(s, ("Fourth, relational cuts cost time to select and validate.",
                   "Fourth, relational cuts: validating them took 82.3 percent of recorded ESBMC time, and the "
                   "ablation showed no additional verified regions."))


def s_concl(s):
    for sh in content(s):
        rm(sh)
    items = [("Integration", "Preimage-guided synthesis integrated with bit-precise verification of generated C."),
             ("Verification", "Verified contracts and strict output margins over the 26 configured encoded domains, "
                              "subject to the stated proof assumptions."),
             ("Query cost", "Block-wise decomposition reduced individual verification costs in the reported "
                            "experiments."),
             ("Storage", "Nominal packed-parameter reductions of 59.6%–78.4%.")]
    set_run(list(s.shapes)[2], "LADC §5–§6 · Tables 2–4")
    for k, (head, text) in enumerate(items):
        y = 1.05 + k * 0.95
        tx(s, 0.55, y, 2.01, 0.70, head, 17, L.BLUE, True)
        tx(s, 2.68, y, 6.74, 0.70, text, 16, L.TEXT)
    body(s, "Four conclusions. First, PreQ-BMC integrates preimage-guided synthesis with bit-precise verification "
         "of the generated fixed-point C. Second, contracts and strict output margins verified on all 26 configured "
         "encoded domains, under the stated proof assumptions. Third, block-wise decomposition reduced the cost of "
         "individual queries in the reported experiments. Fourth, the selected formats imply nominal packed-parameter "
         "reductions of 59.6 to 78.4 percent.\n\nThank you; I am happy to take questions.",
         "LADC §5–§6 · Tables 2–4")


# ---------------------------------------------------------------- structure
def insert_after(p, prev, ref):
    s = p.slides.add_slide(ref.slide_layout)
    for k, sh in enumerate(ref.shapes):
        if k < 4 or sh.name == "Section label":
            s.shapes._spTree.append(copy.deepcopy(sh._element))
    lst = p.slides._sldIdLst
    new = lst[-1]
    lst.remove(new)
    idx = [int(e.get("id")) for e in lst].index(prev.slide_id)
    lst.insert(idx + 1, new)
    for e in p.part._element.iter(f"{{{P14}}}sldId"):
        if e.get("id") == str(prev.slide_id):
            c = copy.deepcopy(e)
            c.set("id", str(s.slide_id))
            e.addnext(c)
            break
    else:
        raise AssertionError("section entry not found")
    return s


DUR = [20, 20, 40, 30, 50, 55, 50, 50, 45, 40, 50, 65, 65, 65, 55, 65, 55, 60, 50, 35, 55, 45, 45, 45, 35, 10]
TRIM = {3: " We use the reader to motivate the problem.", 4: " Look at the highlighted connection on the right.",
        7: " This is an illustration, independent of the measurements.", 8: " A tie would fail that requirement."}


def timings(p):
    main = list(p.slides)[:len(DUR)]
    assert "Questions" in "".join(sh.text_frame.text for sh in main[-1].shapes if sh.has_text_frame)
    t = 0
    for n, (s, d) in enumerate(zip(main, DUR), 1):
        text = s.notes_slide.notes_text_frame.text
        if n in TRIM:
            assert text.count(TRIM[n]) == 1, n
            text = text.replace(TRIM[n], "")
        head, rest = text.split("\n\n", 1)
        a, b = t, t + d
        L.set_notes(s, f"{a // 60:02d}:{a % 60:02d}–{b // 60:02d}:{b % 60:02d} · {d} s\n\n{rest}")
        t = b
    assert t <= 1200, t
    return t


def build():
    p = Presentation(SRC)
    S = list(p.slides)
    s12(S[11]); s13(S[12]); s14(S[13]); s16(S[15]); s17(S[16]); s18(S[17]); s19(S[18])
    s20(S[19], next(sh.table for sh in S[30].shapes if sh.has_table))
    s_limits(S[21]); s_concl(S[22])
    s_fig2(insert_after(p, S[18], S[18]))
    s_compare(insert_after(p, S[19], S[19]))
    total = timings(p)
    assert len(p.slides) == 41
    p.save(OUT)
    buf = ["# LADC v12 speaker notes", "", f"Main talk {total // 60}:{total % 60:02d} · 5:00 Q&A. "
           "Backups start on slide 27.", ""]
    for i, s in enumerate(p.slides, 1):
        title = next((sh.text_frame.text for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()
                      and sh.name != "Section label"), "")
        buf += [f"## {i}. {title}", "", s.notes_slide.notes_text_frame.text, ""]
    (ROOT / "SPEAKER_NOTES_V12.md").write_text("\n".join(buf))
    print(OUT, len(p.slides), total)


if __name__ == "__main__":
    build()

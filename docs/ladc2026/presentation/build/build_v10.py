"""LADC v10 = v9 + three final corrections (slides 14, 21, new limitations slide, conclusions). v7–v9 untouched."""
import copy

from pptx import Presentation
from pptx.util import Inches

import ladc_lib as L
from build_v8 import ROOT, SRC, rm, set_run, tx, slide13, slide14
from build_v9 import slide21, lead

OUT = ROOT / "LADC2026_PreQ-BMC_UFAM_v10.pptx"
P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"


def find(s, text, exact=True):
    hits = [sh for sh in s.shapes if sh.has_text_frame
            and (sh.text_frame.text == text if exact else sh.text_frame.text.startswith(text))]
    assert len(hits) == 1, (text, len(hits))
    return hits[0]


def fix14(s):
    set_run(find(s, "Verified bound tightening enabled (replaces Eq. 8)"), "Contract composition with bound tightening")
    rm(find(s, "The same harness also checks", exact=False))
    lead(s, 4.05, "ESBMC (pre-activation):", " checks ẑ^{[l]} ∈ G_{pre}^{[l]} and ẑ^{[l]} ∈ E^{[l]} in the C harness.",
         L.GREEN).width = Inches(4.35)
    lead(s, 4.52, "Python (activation bounds):", " applies ReLU, propagates the box and composes contracts.",
         L.BLUE).width = Inches(4.35)


def fix21(s):
    rm(find(s, "Conceptual illustration, not experimental data"))
    find(s, "Established:", exact=False).text_frame.paragraphs[0].runs[1].text = \
        " Strict class dominance over the assumed integer domain, under the stated proof assumptions."
    find(s, "Remaining obligation:", exact=False).text_frame.paragraphs[0].runs[1].text = \
        " Establish that the encoded input set is contained in the verified domain."
    tf = s.notes_slide.notes_text_frame
    tf.text = tf.text.replace("first item of future work on the final slide", "first limitation on the next slide")


def limitations(p, before):
    """Insert one slide before index `before`, reusing the frame (title, rule, source, number) of that slide."""
    ref = p.slides[before]
    s = p.slides.add_slide(ref.slide_layout)
    for sh in list(ref.shapes)[:4]:
        s.shapes._spTree.append(copy.deepcopy(sh._element))
    frame = list(s.shapes)
    set_run(frame[0], "Limitations and Future Work")
    set_run(frame[2], "LADC §5.3–§6 · soundness and input-coverage audits")
    rows = [["Limitation", "Future work"],
            ["Input-encoding coverage", "Formal real-to-integer robustness transfer"],
            ["Trusted proof components", "Independently checkable certificates; validated arithmetic assumptions"],
            ["Scalability", "Larger networks and adaptive decomposition"],
            ["Relational refinement overhead", "Efficient cut selection and validation"],
            ["Experimental limitations", "Controlled baseline comparisons, repeated measurements, packed storage, "
                                         "embedded deployment evaluation"]]
    L.table(s, 0.55, 1.15, 8.90, rows, [3.05, 5.85], row_h=0.58, size=14, align=["l", "l"], bold_cols=(0,))
    L.set_notes(s, "19:05–19:45 · 40 s\n\n"
                "Five limitations, each with a direction. First, the encoder coverage we just saw: the goal is a formal "
                "transfer from real inputs to the integer domain. Second, the proof trusts components such as the "
                "harness generator, the solver and the int128 bound; checkable certificates and validated arithmetic "
                "assumptions would reduce that trust. Third, scalability to larger networks, with adaptive "
                "decomposition. Fourth, relational cuts cost time to select and validate. Fifth, the evaluation needs "
                "controlled baselines, repeated timings, packed storage and measurements on an embedded target.\n\n"
                "With those limits stated, here are the conclusions.\n\n"
                "Source: LADC §5.3–§6 · soundness and input-coverage audits")
    lst = p.slides._sldIdLst
    new = lst[-1]
    lst.remove(new)
    lst.insert(before, new)
    ref_id = ref.slide_id
    for sec in p.part._element.iter(f"{{{P14}}}sldId"):
        if sec.get("id") == str(ref_id):
            e = copy.deepcopy(sec)
            e.set("id", str(s.slide_id))
            sec.addprevious(e)
            break
    else:
        raise AssertionError("section entry not found")


def conclusions(s):
    set_run(s.shapes[0], "Conclusions")
    rm(find(s, "Next steps"))
    rm(find(s, "Validate encoder coverage", exact=False))
    for sh in s.shapes:
        if sh.has_text_frame and sh.top > Inches(1.0) and sh.top < Inches(5.0):
            sh.top += Inches(0.45)
    L.set_notes(s, "19:45–20:15 · 30 s\n\n"
                "First, we could select formats and establish the generated C contracts for every encoded box in this "
                "dense-network suite. Second, output-neuron blocks kept the most expensive individual hidden query "
                "smaller in the measured MNIST configurations, at the cost of more calls.\n\n"
                "I will stop there and leave the remaining time for questions.\n\n"
                "Source: LADC §5.3–§6 · Tables 2 and 4")


def build():
    p = Presentation(SRC)
    slide13(p.slides[12])
    slide14(p.slides[13])
    slide21(p.slides[20])
    fix14(p.slides[13])
    fix21(p.slides[20])
    agenda = find(p.slides[1], "Conclusions and Future Work")
    set_run(agenda, "Limitations and Conclusions")
    limitations(p, 21)
    conclusions(p.slides[22])
    p.save(OUT)
    print(OUT, len(p.slides))


if __name__ == "__main__":
    build()

"""LADC v11 = v10 + agenda, section labels and seven renamed titles. v10 is read, never written."""
from pptx import Presentation
from pptx.util import Inches

import ladc_lib as L
from build_v8 import ROOT, set_run, tx

SRC = ROOT / "LADC2026_PreQ-BMC_UFAM_v10.pptx"
OUT = ROOT / "LADC2026_PreQ-BMC_UFAM_v11.pptx"

AGENDA = ["Introduction and Motivation", "Theoretical Background", "Related Work", "Proposed Methodology",
          "Experimental Evaluation and Results", "Limitations and Future Work", "Conclusions"]
SECTION = {**{n: AGENDA[0] for n in (3, 4)}, **{n: AGENDA[1] for n in range(5, 11)}, 11: AGENDA[2],
           **{n: AGENDA[3] for n in range(12, 17)}, **{n: AGENDA[4] for n in range(17, 21)},
           21: AGENDA[5], 22: AGENDA[5], 23: AGENDA[6]}
TITLES = {7: "Quantization and Decision Boundaries", 8: "Local Robustness Property",
          12: "PreQ-BMC: Methodology Overview", 14: "Layer-Wise Verification and Contract Composition",
          18: "Encoded-Domain Verification Results", 19: "Impact of Block Size on Verification Cost",
          20: "Accuracy and Nominal Storage Reduction"}


def title_of(s):
    hits = [x for x in s.shapes if x.has_text_frame and x.text_frame.text.strip()
            and abs(x.top - Inches(0.2)) < Inches(0.02) and x.height > Inches(0.6)]
    assert len(hits) == 1, len(hits)
    return hits[0]


def build():
    p = Presentation(SRC)
    slides = list(p.slides)
    agenda = [x for x in slides[1].shapes if x.has_text_frame and x.left == Inches(2.0)]
    assert len(agenda) == 7
    for box, name in zip(agenda, AGENDA):
        set_run(box, name)
    for n, name in TITLES.items():
        set_run(title_of(slides[n - 1]), name)
    for n, name in SECTION.items():
        title_of(slides[n - 1])  # every labelled slide has the standard title frame
        lab = tx(slides[n - 1], 0.55, 0.06, 6.0, 0.20, name.upper(), 9, L.GREY, True)
        lab.name = "Section label"
    assert len(p.slides) == 39
    p.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()

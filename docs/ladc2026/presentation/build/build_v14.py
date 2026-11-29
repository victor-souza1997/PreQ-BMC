"""LADC v14 = v13 + four targeted corrections (slides 4, 10, 13, 22). v13 is read, never written."""
import copy

from pptx import Presentation
from pptx.util import Inches, Pt

import ladc_lib as L
from build_v8 import ROOT, rm, set_run, tx
from build_v9 import lead
from build_v10 import find

SRC = ROOT / "LADC2026_PreQ-BMC_UFAM_v13.pptx"
OUT = ROOT / "LADC2026_PreQ-BMC_UFAM_v14.pptx"


def notes_replace(slide, old, new):
    text = slide.notes_slide.notes_text_frame.text
    assert text.count(old) == 1, old
    L.set_notes(slide, text.replace(old, new))


def s4(s):
    find(s, "This study keeps", exact=False).top = Inches(4.04)
    lead(s, 4.50, "Research objective:", " synthesize layer-specific fixed-point formats while formally checking "
         "whether the generated C implementation preserves the required classification property.", L.INDIGO)
    notes_replace(s, "Its weight is 0.30", "Our objective is to synthesize layer-specific fixed-point formats while "
                  "formally checking whether the generated C implementation preserves the required classification "
                  "property. In the illustration, the highlighted weight is 0.30")


def s10(s):
    box = find(s, "Search the modeled C executions for  A ∧ ¬G")
    r = box.text_frame.paragraphs[0].runs[0]
    r.text = "Search the modeled C executions for  A ∧ C"
    sub = copy.deepcopy(r._r)
    sub.find(L.qn("a:t")).text = "k"
    sub.find(L.qn("a:rPr")).set("baseline", "-25000")
    tail = copy.deepcopy(r._r)
    tail.find(L.qn("a:t")).text = " ∧ ¬G"
    r._r.addnext(sub)
    sub.addnext(tail)
    tx(s, 0.55, 1.88, 8.85, 0.28, "A: input assumptions  ·  C_{k}: bounded C execution constraints  ·  "
       "G: verification property", 13, L.GREY)
    notes_replace(s, "The solver searches for an execution satisfying the assumption and violating the guarantee.",
                  "The query conjoins three parts: A, the input assumptions; C k, the constraints of the C execution "
                  "unwound up to bound k; and the negated property G. The solver searches for an execution "
                  "satisfying the assumption and violating the guarantee.")


def s13(s):
    rm(find(s, "Error budget δ", exact=False))
    lead(s, 4.55, "Error budget δ^{[l]}:", " guides candidate-format selection; it does not establish robustness by "
         "itself.", L.AMBER).height = Inches(0.26)
    tx(s, 0.55, 4.82, 8.90, 0.26, "P^{[l]} and p^{±} are real-valued; the contract checked by ESBMC is an integer box "
       "at scale 2^{F[l]}.", 13, L.TEXT)
    notes_replace(s, "The budget only filters candidates; it proves nothing by itself.",
                  "The budget guides the choice of format; it does not establish robustness by itself. Note that the "
                  "preimage and its bounds p minus and p plus are real values, whereas the contract that ESBMC checks "
                  "is an integer box at the layer's scale.")


def s22(s):
    sub = find(s, "Corresponding saved MNIST cases", exact=False).text_frame.paragraphs[0].runs[0]
    assert "verification outcome" in sub.text
    sub.text = sub.text.replace("verification outcome", "reported verification outcome")
    table = next(sh.table for sh in s.shapes if sh.has_table)
    for row in list(table.rows)[1:]:
        run = row.cells[2].text_frame.paragraphs[0].runs[0]
        assert run.text.startswith("Verified / "), run.text
        run.text = run.text.replace("Verified", "Contracts verified")
    notes_replace(s, "PreQ-BMC verified its encoded C contract in 117 to 1702 seconds.",
                  "PreQ-BMC verified its encoded C contracts in 117 to 1702 seconds; we label this Contracts "
                  "verified because the raw pipeline status was PARTIAL_VERIFIED.")


def build():
    p = Presentation(SRC)
    S = list(p.slides)
    s4(S[3]); s10(S[9]); s13(S[12]); s22(S[21])
    assert len(p.slides) == 41
    p.save(OUT)
    print(OUT, len(p.slides))


if __name__ == "__main__":
    build()

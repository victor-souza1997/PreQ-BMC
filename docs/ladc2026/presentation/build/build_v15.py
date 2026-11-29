"""LADC v15 = edited v14 on disk + targeted corrections. v13 and v14 are read, never written.

The v14 PPTX was re-saved after build_v14 by another editor: one layout carries an unescaped '&'
(invalid XML) and backup slide 37 (initial robustness evaluation) was removed. The loader repairs the
XML in memory; the missing backup is restored from v13 so the deck keeps 41 slides.
"""
import copy
import io
import re
import zipfile

from pptx import Presentation
from pptx.util import Inches

import ladc_lib as L
from build_v8 import ROOT, rm, set_run, tx, math
from build_v10 import find, P14

SRC = ROOT / "LADC2026_PreQ-BMC_UFAM_v14.pptx"
V13 = ROOT / "LADC2026_PreQ-BMC_UFAM_v13.pptx"
OUT = ROOT / "LADC2026_PreQ-BMC_UFAM_v15.pptx"
BAD_AMP = re.compile(r"&(?!(amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)")


def load_repaired(path):
    buf = io.BytesIO()
    with zipfile.ZipFile(path) as zi, zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            data = zi.read(it.filename)
            if it.filename.endswith((".xml", ".rels")):
                data = BAD_AMP.sub("&amp;", data.decode("utf-8")).encode("utf-8")
            zo.writestr(it, data)
    buf.seek(0)
    return Presentation(buf)


def notes_replace(slide, old, new):
    text = slide.notes_slide.notes_text_frame.text
    assert text.count(old) == 1, old
    L.set_notes(slide, text.replace(old, new))


def first_run(slide, text):
    return find(slide, text, exact=False).text_frame.paragraphs[0].runs[0]


# ---------------------------------------------------------------- slide 13
def s13(s):
    p_eq = find(s, "P[l] ⊆ (f[l+1:L])−1(O)")
    p_eq.width = Inches(3.30)
    rm(find(s, "T[l] = [p", exact=False))
    math(s, 3.85, 4.12, 5.60, 0.36, "T̂^{[l]} = [⌊S p^{−}⌋ + δ^{[l]}, ⌈S p^{+}⌉ − δ^{[l]}]  (Eq. 11, integer units)",
         16)
    rm(find(s, "P[l] and p± are real-valued", exact=False))
    tx(s, 0.55, 4.82, 8.90, 0.26, "p^{±} real, S = 2^{F[l]}, δ^{[l]} integer; outward rounding does not by itself "
       "imply containment in P^{[l]}.", 11.5, L.TEXT)
    notes_replace(s, "and deflates the preimage to the target T of Eq. 11.",
                  "and deflates the preimage to the target T of Eq. 11. The units matter: the preimage bounds p minus "
                  "and p plus are real, so they are first scaled by S, two to the F, and rounded outwards to integers; "
                  "only then is the integer budget delta added or subtracted.")
    notes_replace(s, "Note that the preimage and its bounds p minus and p plus are real values, whereas the contract "
                     "that ESBMC checks is an integer box at the layer's scale.",
                  "Outward rounding makes the integer box slightly larger than the scaled preimage, so membership in "
                  "it does not by itself imply real-valued containment in P of l.")


# ---------------------------------------------------------------- slide 29
def s29(s):
    rm(find(s, "T[l] = [ p", exact=False))
    tx(s, 0.45, 2.45, 9.10, 0.45, "T̂^{[l]} = [ ⌊S^{[l]} p^{−}⌋ + δ^{[l]},  ⌈S^{[l]} p^{+}⌉ − δ^{[l]} ]   (Eq. 11 in integer "
       "units; p^{±} real)", 15, L.TEXT)
    old = find(s, "First term: weight quantization.", exact=False)
    first = old.text_frame.paragraphs[0].runs[0].text
    rm(old)
    tx(s, 0.45, 3.10, 9.10, 2.00, [
        first,
        "Implementation: P̂^{[l]} = [⌊S^{[l]} p^{−}⌋, ⌈S^{[l]} p^{+}⌉] (outward). If T̂^{[l]} is nonempty, "
        "T̂^{[l]} ⊕ [−δ^{[l]}, δ^{[l]}] = P̂^{[l]} in exact integer arithmetic; empty in any coordinate ⇒ reject the "
        "candidate.",
        "The harness asserts ẑ^{[l]} ∈ T̂^{[l]} ⊕ [−δ^{[l]}, δ^{[l]}]. Because P̂^{[l]} ⊇ S^{[l]}·P^{[l]}, this check "
        "alone does not imply ẑ^{[l]} / S^{[l]} ∈ P^{[l]}.",
    ], 13, L.TEXT, anchor="t")
    L.set_notes(s, s.notes_slide.notes_text_frame.text + " The preimage bounds are real; the implementation scales "
                "them by S and rounds outwards before subtracting the integer budget, so the paper's Eq. 11 is "
                "evaluated in integer units. Outward rounding enlarges the box, so an integer check does not by itself "
                "imply real-valued containment in the preimage.")


# ---------------------------------------------------------------- restore backup 37 from v13
def restore_backup(p, src_slide, after):
    s = p.slides.add_slide(after.slide_layout)
    for sh in src_slide.shapes:
        s.shapes._spTree.append(copy.deepcopy(sh._element))
    L.set_notes(s, src_slide.notes_slide.notes_text_frame.text)
    lst = p.slides._sldIdLst
    new = lst[-1]
    lst.remove(new)
    idx = [int(e.get("id")) for e in lst].index(after.slide_id)
    lst.insert(idx + 1, new)
    for e in p.part._element.iter(f"{{{P14}}}sldId"):
        if e.get("id") == str(after.slide_id):
            c = copy.deepcopy(e)
            c.set("id", str(s.slide_id))
            e.addnext(c)
            break
    # the re-saved v14 has no section list; nothing to update in that case


def build():
    p = load_repaired(SRC)
    S = list(p.slides)
    assert len(S) == 40, len(S)
    old13 = list(Presentation(V13).slides)[36]
    assert "initial robustness evaluation" in old13.shapes[0].text_frame.text
    s13(S[12])
    s29(S[28])
    first_run(S[7], "Require a strict win throughout the box").text = "Require strict class dominance"
    first_run(S[11], "Original integration:").text = "Proposed approach:"
    set_run(find(S[21], "Positioning Against Quadapter and CEG4N"), "Comparison with Quadapter and CEG4N")
    set_run(find(S[34], "Backup · What did the relational cuts add?"), "Backup · Relational Cut Ablation")
    cell = next(sh.table for sh in S[35].shapes if sh.has_table).cell(1, 3).text_frame.paragraphs[0].runs[0]
    assert cell.text == "4 Verified, 117–1702 s", cell.text
    cell.text = "4 cases with verified contracts, 117–1702 s"
    restore_backup(p, old13, S[35])
    assert len(p.slides) == 41
    p.save(OUT)
    print(OUT, len(p.slides))


if __name__ == "__main__":
    build()

"""LADC v13 = v12 + targeted terminology changes. v12 is read, never written."""
import re

from pptx import Presentation

import ladc_lib as L
from build_v8 import ROOT

SRC = ROOT / "LADC2026_PreQ-BMC_UFAM_v12.pptx"
OUT = ROOT / "LADC2026_PreQ-BMC_UFAM_v13.pptx"
QUAL = "The baseline and single-block experiments were conducted separately, using different verification time limits."

# (slide number, old, new); applied to slide runs, table cells and notes; each must occur at least once.
EDITS = [
    (14, " · implementation soundness audit", ""),
    (17, "Measured campaign · ", ""),
    (18, "Measured campaign · ", ""),
    (18, "frozen cohort summaries", "experimental results"),
    (18, "The historical 1/10 deployed-transfer result is a separate, earlier campaign (backup).",
     "The 1/10 result of the initial robustness evaluation comes from a separate, earlier experiment (backup)."),
    (18, "comes from an earlier, stricter campaign", "comes from the initial robustness evaluation, an earlier "
                                                     "experiment with a stricter criterion,"),
    (19, "Campaign", "Configuration"),
    (19, "The historical controls used different per-query limits. Compare β = 5, 2 and 1 at 300 s.", QUAL),
    (19, "The first two rows are historical controls from a separate campaign with larger per-query limits",
     "The first two rows are earlier baseline experiments, conducted separately with larger per-query limits"),
    (19, "The bottom three rows share a 300-second limit",
     "The bottom three rows, the block-size evaluation, share a 300-second limit"),
    (22, "tool-native outcome", "verification outcome"),
    (23, " · input-coverage audit", ""),
    (24, " · soundness and input-coverage audits", ""),
    (34, "The 900 s and 1200 s controls come from a different campaign: their runtime ratio to the matrix runs is "
         "not a controlled speed-up.",
     QUAL + " Their runtime ratio to the block-size evaluation is not a controlled speed-up."),
    (34, "Both whole-layer controls completed. The campaigns do not support",
     "Both earlier baseline experiments completed. The separate experiments do not support"),
    (35, "paired ablation and completed-matrix ESBMC accounting", "paired ablation and ESBMC time over the "
                                                                   "experimental runs"),
    (35, "in the completed matrix", "across the experimental runs"),
    (35, "across the completed matrix", "across the experimental runs"),
    (37, "Backup · The historical deployed-transfer campaign", "Backup · The initial robustness evaluation"),
    (37, " · chronology from the project’s paper/slide audit", ""),
    (37, "The audit locates these observations in an earlier pipeline revision.",
     "These observations come from an earlier pipeline revision."),
]
ROWS19 = ["Baseline", "Single block", "5-neuron blocks", "2-neuron blocks", "1-neuron blocks"]


def runs(slide):
    for sh in slide.shapes:
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                yield from p.runs
        if sh.has_table:
            for row in sh.table.rows:
                for c in row.cells:
                    for p in c.text_frame.paragraphs:
                        yield from p.runs


def build():
    p = Presentation(SRC)
    S = list(p.slides)
    for n, old, new in EDITS:
        s, hit = S[n - 1], 0
        for r in runs(s):
            if old in r.text:
                r.text, hit = r.text.replace(old, new), hit + 1
        notes = s.notes_slide.notes_text_frame.text
        if old in notes:
            L.set_notes(s, notes.replace(old, new))
            hit += 1
        assert hit, (n, old)
    table = next(sh.table for sh in S[18].shapes if sh.has_table)
    for row, name in zip(list(table.rows)[1:], ROWS19):
        row.cells[0].text_frame.paragraphs[0].runs[0].text = name
    left = re.compile(r"historical|300 s sweep|campaign|cohort|completed matrix|tool-native|\baudit", re.I)
    for i, s in enumerate(S, 1):
        vis = " ".join(r.text for r in runs(s))
        assert not left.search(vis), (i, left.search(vis).group(0))
    p.save(OUT)
    print(OUT, len(p.slides))


if __name__ == "__main__":
    build()

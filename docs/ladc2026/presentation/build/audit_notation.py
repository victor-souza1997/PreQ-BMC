"""Audit: every equation-bearing slide ends its notes with the notation section; every listed symbol key occurs
in the slide text; every math glyph on the slide is explained. Usage: python build/audit_notation.py deck.pptx"""
import sys
from pptx import Presentation
sys.path.insert(0, __import__("os").path.dirname(__file__))
from eq_notation import HEADING

GLYPHS = ["∀", "∈", "⊆", "∧", "⋀", "¬", "⊕", "≠", "⇔", "⇒", "←", "∩", "≡", "⊤", "Σ", "⌈", "⌊", "ε", "ζ", "δ", "β",
          "ρ", "Ψ", "Φ", "ŷ", "ẑ", "â", "Ŵ", "b̂", "N̂", "x̂", "X̂", "≤", "RHAZ", "satQ", "L∞", "Ain", "Gpre", "Gact", "P[l]",
          "T[l]", "Q[l]"]
SKIP_TEXT = ("J. V. L. de Souza et al.",)


def slide_text(sl):
    out = []
    for sh in sl.shapes:
        if sh.has_text_frame:
            t = sh.text_frame.text
            if not t.startswith(SKIP_TEXT):
                out.append(t)
        if getattr(sh, "has_table", False) and sh.has_table:
            out += [c.text for r in sh.table.rows for c in r.cells]
        if getattr(sh, "has_chart", False) and sh.has_chart:
            ch = sh.chart
            for ax in (ch.category_axis, ch.value_axis):
                if ax.has_title:
                    out.append(ax.axis_title.text_frame.text)
    return "\n".join(out)


def parse(notes):
    if HEADING not in notes:
        return None, None
    head, tail = notes.split(HEADING, 1)
    entries = [l[2:] for l in tail.strip().splitlines() if l.startswith("- ")]
    return head, entries


def main(path):
    sys.path.insert(0, ".")
    from eq_notation import EQREF
    prs = Presentation(path)
    problems, rows = [], []
    for n, sl in enumerate(prs.slides, 1):
        text = slide_text(sl)
        notes = sl.notes_slide.notes_text_frame.text if sl.has_notes_slide else ""
        head, entries = parse(notes)
        glyphs = [g for g in GLYPHS if g in text]
        if entries is None:
            rows.append((n, "-", len(glyphs), ""))
            if glyphs:
                problems.append(f"slide {n}: math glyphs {glyphs} but no notation section")
            continue
        tail = notes.split(HEADING, 1)[1]
        if any(not l.startswith("- ") for l in tail.strip().splitlines()):
            problems.append(f"slide {n}: notation section is not the last section")
        syms = " ".join(e.split(":", 1)[0] for e in entries)
        missing = [g for g in glyphs if g not in syms and g not in tail]
        # map plain-text glyph keys to the display forms used in the notes
        alias = {"Ain": "A_in", "Gpre": "G_pre", "Gact": "G_act", "P[l]": "P^[l]", "T[l]": "T^[l]", "Q[l]": "Q^[l]",
                 "satQ": "sat_Q"}
        missing = [g for g in missing if alias.get(g, "\0") not in tail]
        if missing:
            problems.append(f"slide {n}: glyphs on slide not explained: {missing}")
        rows.append((n, len(entries), len(glyphs), ""))
    # keys: listed symbols must occur on their slide
    fn_by_slide = {}
    import re
    for n, sl in enumerate(prs.slides, 1):
        notes = sl.notes_slide.notes_text_frame.text if sl.has_notes_slide else ""
        for fn, ref in EQREF.items():
            if notes.endswith("\n".join(f"- {a}: {c}" for a, _, c in ref)):
                fn_by_slide[n] = fn
    for n, fn in fn_by_slide.items():
        text = slide_text(prs.slides[n - 1])
        for sym, key, _ in EQREF[fn]:
            if key and key not in text:
                problems.append(f"slide {n} ({fn}): listed symbol {sym!r} (key {key!r}) not found on the slide")
    print("slide  entries  glyphs")
    for r in rows:
        print(f"{r[0]:5d}  {str(r[1]):>7}  {r[2]:6d}")
    print(f"\n{len(fn_by_slide)} slides with notation sections")
    print("PROBLEMS:" if problems else "No problems found.")
    for p in problems:
        print(" -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

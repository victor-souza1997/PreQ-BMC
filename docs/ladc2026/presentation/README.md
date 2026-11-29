# LADC 2026 talk: Preimage-Guided Bit-Precise Verification of Fixed-Point QNNs

| File | What it is |
|---|---|
| [LADC v7 PowerPoint](LADC2026_PreQ-BMC_UFAM_v7.pptx) and [matching PDF](LADC2026_PreQ-BMC_UFAM_v7.pdf) | **Active main-track version.** 23 main slides, 20:00 plus 5:00 Q&A. [Speaker notes](SPEAKER_NOTES_V7.md) and [final corrections](CHANGELOG_V7.md). |
| [LADC v6 PowerPoint](LADC2026_PreQ-BMC_UFAM_v6.pptx) and [matching PDF](LADC2026_PreQ-BMC_UFAM_v6.pdf) | Previous version. 23 timed slides, 20:00, then 5:00 Q&A with 12 backups. [Speaker notes](SPEAKER_NOTES_V6.md) and [v5-to-v6 changes](CHANGELOG_V6.md). |
| [LADC v5 PowerPoint](LADC2026_PreQ-BMC_UFAM_v5.pptx) and [matching PDF](LADC2026_PreQ-BMC_UFAM_v5.pdf) | Prior version. 21 timed slides, 20:00, then 5:00 Q&A with 12 backups. |
| [Speaker notes](SPEAKER_NOTES_V5.md) and [storyboard](STORYBOARD_V5.md) | Presenter narration, transitions, timing, visuals and source by slide. |
| [Revision audit](revision_audit.md), [scientific evidence](EVIDENCE_V5.md) and [open issues](OPEN_ISSUES_V5.md) | V4 object mapping, manuscript checks, scope and review results. |
| [Asset register](asset_sources.md), [editable diagram sources and vectors](assets/diagrams_v5/) and [contact sheet](CONTACT_SHEET_V5.jpg) | Sources, licensing and visual review. |
| `LADC2026_PreQ-BMC_UFAM_v4_AE.pptx` / `.pdf` | Previous: Assertion–Evidence main-track deck (22 main slides). Notes `SPEAKER_NOTES_V4.md`; reviews `ASSERTION_EVIDENCE_REVIEW.md`, `SOUNDNESS_AUDIT.md`, `PAPER_SLIDE_INCONSISTENCIES.md`; changes `CHANGELOG_V4.md`. |
| `LADC2026_PreQ-BMC_UFAM_math_review_v3.pptx` / `.pdf` | Previous: notation slide, corrected notation, notation references in the notes. Notes `SPEAKER_NOTES_MATH_V3.md`; audit `MATHEMATICAL_AUDIT_LADC2026.md`, `PAPER_INCONSISTENCIES_LADC2026.md`, `NOTATION_GLOSSARY_LADC2026.md`, `CHANGELOG_MATH_V3.md`. |
| `LADC2026_PreQ-BMC_UFAM_context_v2.pptx` / `.pdf` | Previous: main-track deck with the reworked motivation and background (21 main slides). Notes: `SPEAKER_NOTES_CONTEXT_V2.md`; changes: `CONTEXT_SLIDES_CHANGELOG.md`. |
| `LADC2026_PreQ-BMC_UFAM_maintrack.pptx` | Previous (v2): main-track talk, 20 min. 19 main slides + 13 backup + references. Speaker notes are in Presenter View. |
| `LADC2026_PreQ-BMC_UFAM_maintrack.pdf` | PDF export (LibreOffice on Windows), for review. |
| `LADC2026_maintrack_changes.md` | What changed from v1 to v2. |
| `LADC2026_PreQ-BMC_UFAM_final.pptx` / `.pdf` | v1: the 15-minute version (also in `versions/v1/`). |
| `SPEAKER_NOTES_LADC2026.md` | Narration, timing, main result and "if asked" notes per slide (generated with the deck). |
| `QA_PREPARATION_LADC2026.md` | Expected questions with answers drawn from the paper and run records. |
| `PRESENTATION_REVIEW_LADC2026.md` | Critical review, paper-level inconsistencies, number provenance. |
| `build/` | `build_deck.py` (slides + notes) and `ladc_lib.py` (helpers adapted from the SBESC deck). |
| `data/` | CSVs behind the charts and backup tables, copied from `docs/LADC_2026/results_revision/generated/` on the external disk. |
| `assets/ufam_logo.png`, `assets/sbc_logo.png` | UFAM coat of arms (LADC Beamer package) and SBC logo (`Desktop/Estudar/sbc - logo.png`). |
| `CHANGELOG_LADC2026.md` | What changed from v1 to final. |
| `versions/` | `v0_20261122` (first draft), `v1` (15-minute final, with its builder), `v2` (main track). |

Rebuild **v6** with `python build/build_v6.py` from this directory, then export the v6 PowerPoint to PDF with LibreOffice Impress.

Rebuild **v5** with `python build/build_v5.py` from this directory (python-pptx, lxml and Pillow). The v5 builder reads the edited v4, the timed notes and the frozen CSVs. It generates the editable PPTX, storyboard, draw.io sources and SVGs. Export the resulting PPTX to PDF with LibreOffice Impress.

Historical **v4** build command (writes v4): `python build/build_deck.py` from this folder. The GCCE template
(`docs/ssv2026/Powering_AI_at_the_Edge_GCCE_2026_Original_Template.pptx`) is only read, for slide size, theme and
its blank layout; none of its logos are carried over. Rebuilding writes the v4_AE pptx and `SPEAKER_NOTES_V4.md`; `python build/audit_notation.py <deck>` checks the notation notes.

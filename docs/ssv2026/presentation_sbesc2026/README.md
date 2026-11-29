# SBESC 2026 SSV talk: "Verified Edge AI for Android Automotive"

| File | What it is |
|---|---|
| `SBESC2026_SSV_PreQ-BMC_v8_AE.pptx` | The talk. It is editable, 16:9, and uses the GCCE template's layouts, palette and logos. The speaker notes for each slide appear in PowerPoint's Presenter View. |
| `SBESC2026_SSV_PreQ-BMC_v8_AE.pdf` | PDF export, rendered with LibreOffice, for checking. |
| `SPEAKER_NOTES_SSV_V8.md`, `QA_PREPARATION_SSV_V8.md`, `ASSERTION_EVIDENCE_REVIEW_SSV.md`, `CHANGELOG_SSV_V8.md` | v8 notes, Q&A, assertion–evidence review and changelog. v8 is built by `build/build_v8_ae.py` from v7. |
| `SPEAKER_NOTES_V6.md` | Speaker notes for v6 (goal, time, what to say, the sentence to remember, depth for questions). |
| `CHANGELOG_V6.md` | What changed in v6, and why. |
| `slide_evidence.md` | The source and evidence level of every number on the slides. |
| `diagrams/*.drawio` | Editable draw.io versions of the six diagrams. On the slides, the same diagrams are native PowerPoint shapes. |
| `data/*.csv` | The data behind the charts and tables. |
| `build/` | The generator: `build_deck.py` and `deck_lib.py`, plus `prepare_assets.py` (logo extraction) and `render.sh` (preview). |
| `figures/` | The source PDFs of the paper's Fig. 1 (pipeline) and Fig. 2 (vertical), plus the horizontal Fig. 2 (`build/plot_vim3_horizontal.py`). |
| `CODEX_CRITICAL_REVIEW.md`, `CODEX_REVIEW_RESPONSES.md` | External critical review of v3, and the point-by-point response that produced v4. |
| `assets/` | The logos and title photo, cropped from the template. |

**Structure.** There are 18 main slides, planned for 15:00. Ten backup slides and one references slide follow. Version history is in `CHANGELOG.md`; earlier versions are frozen under `versions/`. The Q&A preparation is in `qa_preparation/`. The deck uses PowerPoint sections: Title, Motivation, Related work and contribution, Method, Evaluation, Conclusions, Backup, References.

## Editing

- **Small changes.** Edit the `.pptx` directly. Everything on the slides is editable: text boxes, shapes, connectors, tables, and charts. To change a chart's data, right-click it and choose Edit Data.
- **Regenerating the deck.** To start a new version, copy the current files to `versions/`, then bump `VERSION` in `build_deck.py`. Running the build again **overwrites** the current version's `.pptx`, `diagrams/` and `notes/speaker_notes.md`. If you have hand-edited the `.pptx`, make further changes there, or port your edits into `build_deck.py` first.

```bash
python -m venv .venv && .venv/bin/pip install python-pptx lxml Pillow
.venv/bin/python build/build_deck_v6.py              # writes the v6 pptx, diagrams, SPEAKER_NOTES_V6.md
build/render.sh /path/to/soffice render/             # optional: PDF + PNG preview of the current version
```

`build_deck.py` reads the template from `../Powering_AI_at_the_Edge_GCCE_2026_Original_Template.pptx`. It only reads it and never modifies it.

## Items to check before the talk

- **Presenter.** The title slide lists all authors with equal weight. If you want the presenter highlighted, change their color.
- **Venue label.** The label reads "SBESC 2026 · SSV". Replace it with the official event or track name, and add any SBESC logo the organizers require.
- **Numbers.** The figures follow the final camera-ready PDF, version (10), dated 2026-11-14.
- **Fonts.** The text font is Arial. Equations use Cambria; both fonts come with Office.

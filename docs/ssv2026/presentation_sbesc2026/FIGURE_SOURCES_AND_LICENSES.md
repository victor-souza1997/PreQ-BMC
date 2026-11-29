# Figure sources and licenses — v8_AE

No external image was downloaded or embedded. All new figures are editable PowerPoint shapes or native charts built from verified numbers.

| v8 slide | Figure | Source | Type | Licence / attribution |
|---|---|---|---|---|
| 1, 21 | Building photo, Samsung and Sidia logos | GCCE 2026 template supplied by the authors' institution | Raster, from the template | Institutional assets; used with the same identity |
| all | Sidia symbol (upper right) | `C:\Users\victo\Desktop\sidia_symbol.png`, added by the user in v7 | Raster | Institutional asset |
| 3, 5 | GTSRB test image 06267, resized to 32×32 | GTSRB [15] official test set (`data/gtsrb/Final_Test/Images/06267.ppm`), resized with the encoder's own nearest-centre map | Raster, generated | Public research benchmark; cited [15] on the references slide. Confirm any venue rule on dataset images |
| 4 | Fixed-point tie example | Authors' own arithmetic | Editable text | — |
| 6 | Toy network; interval vs relation ranges | **Adapted** from H. Zhang, ECE598HZ lecture 7 (bound propagation) [16]. The figure was redrawn here; nothing was copied | Editable shapes (`diagrams/v8_intervals.drawio`) | Attribution on the slide ("Illustrative example adapted from H. Zhang's … lecture notes [16]") and in the references |
| 7 | ESBMC harness and outcome flow | Authors' own. The harness was actually run with ESBMC 7.11 (`data/esbmc_demo/demo_assume.c`, `demo_assume77.c`) | Editable shapes and text (`diagrams/v8_smt.drawio`) | — |
| 8 | CROWN → ESBMC → composition pipeline | Authors' own, from the implementation (`crown_chain_v2`, checker, composition) | Editable shapes (`diagrams/v8_pipeline.drawio`) | CROWN cited as Zhang et al., NeurIPS 2018 [8] |
| 10 | PreQ-BMC workflow | Paper Fig. 1 (camera-ready) | Raster at 300 dpi from `figures/paper_fig1_pipeline.pdf` | Authors' own figure |
| 11 | Box/chain stages and composition rules | Authors' own | Editable shapes (`diagrams/proof_stages.drawio`) | — |
| 14 | RQ1 stacked bars | Paper Table III / `data/rq1_outcomes.csv` | Native chart | — |
| 15 | Chain-stage summed hours | Paper Table IV (42,541 s and 73,714 s) | Native chart | — |
| 16 | Accuracy, latency, RSS | Paper Fig. 2 / `data/rq3_board.csv` | Native charts | — |
| 17 | Assembly listing | `objdump` of the board binaries (`output/ssv_camera_ready_20261104/loops.txt`) | Text | — |

## External references consulted, not reproduced

- **CROWN paper.** Zhang et al., *Efficient Neural Network Robustness Certification with General Activation Functions*, NeurIPS 2018. https://proceedings.neurips.cc/paper_files/paper/2018/file/d04863f100d59b3eb688a11f95b0ae60-Paper.pdf. Used for the description of CROWN only.
- **Lecture notes.** H. Zhang, ECE598HZ lecture notes (local copies in `Desktop/Estudar`: Lecture-2, Week-2-2, Week-4-1). They are the source of the interval example.
- **Other URLs in the request.** The ESBMC documentation, the Assertion–Evidence tutorial, the VALSE CROWN slides and neural-network-verification.com were **not fetched in this session**. The ESBMC wording on slide 7 is based on the actual tool run and on ESBMC's documented BMC/SMT workflow. Before publishing the slides, follow the links to confirm the wording if desired.

## Added in v9 draft

| v9 slide | Figure | Source | Licence / attribution |
|---|---|---|---|
| 4 | Stop sign with black and white stickers | Eykholt et al., *Robust Physical-World Attacks on Deep Learning Visual Classification*, CVPR 2018, Fig. 1 (right). Extracted unmodified from arXiv:1707.08945v5 (`figures/sources/Eykholt2018_arXiv1707.08945v5.pdf`); saved as `assets/eykholt2018_fig1_right_stickers.png` | arXiv non-exclusive distribution licence; reproduced for academic illustration with on-slide citation and reference [17]. **Confirm reuse with co-authors or the venue** |
| 4 | Clean Stop sign | GTSRB test image 00251 (`data/gtsrb/Final_Test/Images/00251.ppm`) | Public benchmark [15]; a different photo from the attacked sign, labelled as such |
| 4, 7 | Small network icon | Drawn with editable shapes | — |
| 7 | Region / scores diagram | Editable shapes; image 06267 as in v8 | — |
| 8 | Neuron arithmetic chain | Editable shapes (`diagrams/v9_c_arith.drawio`), from `c_qnn_generator.py` | — |
| 10 | ReLU and its linear bounds | Native PowerPoint XY chart computed from exact values (l = −1, u = 2) | Concept from Zhang et al., NeurIPS 2018 [8]; plot is original |
| 11 | Forward/backward propagation | Editable shapes (`diagrams/v9_crown_back.drawio`) | Concept from [8] and the lecture notes [16] |
| 13 | CROWN → ESBMC pipeline | Editable shapes (`diagrams/v9_combine.drawio`) | — |
| 14 | Harness excerpts | Text from `src/verification/crown_chain_v2.py` (`render_relu_class_lemmas`, `_render_affine`) | Authors' own code |

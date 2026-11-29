"""Controlled LADC v6 revision. Edit the saved v5 objects and restore the v4 agenda."""
from copy import deepcopy
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches

import ladc_lib as L
from build_v5 import load_baseline, t

ROOT = Path(__file__).resolve().parents[1]
STEM = "LADC2026_PreQ-BMC_UFAM"
# Original slide number, or the name of a new slide, then its v6 title and slot.
TALK = [
    (1, "Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural Networks", 20),
    ("agenda", "Agenda", 20),
    (2, "Embedded Inference Under Resource Constraints", 55),
    (3, "Model Compression for Embedded Inference", 45),
    (4, "Fixed-Point Quantization", 60),
    (5, "Fixed-Point Layer Arithmetic in C", 65),
    (6, "Effect of Weight Quantization on the Decision Boundary", 55),
    (7, "Local Robustness and Strict Class Dominance", 65),
    (8, "Implementation-Level Verification", 65),
    (10, "SMT-Based Bounded Model Checking", 50),
    ("related", "Related Work", 55),
    (9, "PreQ-BMC Methodology", 65),
    (11, "Preimage-Guided Format Selection", 50),
    (12, "Layer Contract Composition", 70),
    (13, "Block-Wise Verification of Hidden Layers", 60),
    (14, "Hidden-Layer and Output Verification Obligations", 60),
    (15, "Experimental Setup", 50),
    (16, "The C contracts held on all 26 encoded boxes", 55),
    (17, "Smaller blocks lowered the largest hidden query", 80),
    (18, "Test Accuracy and Nominal Parameter Storage", 55),
    (19, "Scope of the Encoded-Domain Guarantee", 45),
    (20, "Conclusions and Future Work", 45),
    (21, "Thank you. Questions?", 10),
]
SECTIONS = [
    ("Introduction and Motivation", 3, 4),
    ("Background", 5, 10),
    ("Related Work", 11, 11),
    ("Proposed Methodology", 12, 16),
    ("Experimental Evaluation", 17, 17),
    ("Results and Discussion", 18, 21),
    ("Conclusions and Future Work", 22, 23),
]
# Only replace narration when the new order or allocation calls for it.
NARRATION = {
    1: "A network can make one decision in floating point and another in its fixed-point C implementation. In this work we select layer formats and ask whether the resulting C program preserves a classification throughout an input region.",
    "agenda": "I’ll start with the constraints on an embedded classifier, then introduce the arithmetic and robustness property. After placing the work in context, I’ll explain the proposed method, the experiments, and the scope of the results. Our running example is a handwritten digit.",
    2: "Imagine a battery-powered reader that recognizes handwritten digits locally. The zero on the slide is an actual input from our evaluation. A device has to store the parameters and intermediate activations, fetch weights and carry out multiply–accumulates. These operations draw on its memory, compute and energy budgets. We use the reader to motivate the problem. The study itself evaluates the network and its generated C.\n\nFor this image the program receives 784 input values and returns one class. Several compression techniques can reduce the resources needed between those two steps.",
    3: "Pruning removes selected connections. A narrower architecture changes how many neurons the network computes. Post-training quantization preserves the trained architecture and changes how weights and activations are represented. Look at the highlighted connection on the right. Its weight is 0.30 in the trained model and 0.25 on the illustrated grid.\n\nThe grid determines both which values can be represented and what happens when a value falls between them.",
    8: "Cordeiro and colleagues describe neural-network verification as a programming-language challenge. Here, the source model, encoder and C kernel assign precise meanings to the computations we want to verify. The source analysis establishes eligibility. The C harness checks an obligation about the deployed arithmetic. In the output example, choose an arbitrary integer vector in the assumed box, run the output layer and assert that the target logit exceeds one rival. Repeat the check for the remaining rivals.\n\nThe assumption identifies the domain of the claim. Bounded model checking asks whether an execution in that domain can violate the assertion.",
    10: "The solver searches for an execution satisfying the assumption and violating the guarantee. An unsatisfiable formula establishes the obligation under the modeled bounds and unwinding. A satisfying assignment gives a witness to that obligation. A vector in a hidden box can still be unreachable from the original input. Timeout, a memory limit or an unknown result leaves the check inconclusive.\n\nThis distinction matters when comparing methods. A counterexample to equivalence between two models answers a different question from a violation in a fixed-point C program.",
    "related": "QNNVerifier starts with a quantized implementation and uses ESBMC to check program properties with finite-word-length arithmetic. CEG4N searches for bit widths through counterexample-guided refinement. In the corresponding cases in the paper, its objective is top-1 equivalence between the original and quantized models. Quadapter guides layer-format selection using backward preimages and checks containment at the model level.\n\nPreQ-BMC builds on that synthesis structure. For each candidate it generates integer C, checks hidden-layer contracts in blocks and checks strict output margins on the encoded domain. The next slide shows how the synthesis and verification steps fit together.",
    9: "Follow the upper row. DeepPoly computes forward bounds and establishes eligibility of the floating-point source property. CBC solves the backward preimage problem, which guides selection of a format for each layer. A proposed format leads to generated C and a verification harness. ESBMC and Z3 check the bounded C obligations with bit vectors. Python composes the checked boxes between layers, using the endpoint argument described shortly. The final check establishes a strict margin against each competitor.\n\nThe format search needs a target for each layer. We obtain that target by working backward from the required output.",
    11: "Start with a target logit strictly above every rival. A backward preimage supplies candidate earlier-layer values sufficient for that downstream requirement. Forward bounds restrict the search. For a proposed format, the method rounds bounds outward to integer units and reserves an implementation-error budget. An empty target rejects the candidate. A nonempty target still needs verification against the C arithmetic.\n\nThe resulting contract tells us what the layer must deliver. The next example shows which interval the following layer may assume.",
}
TRANSITIONS = {
    4: "Each layer may use a different scale. The generated C defines how products from two scales contribute to the next activation.",
    7: "Testing can reveal a violating image. Establishing the universal property also requires a precise account of the program that computes the logits.",
    12: "Once every neuron's reachable output lies in the next assumption, the layer contracts compose. We can check those neurons in separate blocks.",
    13: "Each block contributes a conjunction of hidden-neuron guarantees. At the output layer, the property compares two logits evaluated on the same activation vector.",
    14: "These obligations define what counts as a successful case. We evaluated them on a fixed set of networks, input centers and perturbation radii.",
    15: "These choices define the denominator for the first result. Each configured region contributes one encoded-domain contract outcome.",
    16: "To examine verification cost, we can hold the network, sample, radius and per-query budget fixed and vary only the block size in the comparison.",
    17: "The whole-layer controls used longer budgets and are listed in backup. The next result concerns the selected formats themselves: their test accuracy and nominal packed widths.",
    18: "Test accuracy describes performance on a finite dataset. Extending the contract guarantee from the integer box to a real-valued input region requires a separate inclusion.",
    19: "Checking this inclusion is one concrete next step. It also sets the boundary for what we can conclude from the current evaluation.",
}
RELATED = [
    ("QNNVerifier [24]", "Checks safety properties of an existing fixed-point program with ESBMC."),
    ("CEG4N [19]", "Refines bit widths using counterexamples to top-1 equivalence between models."),
    ("Quadapter [27]", "Selects layer formats using backward preimages and checks model-level containment."),
    ("PreQ-BMC", "Synthesizes layer formats and checks block-wise contracts and strict output margins in generated C."),
]


def clock(seconds):
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def change_label(shape, label):
    # Retain native run properties, color, geometry and alignment.
    runs = shape.text_frame.paragraphs[0].runs
    assert len(runs) == 1, shape.name
    runs[0].text = label


def make_agenda(slide):
    original = load_baseline().slides[1]
    tree = slide.shapes._spTree
    for shape in original.shapes:
        tree.insert_element_before(deepcopy(shape._element), "p:extLst")
    for shape, (label, _, _) in zip(list(slide.shapes)[4::2], SECTIONS, strict=True):
        change_label(shape, label)


def make_related(slide):
    t(slide, .48, .20, 8.61, .70, "Related Work", 24, L.INDIGO, True)
    for i, (name, claim) in enumerate(RELATED):
        y = 1.13 + i * .92
        t(slide, .55, y, 2.09, .66, name, 16, L.INDIGO, True)
        t(slide, 2.74, y, 6.68, .66, claim, 16)
    L.arrow(slide, .55, 5.12, 9.45, 5.12, "CFD8E4", .65, head=False)
    t(slide, .55, 5.20, 8.55, .24, "LADC §3, Table 1 and §5.2, Table 3 · Song et al. [24] · Matos Jr. et al. [19] · Zhang et al. [27]", 8.4, L.GREY)
    L.slide_number(slide, 9.06, 5.19, .38, .25, 11)


def build():
    prs = Presentation(ROOT / f"{STEM}_v5.pptx")
    original = list(prs.slides)
    agenda = prs.slides.add_slide(original[1].slide_layout)
    related = prs.slides.add_slide(original[1].slide_layout)
    make_agenda(agenda)
    make_related(related)
    new_slides = {"agenda": agenda, "related": related}
    ordered = []
    notes_file = ["# LADC v6 speaker notes", "", "20:00 main track · 5:00 Q&A · optional backups on pages 24–35.", ""]
    change_table = []
    elapsed = 0
    for page, (old, title, duration) in enumerate(TALK, 1):
        if old in new_slides:
            slide = new_slides[old]
            previous_title = "Added"
            source = "Academic agenda" if old == "agenda" else "LADC §3, Table 1 and §5.2, Table 3"
            speech = NARRATION[old]
        else:
            slide = original[old - 1]
            previous_title = title
            if 1 < old < 21:
                heading = next(sh for sh in slide.shapes if sh.has_text_frame and sh.top == Inches(.20))
                previous_title = heading.text
                if previous_title != title:
                    change_label(heading, title)
            saved = slide.notes_slide.notes_text_frame.text
            _, body = saved.split("\n\n", 1)
            speech, source = body.rsplit("\n\nSource: ", 1)
            speech = NARRATION.get(old, speech)
            if old in TRANSITIONS:
                speech = speech.rsplit("\n\n", 1)[0] + "\n\n" + TRANSITIONS[old]
        timing = f"{clock(elapsed)}–{clock(elapsed + duration)} · {duration} s"
        elapsed += duration
        L.set_notes(slide, f"{timing}\n\n{speech}\n\nSource: {source}")
        ordered.append(slide)
        notes_file.extend([f"## {page}. {title}", "", timing, "", speech, ""])
        change_table.append(f"| {old if isinstance(old,int) else 'Added'} | {page} | {previous_title} | {title} | {duration} |")
    assert elapsed == 1200
    ordered.extend(original[21:])
    # Moving references keeps the figures, chart workbooks, diagrams and notes linked.
    ids = prs.slides._sldIdLst
    refs = {ref.id: ref for ref in ids}
    slide_ids = [s.slide_id for s in ordered]
    for ref in list(ids):
        ids.remove(ref)
    for slide_id in slide_ids:
        ids.append(refs[slide_id])
    for page, slide in enumerate(ordered, 1):
        for sh in slide.shapes:
            if sh.name == "Slide number":
                sh._element.xpath(".//a:fld/a:t")[0].text = str(page)
    sections = [("Opening", ordered[:2])]
    sections += [(name, ordered[start-1:end]) for name,start,end in SECTIONS]
    sections.append(("Q&A backup", ordered[23:]))
    L.add_sections(prs, sections)
    prs.save(ROOT / f"{STEM}_v6.pptx")
    (ROOT / "SPEAKER_NOTES_V6.md").write_text("\n".join(notes_file))
    return change_table


if __name__ == "__main__":
    print("\n".join(build()))

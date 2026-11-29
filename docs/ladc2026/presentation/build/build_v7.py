"""Final, local corrections to the saved LADC v6. Read-only manuscript input."""
from pathlib import Path
import re
import subprocess

from pptx import Presentation
from pptx.util import Inches, Pt

from build_v5 import ROOT, STEM, t, rm
from build_v6 import SECTIONS, TALK
import ladc_lib as L


def lines(shape, *values):
    """Replace the text of single-run paragraphs and retain their original formatting."""
    for paragraph, value in zip(shape.text_frame.paragraphs, values, strict=True):
        assert len(paragraph.runs) == 1
        paragraph.runs[0].text = value


def notes(slide, speech, source=None):
    timing, old = slide.notes_slide.notes_text_frame.text.split("\n\n", 1)
    old_source = old.rsplit("\n\nSource: ", 1)[-1]
    L.set_notes(slide, f"{timing}\n\n{speech}\n\nSource: {source or old_source}")


def methodology(s):
    boxes=list(s.shapes)
    lines(boxes[4], "DeepPoly", "Check source property")
    lines(boxes[6], "Select a candidate", "One format per layer")
    lines(boxes[11], "ESBMC + bit-vector SMT", "Check hidden blocks")
    lines(boxes[12], "Python composition", "Pass checked bounds")
    # Return to format selection without intersecting the separate code-generation arrow.
    L.poly(s, [(5.0,2.83),(5.0,2.65),(7.47,2.65),(7.47,2.32)],color=L.BLUE,width=1.05)
    t(s,5.13,2.31,2.16,.29,"Unverified: try next",11,L.BLUE)
    rm(boxes[15])
    t(s,.55,4.00,8.92,.42,"After hidden contracts compose, ESBMC checks strict output margins.",16,L.INDIGO,True)
    t(s,.55,4.48,8.92,.41,"If no candidate verifies within the configured search, the result is inconclusive.",15)
    notes(s,"DeepPoly first checks eligibility of the floating-point source. CBC computes backward preimages that guide the choice of a layer format. For a candidate, the backend generates the integer C kernel and its harnesses. ESBMC checks the hidden-block obligations under bit-vector semantics. If the checks do not establish the candidate, the search may try another format. Exhausting the configured search leaves the case inconclusive. On success, Python propagates the checked bounds to the next layer. Once the hidden contracts compose, ESBMC checks the output margin against each rival.\n\nThe next slide shows how the backward target guides that choice of format.")


def cost_table(s,backup):
    head=list(s.shapes)
    lines(head[0],"Verification Cost by Hidden-Layer Block Size")
    lines(head[2],"LADC Table 4 · maximum hidden-query time and sampled process-tree RSS · one run per configuration")
    for sh in head[4:]: rm(sh)
    t(s,.55,.95,8.9,.34,"MNIST 10  ·  sample 3  ·  raw ε = 0.25",15,L.INDIGO,True)
    source=next(sh.table for sh in backup.shapes if sh.has_table)
    rows=[["Campaign","β","Pipeline (s)","Max query (s)","RSS (MiB)","ESBMC calls","Limit (s)"]]
    values={}
    for row in list(source.rows)[1:]:
        _,beta,limit,pipeline,query,rss,calls=[c.text for c in row.cells]
        values[int(beta)]=[beta,pipeline,query,rss,calls,limit]
    for beta in [0,10,5,2,1]:
        rows.append(["Historical" if beta in [0,10] else "300 s sweep",*values[beta]])
    tb=L.table(s,.55,1.44,8.90,rows,[1.48,.51,1.35,1.53,1.34,1.45,1.24],row_h=.445,size=12,align=["l","c","r","r","r","r","r"]).table
    for r in [1,5]:
        cell=tb.cell(r,1)
        for run in cell.text_frame.paragraphs[0].runs: run.font.bold=True
    t(s,.55,4.20,8.90,.38,"β = 0: no block decomposition of the hidden layer. β = 10: one ten-neuron block.",14,L.INDIGO,True)
    t(s,.55,4.64,8.90,.34,"The historical controls used different per-query limits. Compare β = 5, 2 and 1 at 300 s.",13)
    notes(s,"All five rows use MNIST 10, sample three, at a raw radius of one quarter. Read the first two rows as historical controls from a separate campaign. Beta zero means the entire hidden layer is checked without block decomposition. Beta ten puts its ten neurons in one block. The two configurations used per-query limits of twelve hundred and nine hundred seconds, respectively. Their pipeline runtimes cannot yield a controlled cross-campaign speedup.\n\nThe bottom three rows share a 300-second limit, with one run per configuration. From five neurons per block to one, the maximum hidden-query time fell from 68.5 to 2.6 seconds and sampled process-tree RSS fell from 610 to 190 MiB. Total ESBMC calls rose from fourteen to twenty-two. These are observations on this case. Next, consider the accuracy and nominal parameter widths of the selected formats.","Accepted LADC manuscript, Table 4.")


MISSING = {
1:"Amir et al. An SMT-based approach for verifying binarized neural networks. TACAS, 2021.",
2:"Baranowski et al. An SMT theory of fixed-point arithmetic. IJCAR, 2020.",
3:"Barrett and Tinelli. Satisfiability Modulo Theories. Springer, 2018.",
4:"Bishop. Pattern Recognition and Machine Learning. Springer, 2006.",
5:"Clarke, Kroening and Lerda. A tool for checking ANSI-C programs. TACAS, 2004.",
9:"Gholami et al. A survey of quantization methods for efficient neural network inference. arXiv:2103.13630, 2021.",
10:"Giacobbe, Henzinger and Lechner. How many bits does it take to quantize your neural network? TACAS, 2020.",
11:"Han, Mao and Dally. Deep compression: Compressing deep neural networks with pruning, trained quantization and Huffman coding. 2016.",
12:"Hashemi et al. Understanding the impact of precision quantization on the accuracy and energy of neural networks. DATE, 2017.",
13:"Jacob et al. Quantization and training of neural networks for efficient integer-arithmetic-only inference. 2017.",
14:"Katz et al. Reluplex: An efficient SMT solver for verifying deep neural networks. CAV, 2017.",
15:"Katz et al. The Marabou framework for verification and analysis of deep neural networks. 2019.",
16:"Lechner et al. Quantization-aware interval bound propagation for training certifiably robust quantized neural networks. AAAI, 2023.",
17:"Lei et al. An intelligent network framework for driver distraction monitoring based on Res-SE-CNN. Scientific Reports, 2025.",
18:"Luo et al. Efficient recognition of Parkinson’s disease mice on stepping characters with CNN. Scientific Reports, 2025.",
20:"Pulina and Tacchella. An abstraction-refinement approach to verification of artificial neural networks. 2010.",
21:"Pulina and Tacchella. Challenging SMT solvers to verify neural networks. AI Communications, 2012.",
22:"Schumacher et al. rcbc: COIN CBC MILP solver bindings. R package, 2024.",
25:"Song et al. QNNRepair: Quantized neural network repair. SEFM, 2023.",
26:"Szegedy et al. Intriguing properties of neural networks. arXiv:1312.6199, 2014.",
}


def references(prs):
    paper=next((ROOT.parents[1]/"papersANDdissertation").glob("LADC*Victor (1).pdf"))
    raw=subprocess.check_output(["pdftotext","-layout",str(paper),"-"],text=True).rsplit("\nReferences\n",1)[1]
    raw=re.sub(r"\f[^\n]*Preimage-Guided Verification[^\n]*\n","\n",raw)
    entries={}
    for m in re.finditer(r"(?ms)^ *(\d{1,2})\. (.*?)(?=^ *\d{1,2}\. |\Z)",raw):
        citation=re.sub(r"-\n\s*","",m[2])
        citation=re.sub(r"\s+"," ",citation).strip()
        citation=re.sub(r"(https?:|https?://|doi\.|doi\.org/|/[0-9.]+/) ",r"\1",citation)
        entries[int(m[1])]=citation
    assert set(entries)==set(range(1,28))
    def add_notes(slide, ids):
        L.set_notes(slide,"Q&A backup · untimed\n\n"+"\n\n".join(f"[{n}] {entries[n]}" for n in ids))
    add_notes(prs.slides[34], sorted(set(entries)-set(MISSING)))
    ids=list(MISSING)
    for i, group in enumerate([ids[:7],ids[7:13],ids[13:]],36):
        s=prs.slides.add_slide(prs.slides[34].slide_layout)
        t(s,.51,.30,8.55,.62,"References (continued)",22,L.INDIGO,True)
        for j,num in enumerate(group):
            t(s,.55,.95+j*.585,8.80,.56,f"[{num}] {MISSING[num]}",13)
        t(s,.55,5.18,8.45,.26,"Reference numbers follow the accepted LADC manuscript.",9,L.GREY)
        L.slide_number(s,9.00,5.20,.49,.24,i)
        add_notes(s,group)


def build():
    p=Presentation(ROOT/f"{STEM}_v6.pptx")
    s=p.slides[10]
    lines(s.shapes[8],"Integrates preimage-guided synthesis with bit-precise, block-wise checks of generated fixed-point C and strict output margins.")
    methodology(p.slides[11])
    s=p.slides[15]
    proof=("For each hidden neuron, the sign of each weight determines the affine extrema over the input box. Rounding by a positive scale, adding bias and clamping are monotone. ESBMC checks the generated C endpoint assertions. This mathematical argument extends them across the box. Python applies ReLU and passes the checked intersection at the correct scale to the next harness. At the output, ESBMC checks strict dominance against each rival using the same symbolic activation vector, subject to any validated cuts. The argument trusts harness generation and agreement with the backend, representability of __int128 intermediates, Python composition, and the solver’s implementation of the modeled C semantics.")
    notes(s,proof+"\n\nThe experimental setup fixes which networks, input boxes and solver configurations enter the evaluation.")
    b=p.slides[26]
    L.set_notes(b,b.notes_slide.notes_text_frame.text+"\n\n"+proof)
    s=p.slides[16]
    old_stats=s.shapes[5].text
    rm(s.shapes[5])
    t(s,.55,4.05,8.90,.29,old_stats,12.6,L.INDIGO)
    t(s,.55,4.39,8.90,.29,"Bit-vector SMT backends: Z3 for MNIST and Bitwuzla for Iris and Seeds.",13,L.INDIGO,True)
    t(s,.55,4.74,8.90,.28,"This fixed benchmark suite does not estimate success on arbitrary networks or inputs.",12.5)
    notes(s,"The principal suite contains five dense ReLU networks. For Iris we varied the center. For Seeds we varied the radius around one center. For the two narrower MNIST models we varied the radius around one digit, and for MNIST 25 we used three centers at one radius. This gives 16 model/sample centers and 26 configured regions. The principal setting used two neurons per block and 300 seconds per query. The saved ESBMC commands select Z3 for MNIST and Bitwuzla for Iris and Seeds, all in bit-vector mode.\n\nThese are fixed benchmarks. Their count defines the denominator on the next slide.","LADC Table 2 and frozen per_run.csv / per_query.csv.")
    s=p.slides[17]
    lines(s.shapes[6],"Verified C-level contracts and strict output margins over the 26 configured encoded input boxes.")
    s.shapes[6].height=Inches(1.30)
    lines(s.shapes[8],"Coverage of the original real-valued input regions by the deployed encoder was not independently established.")
    notes(s,"The contract component verified on ten Iris, three Seeds and thirteen MNIST regions. For every integer input in each assumed box, the composed obligations establish a strict target win over every rival. The raw overall status for each run was PARTIAL_VERIFIED. The separate no-saturation check was skipped. The encoded-domain property includes clamping, so it does not require proving that saturation never occurs. End-to-end verification mode was disabled. The result comes from local C obligations and their composition. Coverage of all original real inputs by the deployed encoder remains open.\n\nFor the MNIST 10 case, Table 4 lets us examine the cost of changing the hidden-layer block size.")
    cost_table(p.slides[18],p.slides[30])
    s=p.slides[19]
    lines(s.shapes[10],"The C backend stores parameters in int64_t arrays. Deployed RAM, latency and energy were unmeasured.")
    tf=s.notes_slide.notes_text_frame
    tf.text=tf.text.replace("int64 arrays","int64_t arrays")
    references(p)
    slides=list(p.slides)
    L.add_sections(p,[("Opening",slides[:2]),*[(name,slides[a-1:b]) for name,a,b in SECTIONS],("Q&A backup",slides[23:])])
    p.save(ROOT/f"{STEM}_v7.pptx")
    buf=["# LADC v7 speaker notes","","20:00 main presentation · 5:00 Q&A. Backups start on page 24.",""]
    for i,s in enumerate(slides,1):
        title=TALK[i-1][1] if i<=23 else next(sh.text for sh in s.shapes if sh.has_text_frame and sh.text.strip())
        if i==19: title=s.shapes[0].text
        buf.extend([f"## {i}. {title}","",s.notes_slide.notes_text_frame.text,""])
    (ROOT/"SPEAKER_NOTES_V7.md").write_text("\n".join(buf))


if __name__=="__main__":
    build()

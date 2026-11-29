"""Revise the user-edited v4 PPTX. Run with python-pptx installed."""
from pathlib import Path
import csv
import io
import json
import re
import zipfile
from pptx import Presentation
from pptx.oxml.ns import qn
from pptx.util import Inches
import ladc_lib as L
import diagrams_v5 as D

ROOT = Path(__file__).resolve().parents[1]
STEM = "LADC2026_PreQ-BMC_UFAM"
DIAGRAMS = ROOT / "assets" / "diagrams_v5"
MAIN = [1,2,3,5,12,4,6,7,8,10,13,14,15,11,17,18,19,20,22,23,24]
BACK = [25,29,30,31,16,33,34,35,36,37,27,40]
SOURCES = ["Title and authors · LADC 2026 manuscript",
           "Illustrative deployment · MNIST image © Y. LeCun & C. Cortes · inverted grayscale · CC BY-SA 3.0",
           "Illustrative network and weights · Dantas et al. [7] · LADC §2",
           "Illustrative fixed-point grid · LADC §2, §4",
           "Generated C arithmetic · LADC Eq. 5",
           "Illustrative linear classifier · revision kit decision-boundary example",
           "MNIST © Y. LeCun & C. Cortes · inverted grayscale · CC BY-SA 3.0 · LADC §2, §5.1",
           "Cordeiro et al., ESOP 2025 [6] · doi.org/10.1007/978-3-031-91118-7_9",
           "Singh et al. [23] · Zhang et al., Quadapter [27] · Gadelha et al., ESBMC [8] · LADC Fig. 1",
           "Bounded C verification · LADC §4, §5.1",
           "Preimage-guided synthesis · Quadapter [27] · LADC Eqs. 9–12",
           "Illustrative integer intervals · LADC §4 · implementation soundness audit",
           "Illustrative partition of a ten-neuron layer · LADC Eq. 13",
           "Hidden endpoints and output margins · LADC §4, Eqs. 13, 17",
           "Measured campaign · LADC §5.1, Table 2",
           "Measured campaign · LADC Table 2, §5.3 · frozen cohort summaries",
           "Measured · LADC Fig. 2 and Table 4 · 300 s per query · one run per configuration",
           "Measured C test accuracy and nominal bit calculation · LADC Table 2, §5.3 and conclusions",
           "Scope of the result · LADC §5.3 and conclusions · input-coverage audit",
           "LADC §5.3–§6 · Tables 2 and 4", "LADC 2026 manuscript · acknowledgements"]
VISUALS = ["Original v4 title and author block","Actual test image beside an on-device reading scenario","Three native network sketches","Signed grid with rounding examples","Ordered integer operations and scaling identity","v4 native boundary drawing and the two scores","Original digit with real-pixel box and strict inequality","Implementation diagram and short output harness","Six-stage tool diagram","Counterexample formula and three solver outcomes","Safe outputs, earlier targets and integer formats","A nested pair of integer intervals and ReLU","Three editable ten-neuron partitions","Hidden endpoint check alongside symbolic rival check","Selection table by network","Cohort count and a single quantified claim","Two editable zero-based charts and total call counts","Two model-mean ranges and their definitions","The encoder inclusion next to its two domains","Three evidence-based conclusions","Original acknowledgement and Q&A slide"]
notes = []
for section in re.split(r"(?m)^## \d+\. ", (ROOT/"SPEAKER_NOTES_V5.md").read_text())[1:]:
    title, clock, narration = section.strip().split("\n\n",2)
    notes.append((title,clock,narration))
assert len(notes)==len(MAIN)==len(VISUALS)==len(SOURCES)
assert sum(int(t.split(" · ")[1].split()[0]) for _,t,_ in notes)==1200


def load_baseline():
    buf=io.BytesIO()
    with zipfile.ZipFile(ROOT/f"{STEM}_v4_AE.pptx") as src, zipfile.ZipFile(buf,"w") as out:
        for info in src.infolist():
            data=src.read(info)
            if info.filename=="ppt/slideLayouts/slideLayout7.xml":
                data=data.replace(b'Title & body slide', b'Title &amp; body slide')
            out.writestr(info,data)
    buf.seek(0)
    return Presentation(buf)


def rm(sh):
    sh._element.getparent().remove(sh._element)


def t(s,x,y,w,h,body,size=17,ink=L.TEXT,bold=False,align="l"):
    box = L.text(s,x,y,w,h,body.splitlines(),size=size,color=ink,bold=bold,align=align,anchor="m")
    for run in box._element.xpath(".//a:rPr"):
        if run.get("baseline") is None:
            run.set("baseline","0")
    return box


def line(s,x,y,xx,yy,ink=L.BLUE,width=1.6,head=False,dash=False):
    return L.arrow(s,x,y,xx,yy,ink,width,dash=dash,head=head)


def rect(s,x,y,w,h,fill):
    return L.shape(s,x,y,w,h,fill,None,kind="rect")


def tt(s,x,y,w,label):
    return t(s,x,y,w,.30,label,13,L.BLUE,True)


def caption(s,body,y=4.50):
    return t(s,.55,y,8.90,.47,body,14,L.INDIGO)


def base(s,n,keep=()):
    for sh in list(s.shapes):
        if sh.name not in keep:
            rm(sh)
    s._element.attrib.pop("show",None)
    t(s,.48,.20,8.61,.70,notes[n-1][0],24,L.INDIGO,True)
    line(s,.55,5.12,9.45,5.12,"CFD8E4",.65)
    t(s,.55,5.20,8.55,.24,SOURCES[n-1],8.4,L.GREY)
    L.slide_number(s,9.06,5.19,.38,.25,n)


def node(s,x,y):
    return L.shape(s,x-.075,y-.075,.15,.15,"FFFFFF",L.BLUE,1.2,kind="oval")


def network(s,x,y,mid,omit=False):
    columns=[[(x,y+.28),(x,y+.82)],[(x+.75,y+.55)] if mid==1 else [(x+.75,y),(x+.75,y+.55),(x+.75,y+1.10)],[(x+1.52,y+.55)]]
    for col in range(2):
        for i,p in enumerate(columns[col]):
            for j,q in enumerate(columns[col+1]):
                absent=omit and (col,i,j) in [(0,1,0),(0,0,2)]
                line(s,*p,*q,"CFD6DD" if absent else L.BLUE,.8 if absent else 1.5,dash=absent)
    for col in columns:
        for p in col: node(s,*p)


def callout(s,x,y,w,heading,body):
    tt(s,x,y,w,heading)
    t(s,x,y+.40,w,.78,body,17)


def table_data():
    with (ROOT/"data"/"cohort_summary.csv").open() as f:
        return list(csv.DictReader(f))


def make_main(n,s):
    if n in (1,21): return
    preserve={6:tuple([f"Freeform 9","Connector 10","Connector 11","TextBox 12","TextBox 13","Connector 14","Connector 15","Oval 16","TextBox 17","Connector 18"]),
              7:("MNIST test sample 3",)}
    base(s,n,preserve.get(n,()))
    if n==2:
        L.picture(s,ROOT/"assets/mnist_test3.png",.84,1.34,w=2.95)
        t(s,.72,4.31,3.20,.33,"MNIST test image 3  ·  label 0",13,L.GREY,align="c")
        tt(s,4.40,1.34,4.8,"Imagine a battery-powered digit reader")
        t(s,4.40,1.91,4.70,1.16,"A local prediction has to fit the device’s memory, compute and energy budgets.",22)
        t(s,4.40,3.42,4.67,.82,"Which decision will the deployed arithmetic return?",19,L.BLUE,True)
    elif n==3:
        for i,(a,b) in enumerate([("Prune connections","Remove selected weights."),("Change the architecture","Use a narrower hidden layer."),("Quantize parameters","Round weights to a fixed grid.")]):
            x=.55+3.04*i
            network(s,x+.46,1.38,1 if i==1 else 3,omit=i==0)
            if i==2:
                line(s,x+.47,1.66,x+1.21,1.38,L.GREEN,2.5)
                t(s,x+.10,1.04,2.10,.27,"0.30 → 0.25",13,L.GREEN,True)
            t(s,x,2.84,2.84,.50,a,17,L.INDIGO,True)
            t(s,x,3.42,2.75,.66,b,16)
        caption(s,"This study keeps the trained architecture and selects a fixed-point format for each layer.")
    elif n==4:
        tt(s,.56,1.18,8.8,"Illustrative signed format     1 sign bit  +  1 integer bit  +  2 fractional bits")
        x0=.83; step=.553
        line(s,x0,2.68,x0+15*step,2.68,L.INDIGO,2.2)
        for i in range(16):
            x=x0+i*step
            line(s,x,2.54,x,2.83,L.BLUE,1.2)
            if i in [0,4,8,9,12,15]:
                t(s,x-.34,2.90,.68,.32,["−2","−1","0","0.25","1","1.75"][[0,4,8,9,12,15].index(i)],12,align="c")
        x=x0+9.2*step
        t(s,x-.47,1.73,.94,.33,"0.30",16,L.GREEN,True,"c")
        line(s,x,2.10,x0+9*step,2.49,L.GREEN,1.9,True)
        t(s,.56,3.64,4.19,.78,"Midpoint rule\n±0.125 rounds to ±0.25.",17)
        t(s,5.00,3.64,4.41,.78,"Saturation\n2.40 clamps to 1.75.",17)
        caption(s,"Resolution 0.25     ·     Representable range [−2, 1.75]",4.55)
    elif n==5:
        t(s,.55,1.07,8.9,.55,"ζ^{[l]} = ⟨I^{[l]}, F^{[l]}⟩       Q^{[l]} = 1 + I^{[l]} + F^{[l]}       S^{[l]} = 2^{F[l]}",21,L.INDIGO)
        t(s,.55,1.77,8.72,.51,"A stored integer n represents n / S^{[l]}. The sign bit is counted separately.",16)
        steps=[("Accumulate","Wide integer\nproducts"),("Rescale","Divide by S^{[l−1]}\nwith RHAZ"),("Add bias","Bias at the\ncurrent scale"),("Clamp","Signed range\nof Q^{[l]}"),("Activate","ReLU in\nhidden layers")]
        for i,(a,b) in enumerate(steps):
            x=.56+1.80*i
            tt(s,x,2.75,1.76,a)
            t(s,x,3.20,1.73,.72,b,14)
            if i<4:line(s,x+1.30,2.91,x+1.66,2.91,L.BLUE,1,True)
        caption(s,"RHAZ rounds halfway cases away from zero. The output layer retains signed logits.")
    elif n==6:
        # Keep v4's native axes, lines, class-change wedge and marked input.
        tt(s,.55,1.20,4.60,"Illustrative score at x = (1, 1.4)")
        t(s,.55,1.66,4.72,.78,"Original weights\n0.30 × 1 − 0.20 × 1.4 = **+0.02**",17)
        t(s,.55,2.63,4.72,.78,"Rounded weights\n0.25 × 1 − 0.25 × 1.4 = **−0.10**",17)
        t(s,.55,3.70,4.72,.54,"Class A requires a positive score.",15,L.INDIGO)
        t(s,8.25,1.36,1.15,.90,"Original\nx₂ = 1.5x₁",11,L.INDIGO)
        t(s,8.25,2.44,1.15,.90,"Rounded\nx₂ = x₁",11,L.AMBER)
        caption(s,"Only weights are rounded. The shaded wedge marks disagreement for real-valued inputs.")
    elif n==7:
        digit=next(x for x in s.shapes if x.name=="MNIST test sample 3")
        digit.left=Inches(.76);digit.top=Inches(1.35);digit.width=digit.height=Inches(2.46)
        t(s,.59,3.99,2.80,.45,"Test image 3  ·  28 × 28 pixels",12,L.GREY,align="c")
        callout(s,3.85,1.27,5.54,"Start with this image","Allow each pixel to vary by at most ε in raw units, clipped to [0, 255].")
        callout(s,3.85,2.85,5.54,"Require a strict win throughout the box","For every x in B_{ε}(x₀) and every rival j ≠ t, require N̂(q(x))ₜ > N̂(q(x))ⱼ.")
        caption(s,"The input encoder q connects this real-valued question to the integer implementation.")
    elif n==8:
        D.implementation(s,DIAGRAMS)
        tt(s,.55,2.53,8.70,"An output-rival harness, in C-like pseudocode")
        rect(s,.55,3.00,8.90,1.37,"F0F4F8")
        t(s,.80,3.07,8.37,1.17,"`assume(in_box(a, A));`\n`y = output_layer_C(a);`\n`assert(y[target] > y[rival]);`",17)
        caption(s,"The assumption chooses the domain. The generated integer operations determine the result.")
    elif n==9:
        D.pipeline(s,DIAGRAMS)
        caption(s,"Quadapter supplies the preimage-guided search. PreQ-BMC adds generated C checks, layer contracts and neuron-block decomposition.",4.27)
    elif n==10:
        t(s,.55,1.12,8.85,.87,"Search the modeled C executions for  A ∧ ¬G",24,L.INDIGO,True)
        for i,(a,b) in enumerate([("UNSAT","The obligation holds under the modeled bounds and unwinding."),("SAT","Inspect the witness. A hidden-box value may be unreachable."),("Timeout / unknown","The solver has not resolved the obligation within its resources.")]):
            y=2.28+.68*i
            t(s,.57,y,2.22,.50,a,16,L.BLUE,True)
            t(s,2.90,y,6.45,.53,b,16)
        caption(s,"A wide layer puts more operations and assertions into one bit-vector formula.")
    elif n==11:
        for i,(a,b) in enumerate([("Winning output","Target logit exceeds every rival."),("Backward preimage","MILP proposes sufficient earlier-layer bounds."),("Integer target","Round bounds outward and reserve an implementation-error budget.")]):
            x=.55+3.03*i
            t(s,x,1.68,2.78,.61,a,18,L.INDIGO,True)
            t(s,x,2.50,2.65,1.18,b,17)
            if i<2:line(s,x+2.46,1.98,x+2.92,1.98,L.BLUE,1.6,True)
        caption(s,"A candidate format must pass its generated C checks before the search can advance.")
    elif n==12:
        tt(s,.55,1.15,8.77,"One hidden neuron, assuming the complete input box A_{in}    ·    illustrative integers")
        for i,(label,a,b) in enumerate([("Pre-activation contract G_{pre}",-3,8),("Checked enclosure E",-1,5),("Next input after ReLU",0,5)]):
            y=1.87+.77*i
            t(s,.55,y,3.77,.46,label,16,L.INDIGO,i==2)
            xx=lambda v:4.72+(v+3)*.37
            line(s,xx(a),y+.22,xx(b),y+.22,L.GREEN if i==2 else L.BLUE,3)
            for v in [a,b]:
                line(s,xx(v),y+.10,xx(v),y+.34,L.INDIGO,1.5)
                t(s,xx(v)-.18,y+.31,.36,.25,str(v).replace("-","−"),11,L.GREY,align="c")
        caption(s,"ESBMC checks both pre-activation bounds. Python passes ReLU(G_{pre} ∩ E) to the next harness.",4.41)
    elif n==13:
        tt(s,.57,1.12,3.00,"Block size")
        tt(s,3.35,1.12,4.09,"Hidden output neurons")
        tt(s,8.37,1.12,1.10,"Queries")
        D.blocks(s,DIAGRAMS)
        caption(s,"Every block uses the same input box and layer format. All block guarantees must hold.")
    elif n==14:
        for x,a,b,c in [(.55,"Hidden neuron","Select extremal inputs by weight sign.","The C harness checks deterministic endpoints. Monotonicity extends the result across the box."),(5.11,"Output rival","Choose one symbolic activation vector.","For each j ≠ t, ESBMC checks that the same vector a gives yₜ(a) > yⱼ(a), including validated cuts.")]:
            tt(s,x,1.19,4.20,a)
            t(s,x,1.75,4.15,.80,b,20,L.INDIGO,True)
            t(s,x,2.76,4.15,1.30,c,16)
        caption(s,"Trusted components include the C generator, wide-integer safety check, Python chaining and solver.")
    elif n==15:
        data=table_data()
        tbl=[["Dense model","Centers","Radii per center","Regions"]]
        for row,r in zip(data,["0.01","0.001, 0.005, 0.01","0.25, 0.5, 1, 2, 4","0.25, 0.5, 1, 2, 4","0.25"]):
            tbl.append([row["model"].replace("x"," × "),row["n_centres"],r,row["n_regions"]])
        L.table(s,.55,1.22,8.9,tbl,[2.43,1.39,3.66,1.42],row_h=.46,size=13,band="F1F5FA")
        caption(s,"16 model/sample centers  ·  26 regions  ·  raw pixel units for MNIST  ·  β = 2  ·  300 s per query")
    elif n==16:
        t(s,.55,1.22,3.60,1.24,"26 / 26",46,L.INDIGO,True)
        t(s,.60,2.58,3.53,1.08,"Iris 10 of 10\nSeeds 3 of 3\nMNIST 13 of 13",17)
        t(s,4.32,1.35,5.03,1.05,"Every encoded input in the first assumed box gives the target a strict win.",21,L.INDIGO,True)
        t(s,4.32,2.82,5.03,.85,"For all â ∈ A_{in}^{[1]} and j ≠ t,\nN̂(â)ₜ > N̂(â)ⱼ.",19)
        caption(s,"The contract component verified. The runs retain their recorded status PARTIAL_VERIFIED.")
    elif n==17:
        with (ROOT/"data/figure_block_cost.csv").open() as f:
            rows=[r for r in csv.DictReader(f) if r["campaign"]=="matrix" and r["model"]=="MNIST 10" and r["timeout_s"]=="300"]
        rows.sort(key=lambda r:int(r["beta"]))
        assert [r["beta"] for r in rows]==["1","2","5"]
        for x,title,key,unit,limit,major,col in [(.55,"Maximum hidden-query time (s)","max_hidden_query_s",1,80,20,L.BLUE),(5.05,"Peak hidden-query RSS (MiB)","peak_hidden_query_mib",0,800,200,L.GREEN)]:
            tt(s,x,1.03,4.48,title)
            values=[round(float(r[key]),unit) for r in rows]
            L.bar_chart(s,x,1.43,4.31,2.56,["β = "+r["beta"] for r in rows],[(title,values)],[col],number_format="0.0" if unit else "0",axis_format="0",axis_max=limit,major_unit=major,point_colors=[col]*3,size=12,label_size=12)
        t(s,.55,4.12,8.91,.43,"Total ESBMC calls: 22 at β = 1, 17 at β = 2, and 14 at β = 5.",16,L.INDIGO,True)
        t(s,.55,4.56,8.91,.34,"MNIST 10  ·  sample 3  ·  raw ε = 0.25  ·  sampled process-tree RSS",13,L.GREY)
    elif n==18:
        data=table_data()
        for x,field,fmt,a,b in [(.55,"c_accuracy_pct",".2f","C test accuracy","Range of model means across full test splits."),(5.09,"nominal_packed_saving_pct",".1f","Nominal packed-parameter reduction","Selected widths weighted by parameter count, relative to float32.")]:
            vals=[json.loads(r[field])["mean"] for r in data]
            tt(s,x,1.32,4.35,a)
            t(s,x,1.95,4.35,.85,f"{min(vals):{fmt}}–{max(vals):{fmt}}%",29,L.INDIGO,True)
            t(s,x,2.97,4.24,.95,b,17)
        caption(s,"The generated C stores parameters in int64 arrays. Device memory, latency and energy were unmeasured.")
    elif n==19:
        tt(s,.55,1.21,8.8,"Coverage obligation for the deployed encoder")
        t(s,.55,1.73,8.90,.87,"q(B_{ε}(x₀))  ⊆  A_{in}^{[1]}",31,L.INDIGO,True)
        t(s,.55,2.83,4.20,1.06,"Left: integers the deployed encoder can produce throughout the real input region.",17)
        t(s,5.07,2.83,4.30,1.06,"Right: the assumed integer box used by the first C harness.",17)
        caption(s,"The campaign established the C result on the right. The inclusion still needs independent validation.")
    elif n==20:
        for i,(a,b) in enumerate([("Feasibility","Layer contracts and strict output margins held on all 26 selected encoded boxes."),("Query size","Smaller blocks reduced the largest hidden query in the studied configurations. They required more calls."),("Next steps","Validate encoder coverage, improve refinements, repeat timings and extend the network suite.")]):
            y=1.30+i*1.14
            t(s,.55,y,2.01,.58,a,19,L.BLUE,True)
            t(s,2.68,y,6.74,.80,b,18)


def backup_body(s,title,source):
    for sh in list(s.shapes): rm(sh)
    t(s,.51,.30,8.55,.62,title,22,L.INDIGO,True)
    t(s,.55,5.18,8.45,.26,source,9,L.GREY)


BACK_NOTES = {
    25:"Use the left column for the input domain and target, the middle column for layer formats, and the right column for contract notation. Hats mark quantities in the quantized computation.",
    29:"DeepPoly checks eligibility. CBC proposes sufficient preimages. Iterate candidate formats at each hidden layer. Every required block must pass before its checked post-activation box can seed the next layer. An unsettled layer or output rival leaves the property inconclusive.",
    30:"The three terms account for weight rounding, rescaling and bias, and propagated error. All budgets are in integer units. Reject a candidate if deflation leaves an empty coordinate. The C check determines whether the candidate respects the permitted bounds.",
    31:"This simplified excerpt illustrates the sign-aware interval MAC and the first endpoint assertion. With tightening, the generated harness also checks the endpoints against the proposed reachable enclosure. The output rival harness uses symbolic activations.",
    16:"Disjoint blocks cover all neuron indices. The same complete input box and format apply in every conjunct. A partition of the output indices distributes a universal conjunction without changing the original guarantee.",
    33:"Equation 16 gives a sufficient interval screen. For the evaluated tightened path the analytic shortcut is disabled and every rival receives an ESBMC check. Equation 17 uses a common symbolic activation vector for both logits.",
    34:"Read Table 2 by row. Accuracy is the mean and sample standard deviation across the region-specific configurations. Runtime is the median with first and third quartiles. MNIST 100 is a separate single exploratory case.",
    35:"The first three rows use the same 300-second per-query limit. The last two run with 900 and 1,200 seconds. Both whole-layer controls completed. The campaigns do not support a controlled total-runtime speedup estimate.",
    36:"The paired ablation preserved the selected formats and number of successful regions. Some pairs used different revisions, and timing was not replicated. The 82.3 percent refers to recorded ESBMC time across the completed matrix.",
    37:"This table summarizes the four corresponding MNIST cases in Table 3. Quadapter checks preimage containment and CEG4N asks about top-1 equivalence. Timeouts are inconclusive. The budgets, properties and representations differ.",
    27:"Section 5.3 reports one successful deployed transfer and nine inconclusive cases from earlier work. The audit locates these observations in an earlier pipeline revision. They do not reclassify any of the 26 current encoded-domain cases.",
    40:"Reference numbers follow the manuscript. QNNVerifier is related implementation-level work. The ESOP paper motivates the language-semantics question. Quadapter provides the inherited synthesis structure."
}


def backup(s,old,n):
    if old==29:
        backup_body(s,"Backup · Algorithm 1, from source to logits","LADC Algorithm 1 and Fig. 1 · Quadapter [27]")
        for i,(a,b) in enumerate([("1","Check source eligibility with DeepPoly. Compute backward preimages with CBC."),("2","Build the first assumed integer box from normalized endpoints."),("3","For each hidden layer, try candidate formats. Build the integer target and error budget."),("4","Check every block in C. On success, carry the checked post-activation box forward."),("5","Check strict dominance against each rival on the final box. An unresolved obligation leaves the case inconclusive.")]):
            y=1.20+i*.68
            t(s,.58,y,.33,.42,a,16,L.BLUE,True)
            t(s,1.08,y,8.15,.60,b,15)
    if old==27:
        backup_body(s,"Backup · The historical deployed-transfer campaign","LADC §5.3 · chronology from the project’s paper/slide audit")
        t(s,.56,1.30,3.30,1.15,"1 / 10",43,L.INDIGO,True)
        t(s,3.94,1.40,5.37,1.16,"One earlier MNIST case met the deployed-transfer criterion. Nine remained inconclusive.",20)
        caption(s,"The 26-case encoded-domain suite uses a later pipeline revision and a different success criterion.",3.70)
    if old==36:
        backup_body(s,"Backup · What did the relational cuts add?","LADC §5.3 · paired ablation and completed-matrix ESBMC accounting")
        t(s,.56,1.30,3.53,1.14,"82.3%",40,L.INDIGO,True)
        t(s,4.04,1.34,5.31,1.10,"Share of recorded ESBMC time spent validating cuts in the completed matrix.",19)
        t(s,.56,2.73,8.77,.80,"Across 26 region-matched pairs at β = 2, both settings selected identical formats and verified the same number of regions.",18)
        caption(s,"Twenty pairs shared a source revision and six differed. Timing differences have several possible causes.")
    if old==40:
        backup_body(s,"References","Reference numbers follow the LADC manuscript.")
        refs=[
            "[6] Cordeiro et al. Neural Network Verification Is a Programming Language Challenge. ESOP, 2025.",
            "[7] Dantas et al. A comprehensive review of model compression techniques in machine learning. Applied Intelligence, 2024.",
            "[8] Gadelha et al. ESBMC v6.0: Verifying C programs using k-induction and invariant inference. TACAS, 2019.",
            "[19] Matos Jr. et al. CEG4N: Counterexample guided neural network quantization refinement. FoMLAS/NSV, 2022.",
            "[23] Singh et al. An abstract domain for certifying neural networks. POPL, 2019.",
            "[24] Song et al. QNNVerifier: A tool for verifying neural networks using SMT-based model checking. arXiv:2111.13110, 2021.",
            "[27] Zhang et al. Certified quantization strategy synthesis for neural networks. FM, 2024."]
        for i,ref in enumerate(refs):
            t(s,.55,1.02+i*.566,8.78,.53,ref,13)
    if old==16:
        for sh in list(s.shapes):
            if sh.has_text_frame and sh.text=="Methodology": rm(sh)
    for sh in list(s.shapes):
        if sh.name=="Slide number": rm(sh)
    L.slide_number(s,9.00,5.20,.49,.24,n)
    L.set_notes(s,"Q&A backup · untimed\n\n"+BACK_NOTES[old])


def build():
    p=load_baseline()
    slides=list(p.slides)
    ids=list(p.slides._sldIdLst)
    order=MAIN+BACK
    for i,sid in enumerate(ids,1):
        p.slides._sldIdLst.remove(sid)
        if i not in order: p.part.drop_rel(sid.rId)
    for old in order: p.slides._sldIdLst.append(ids[old-1])
    for n,old in enumerate(MAIN,1):
        s=slides[old-1]
        make_main(n,s)
        title,clock,narration=notes[n-1]
        L.set_notes(s,f"{clock}\n\n{narration}\n\nSource: {SOURCES[n-1]}")
    for n,old in enumerate(BACK,len(MAIN)+1):
        backup(slides[old-1],old,n)
    L.add_sections(p,[("LADC main track · 20 minutes",[slides[i-1] for i in MAIN]),("Q&A backup",[slides[i-1] for i in BACK])])
    p.save(ROOT/f"{STEM}_v5.pptx")
    lines=["# LADC v5 storyboard","", "Use the final paragraph of each slide’s notes to make the transition. Times are cumulative targets. The Q&A backups start on page 22.","","| # | Time · slot | Title | Visual | Speaker message | Evidence |","|---:|---|---|---|---|---|"]
    for i,((title,timing,body),visual,source) in enumerate(zip(notes,VISUALS,SOURCES),1):
        lines.append(f"| {i} | {timing} | {title} | {visual} | {MESSAGES[i-1]} | {source} |")
    (ROOT/"STORYBOARD_V5.md").write_text("\n".join(lines)+"\n")


MESSAGES=["Ask whether the deployed classifier keeps its decision across an input region.","A digit reader must perform inference within resource limits.","This paper changes the precision of a trained network.","A finite signed grid rounds and saturates values.","The C kernel rescales the sum before adding the bias.","Weight rounding flips the sign of a near-zero score.","A strict logit inequality must hold everywhere in the chosen box.","A source guarantee must survive the actual C operations.","Quadapter guides synthesis and PreQ-BMC checks the generated implementation.","A witness violates the modeled obligation; resource exhaustion leaves it open.","Backward bounds tell the format search what it must preserve.","The next input contains every reachable post-activation.","All output blocks check the same input box and layer format.","A monotonicity argument supports hidden endpoints; output rivals share a symbolic vector.","Count model/sample centers and radii separately.","The successful contract component has a precisely defined integer domain.","Equal-budget runs trade more calls for smaller peak hidden queries.","Full-test accuracy and nominal packed bits answer different questions.","The missing link is an inclusion for the deployed encoder.","The next evidence needed concerns coverage, refinements and scale.","Handoff to five minutes of questions."]
if __name__=="__main__":
    build()

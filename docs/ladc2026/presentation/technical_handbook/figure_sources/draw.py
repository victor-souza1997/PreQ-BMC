"""Rebuild the original vector plates for the LADC handbook. Run from any directory."""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.ticker as ticker
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
RECORDS = ROOT.parents[2] / "LADC_2026/results_revision/generated"
OUT.mkdir(exist_ok=True)
BLUE, ORANGE, GREEN, RED = "#245e86", "#ab531f", "#167360", "#a13e42"
INK, GRAY, PALE = "#21343e", "#617079", "#e0e7e7"
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":9.5,
    "axes.labelsize":9, "axes.titlesize":10, "axes.labelcolor":INK,
    "text.color":INK, "axes.edgecolor":GRAY, "xtick.color":GRAY,
    "ytick.color":GRAY, "xtick.labelsize":8, "ytick.labelsize":8,
    "axes.spines.top":False, "axes.spines.right":False,
    "pdf.fonttype":42, "mathtext.fontset":"dejavusans","axes.unicode_minus":True})

def plate(name, height, cols=1, rows=1):
    fig, axes = plt.subplots(rows,cols,figsize=(6.5,height),squeeze=False,
                             layout="constrained")
    fig.set_constrained_layout_pads(w_pad=.07,h_pad=.08,wspace=.08,hspace=.1)
    return fig, list(axes.flat)

def save(fig, name):
    fig.savefig(OUT/f"{name}.pdf",bbox_inches="tight",pad_inches=.035)
    plt.close(fig)

def canvas(name, height=2.1):
    fig=plt.figure(figsize=(6.5,height))
    ax=fig.add_axes([.015,.025,.97,.95]); ax.set(xlim=(0,10),ylim=(0,10)); ax.axis("off")
    return fig,ax

def label(ax,x,y,text,**kw):
    opts=dict(ha="left",va="center",fontsize=9.5,color=INK)
    opts.update(kw);return ax.text(x,y,text,**opts)

def arrow(ax,p,q,color=GRAY,style="-",width=1.25):
    ax.annotate("",xy=q,xytext=p,arrowprops=dict(arrowstyle="-|>",color=color,
                    lw=width,linestyle=style,mutation_scale=10,shrinkA=1,shrinkB=1))

def tag(ax,x,y,txt,color=GREEN):
    label(ax,x,y,txt,color=color,fontsize=8.8,fontweight="bold")

def panel(ax,title): ax.set_title(title,loc="left",fontweight="bold",pad=7)

def box(ax,x,y,w,h,c=GRAY,ls="--"):
    ax.add_patch(patches.Rectangle((x,y),w,h,fill=False,edgecolor=c,lw=1.4,linestyle=ls))

def ribbon(ax,y,l,r,c,ls="-",w=2.5):
    ax.plot([l,r],[y,y],color=c,lw=w,ls=ls,solid_capstyle="butt")
    ax.plot([l,r],[y,y],"|",ms=9,mew=1.4,color=c)

def ledger(name, rows, heights=5.5):
    """A left-hand sequence, with exact data and the passed object on the right."""
    fig,ax=canvas(name,heights)
    n=len(rows);ys=np.linspace(9.4,.65,n); x=.22
    for i,(phase,main,detail,col) in enumerate(rows):
        y=ys[i]
        if i<n-1: arrow(ax,(x,y-.17),(x,ys[i+1]+.18),GRAY)
        ax.scatter([x],[y],s=33,c=col,marker=["s","D","o","^"][i%4],zorder=4)
        tag(ax,.51,y,phase,col)
        label(ax,3.37,y+.17,main,fontsize=10.3,fontweight="bold")
        label(ax,3.37,y-.24,detail,fontsize=8.65,color=GRAY)
        if i<n-1:ax.plot([.51,9.9],[(y+ys[i+1])/2]*2,color=PALE,lw=.7)
    save(fig,name)

ledger("pipeline",[
 ("SOURCE","Trained weights and one neighborhood","Choose a target; specify the raw input region.",BLUE),
 ("FORWARD","Can the original model keep its winner?","DeepPoly passes numerical and symbolic bounds.",BLUE),
 ("BACKWARD","Work back from acceptable logits","CBC proposes intermediate pre-activation regions.",ORANGE),
 ("SEARCH","Try a shared format for this layer","Scale, round outward, deflate; discard empty targets.",ORANGE),
 ("GENERATE","Fix integer weights, bias and input box","The C harness instantiates this particular candidate.",GRAY),
 ("CHECK ROWS","For every block, check both extrema","A sign-aware affine lemma extends each check to its box.",GREEN),
 ("COMPOSE","Carry the checked post-ReLU bounds","Python preserves row order, candidate identity and scale.",GREEN),
 ("CHECK RIVALS","Use one symbolic vector for both logits","Only prefix-validated relations may restrict the box.",GREEN),
 ("CONCLUDE","Every input in the assumed integer box wins","Transfer to raw inputs additionally needs encoder coverage.",GREEN)
],6.38)

fig,ax=canvas("formats",1.53)
for y,title,expr,desc,c in [(7.5,"Binary floating point",r"$1.01_2\,\times\,2^1=2.5$","normalized significand × variable scale",BLUE),
 (2.8,"Signed fixed point",r"$0101_2\,/\,2^1=2.5$","stored integer × one declared grid step",GREEN)]:
    tag(ax,.1,y+1.1,title,c);label(ax,.1,y-.65,desc,fontsize=8.9)
    label(ax,6.25,y,expr,fontsize=14,color=c)
ax.plot([.1,9.7],[5.15,5.15],color=PALE)
save(fig,"formats")

fig,(ax,)=plate("grid",2.03)
v=np.arange(-8,8)/4; ax.axhline(0,color=GRAY,lw=.9);ax.scatter(v,v*0,s=19,color=GREEN,zorder=4)
ax.set(xlim=(-2.56,2.56),ylim=(-1.05,1.25),yticks=[],xticks=[-2,-1,0,.25,1,1.75],xlabel="decoded value • 16 codes, one step = 0.25")
for start,end,y,txt in [(-2.4,-2,.69,"−2.40 saturates"),(-.125,-.25,.69,"−0.125"),(.125,.25,-.65,"+0.125"),(.3,.25,.95,"0.30"),(2.4,1.75,.69,"2.40 saturates")]:
    tx=start if start not in (-.125,.125,.3) else {-.125:-.58,.125:.64,.3:.66}[start]
    ax.annotate(txt,(end,.05*np.sign(y)),(tx,y),ha="center",fontsize=8.6,color=ORANGE,
                arrowprops=dict(arrowstyle="->",color=ORANGE,lw=1))
ax.spines["left"].set_visible(False); save(fig,"grid")

fig,(ax,)=plate("boundary",2.54)
x=np.linspace(0,1.45);ax.plot(x,1.5*x,c=BLUE,label=r"source: $x_2=1.5x_1$")
ax.plot(x,x,"--",c=ORANGE,label=r"rounded: $x_2=x_1$")
ax.fill_between(x,x,1.5*x,color=ORANGE,alpha=.12)
ax.scatter([1],[1.4],s=35,marker="x",color=RED,zorder=4);ax.annotate("same input (1, 1.4)",(1,1.4),(.26,1.68),arrowprops=dict(arrowstyle="->",color=GRAY))
ax.set(xlabel=r"$x_1$",ylabel=r"$x_2$",xlim=(0,1.45),ylim=(0,2.05));ax.legend(loc="lower right",frameon=False,fontsize=8);save(fig,"boundary")

ledger("mac",[
 ("INPUT  ·  S = 4","Activation codes  (3, −2)","Decoded values:  0.75 and −0.50.",GRAY),
 ("WEIGHT  ·  S = 8","Weight codes  (5, 2)","Decoded values:  0.625 and 0.25.",ORANGE),
 ("WIDE MAC","5 × 3 + 2 × (−2) = 15 − 4 = 11","Each product and the accumulated sum have scale 32.",BLUE),
 ("RESCALE","+11 / 4 = 2.75 codes  →  3","Nearest integer with half ties away from zero.",GREEN),
 ("BIAS AND CLAMP","3 + (−1) = 2;  clip to [−16, 15]  →  2","Output is Q5/F3. Bias code −1 represents −0.125.",GREEN),
 ("HIDDEN OUTPUT","ReLU(2) = 2;  decoded value = 0.25","The output logit layer would omit ReLU.",GREEN)
],3.35)

fig,axs=plate("robust",2.29,2)
for ax in axs:
    ax.plot([0,1],[1,0],color=BLUE);ax.set(xlim=(0,1),ylim=(0,1),xticks=[0,1],yticks=[0,1],xlabel="feature 1",ylabel="feature 2")
panel(axs[0],"A  •  Two neighborhoods");panel(axs[1],"B  •  Six labeled test points")
box(axs[0],.15,.19,.2,.2,GREEN,"-");box(axs[0],.52,.24,.25,.25,RED,"--")
axs[0].scatter([.25,.645],[.29,.365],c=INK,s=18);axs[0].text(.05,.78,"one stays on one side",fontsize=8);axs[0].text(.44,.08,"one crosses",fontsize=8)
axs[1].scatter([.15,.3,.60],[.16,.24,.32],marker="o",s=24,color=GREEN,label="class A")
axs[1].scatter([.51,.64,.85],[.67,.82,.42],marker="^",s=32,color=BLUE,label="class B")
box(axs[1],.50,.22,.20,.20,RED);axs[1].legend(frameon=False,fontsize=7.6,loc="lower left");save(fig,"robust")

def sequence(name,stages,height=1.8):
    fig,ax=canvas(name,height);n=len(stages);step=10/n
    for i,(title,line,col) in enumerate(stages):
        x=i*step+step/2
        label(ax,x,6.6,title,ha="center",fontsize=10,fontweight="bold",color=col)
        label(ax,x,3.65,line,ha="center",fontsize=8.5,linespacing=1.5)
        if i<n-1:arrow(ax,(x+.19*step,8.7),(x+.81*step,8.7),col)
        ax.scatter([x],[8.7],s=23,c=col,marker=["s","D","o","^"][i%4])
    save(fig,name)

sequence("domains",[("Real box",r"$x\in B_\epsilon(x_0)$"+"\nvalid raw inputs",BLUE),("Encoder image",r"$q(B)$"+"\ncodes actually produced",ORANGE),("Assumed box",r"$A^1$"+"\nfirst C obligation",GRAY),("Integer logits",r"$\hat y_t>\hat y_j$"+"\ninside the checked box",GREEN)])

fig,axs=plate("abstract",2.42,2)
ax=axs[0];panel(ax,"A  •  Reachable joint states")
vertices=[(.15,.25),(.55,.20),(.85,.65),(.45,.70)]
ax.add_patch(patches.Polygon(vertices,closed=True,facecolor="#d8e7f0",edgecolor=BLUE,lw=1.5))
box(ax,.15,.20,.7,.5);ax.plot(.8,.25,"x",color=RED)
ax.set(xlim=(0,1),ylim=(0,1),xlabel=r"$a_1$",ylabel=r"$a_2$",xticks=[0,1],yticks=[0,1])
ax=axs[1];panel(ax,"B  •  Copies of a single input")
ax.plot([0,1],[0,1],color=BLUE,lw=2,label="reachable: u = v");box(ax,0,0,1,1)
ax.plot(1,0,"x",color=RED);ax.text(.52,.12,"u − v = 1",fontsize=8)
ax.set(xlim=(-.1,1.1),ylim=(-.1,1.1),xticks=[0,1],yticks=[0,1],xlabel="copy u",ylabel="copy v");ax.legend(fontsize=8,frameon=False);save(fig,"abstract")

fig,axs=plate("relu",2.05,3)
for ax,(lo,hi,title) in zip(axs,[(-3,-1,"A  •  Inactive"),(1,3,"B  •  Active"),(-1,3,"C  •  Unstable")]):
    x=np.linspace(lo,hi);y=np.maximum(0,x);ax.plot(x,y,c=BLUE,lw=2.2)
    if lo<0<hi:
        up=hi*(x-lo)/(hi-lo);ax.fill_between(x,y,up,color=ORANGE,alpha=.16)
        ax.plot(x,up,"--",color=ORANGE);ax.plot(x,x,":",color=GRAY,alpha=.7)
    ax.axhline(0,c=GRAY,lw=.6);ax.set(xlabel="pre-activation",xticks=[lo,hi],ylim=(-.35,3.35),yticks=[0,3]);panel(ax,title)
axs[0].set_ylabel("activation");save(fig,"relu")

sequence("forward",[("Input","x ∈ [−1, 1]",BLUE),("Affine","z = 2x + 1\n[−1, 3]",BLUE),("ReLU","h ≥ 0; h ≥ z\nh ≤ ¾(z + 1)",BLUE),("Logits","t = h + 4; j = h\n[4, 7] vs [0, 3]",GREEN)])

fig,axs=plate("inverse",2.3,2);ax=axs[0];panel(ax,"A  •  Pull an interval back")
x=np.linspace(-.5,3);ax.plot(x,2*x+1,c=BLUE);ax.axhspan(3,5,color=ORANGE,alpha=.13)
for v in [1,2]:ax.plot([v,v],[-.5,2*v+1],"--",c=GRAY,lw=.9)
ribbon(ax,-.11,1,2,ORANGE);ax.set(xlim=(-.25,2.9),ylim=(-.3,7),xticks=[0,1,2],yticks=[1,3,5],xlabel="input x",ylabel="output 2x + 1")
ax=axs[1];panel(ax,"B  •  Compare two sets")
x=np.linspace(0,1);ax.fill_between(x,1-x,1,facecolor="#f4e4d5",alpha=.8)
ax.plot(x,1-x,"--",color=ORANGE);ax.plot([.38,.73],[.82,.62],color=BLUE,lw=4)
ax.text(.48,.9,"admissible",fontsize=8);ax.text(.05,.28,"boundary: h₁ + h₂ = 1",fontsize=8);ax.set(xlim=(0,1),ylim=(0,1),xticks=[0,1],yticks=[0,1],xlabel="hidden coordinate 1",ylabel="hidden coordinate 2");save(fig,"inverse")

fig,ax=canvas("backward",1.97)
for xpos,name in [(1,"Input region"),(4.9,"Hidden interface"),(8.85,"Strict margins")]:
    label(ax,xpos,5.1,name,ha="center",fontsize=10.5,fontweight="bold");ax.scatter([xpos],[6.45],s=26,c=GRAY)
for start,end in [(8.85,4.9),(4.9,1)]:arrow(ax,(start,7.35),(end+.12,7.35),ORANGE)
for start,end in [(1,4.9),(4.9,8.85)]:arrow(ax,(start,2.95),(end-.12,2.95),GREEN)
label(ax,5,9.4,"Backward: propose intermediate regions from the desired output",color=ORANGE,ha="center")
label(ax,5,1.2,"Forward: try formats and check the resulting integer program",color=GREEN,ha="center")
save(fig,"backward")

fig,(ax,)=plate("expansion",1.98)
for i,s in enumerate([0,.5,1]):
    ribbon(ax,i,-s,1+s,ORANGE if i<2 else RED)
    ax.text(-1.48,i,f"s = {s:g}",va="center",fontsize=8)
ax.axvline(2,ls="--",c=RED,lw=1.2);ax.text(2.05,1.1,"first possible\nviolation",fontsize=8,va="center",color=RED)
ax.set(xlim=(-1.55,2.85),ylim=(-.4,2.45),yticks=[],xticks=[-1,0,1,2],xlabel="intermediate coordinate z");ax.spines["left"].set_visible(False);save(fig,"expansion")

fig,(ax,)=plate("lattice",2.42)
for y,l,r,txt,c in [(3,.8,9.6,"scaled real interval",BLUE),(2,1,9,"inside lattice",GREEN),(1,0,10,"outward integer hull",ORANGE),(0,3,7,"deflated target",GRAY)]:
    ribbon(ax,y,l,r,c);ax.text(-.55,y,txt,ha="right",va="center",fontsize=8.6)
for i in range(11):ax.scatter(i,1,s=15,c=ORANGE,zorder=3)
ax.set(xlim=(-4.1,10.45),ylim=(-.45,3.65),yticks=[],xticks=range(11),xlabel="integer code at S = 8");ax.spines["left"].set_visible(False);save(fig,"lattice")
sequence("budget",[("Weights","ceil[(3 + 2) / 8]\n= 1 code",ORANGE),("Round + bias","½ + ½\n≤ 1 code",ORANGE),("Inherited","ceil[(8/4) × ½ × 1]\n= 1 code",ORANGE),("Allowance","1 + 1 + 1\n= 3 output codes",GREEN)])

fig,ax=canvas("search",2.27)
nodes=[(1.4,5,"Start"),(4.3,8.3,"Layer 1 · F = 3"),(4.3,2.4,"Layer 1 · F = 4"),(8.2,9.2,"F = 3  /  empty"),(8.2,6.2,"F = 4  /  timeout"),(8.2,2.4,"Layer 2 · F = 3  /  passes")]
for (a,b,c) in [(0,1,ORANGE),(0,2,ORANGE),(1,3,RED),(1,4,RED),(2,5,GREEN)]:
    x,y,_=nodes[a];xx,yy,_=nodes[b];arrow(ax,(x+.72,y),(xx-1.26,yy),c)
for i,(x,y,txt) in enumerate(nodes):label(ax,x,y,txt,ha="center",fontsize=9.2,color=RED if i in (3,4) else GREEN if i==5 else INK,fontweight="bold")
label(ax,5,.55,"After this branch is exhausted, revisit the preceding layer.",ha="center",fontsize=8.4);save(fig,"search")

sequence("bmc",[("C harness","assume(A)\nassert(G)",GRAY),("Symbolic C","unroll loops\nname each write",BLUE),("SMT query","A ∧ Cₖ ∧ ¬G\nfixed-width bits",ORANGE),("Outcome","SAT: witness\nUNSAT: excluded",GREEN)])
fig,ax=canvas("vc",2.1)
for x in range(-1,5):
    xpos=1.85+(x+1)*1.4; inside=0<=x<=2
    ax.scatter([xpos],[6.5],s=95,facecolor=GREEN if inside else "white",edgecolor=GREEN if inside else GRAY,marker="s" if inside else "o")
    label(ax,xpos,4.7,str(x),ha="center")
    if inside:label(ax,xpos,2.55,"✓" if x+1<=3 else "×",color=GREEN,ha="center",fontsize=14)
label(ax,.1,6.5,"input",fontsize=8.5);label(ax,.1,2.55,"x+1 ≤ 3",fontsize=8.5);label(ax,5.4,9.1,"Allowed inputs: integer x from 0 through 2",ha="center",fontweight="bold")
save(fig,"vc")
sequence("unwind",[("Entry","s₀ = 0\ni₀ = 0",GRAY),("Iteration 1","s₁ = s₀ + a[0]\ni₁ = 1",BLUE),("Iteration 2","s₂ = s₁ + a[1]\ni₂ = 2",BLUE),("Exit check","i₂ ≥ 2\nno third iteration",GREEN)])

fig,axs=plate("extrema",2.6,2);xs=np.linspace(0,2,60);ys=np.linspace(1,3,60);X,Y=np.meshgrid(xs,ys)
for ax in axs:
    box(ax,0,1,2,2,GRAY,"-");ax.set(xlim=(-.3,2.3),ylim=(.65,3.35),xticks=[0,1,2],yticks=[1,2,3],xlabel="x",ylabel="y")
panel(axs[0],"A  •  Two arbitrary corners")
for x,y,z in [(0,1,-1),(2,3,1),(0,3,-5),(2,1,5)]:
    axs[0].scatter(x,y,marker="o" if (x,y) in [(0,1),(2,3)] else "x",c=GRAY if (x,y) in [(0,1),(2,3)] else GREEN,s=35)
    axs[0].annotate(f"{z:+d}",(x,y), xytext=(6 if x==0 else -18,5 if y==1 else -12),textcoords="offset points",fontsize=9,fontweight="bold")
panel(axs[1],"B  •  Level sets of 3x − 2y + 1")
cs=axs[1].contour(X,Y,3*X-2*Y+1,levels=[-4,-2,0,2,4],colors=BLUE,linewidths=.85);axs[1].clabel(cs,fontsize=7)
axs[1].plot(0,3,"v",c=GREEN);axs[1].plot(2,1,"^",c=GREEN);save(fig,"extrema")
ledger("endpoint",[
 ("MATHEMATICS","Weight signs select coordinate endpoints","Minimum chooses low for w ≥ 0, high for w < 0; reverse for max.",BLUE),
 ("EXACT INTEGER","MAC → round → bias → clamp","Ordered endpoint images bound every intermediate input value.",GREEN),
 ("CHECKED C","Lower and upper fit the target and enclosure","ESBMC checks this fixed row, scale, parameters and box.",GREEN),
 ("CONSEQUENCE","Every admitted input satisfies the row contract","Requires defined arithmetic and a faithful deployed transition.",GRAY)
],2.55)

fig,axs=plate("contracts",2.08,2)
ax=axs[0];panel(ax,"A  •  One layer")
for y,l,r,name,c in [(2,-2,1,"input A",GRAY),(1,-3,8,"pre",BLUE),(0,0,8,"ReLU",GREEN)]:
    ribbon(ax,y,l,r,c);ax.text(-3.6,y,name,ha="right",va="center",fontsize=8)
ax.set(xlim=(-6.7,8.6),ylim=(-.6,2.6),yticks=[],xticks=[-3,0,5,8],xlabel="integer codes (each row's scale)")
ax=axs[1];panel(ax,"B  •  Next-layer assumptions")
for y,l,r,name,c in [(3,0,5,"reachable hull",GREEN),(2,0,5,"exact",GREEN),(1,-1,7,"looser",GRAY),(0,0,4,"excludes 5",RED)]:
    ribbon(ax,y,l,r,c);ax.text(-1.45,y,name,ha="right",va="center",fontsize=8)
ax.set(xlim=(-6.2,7.5),ylim=(-.55,3.55),yticks=[],xticks=[0,4,5,7],xlabel="same outgoing activation scale")
for ax in axs:ax.spines["left"].set_visible(False)
save(fig,"contracts")

fig,(ax,)=plate("tighten",2.2)
for y,l,r,title,c in [(3,-3,8,"contract G",BLUE),(2,-1,5,"checked E",GREEN),(1,0,8,"ordinary ReLU",GRAY),(0,0,5,"tightened ReLU",GREEN)]:
    ribbon(ax,y,l,r,c);ax.text(-3.55,y,title,va="center",ha="right",fontsize=9)
ax.set(xlim=(-7.8,8.5),ylim=(-.6,3.6),yticks=[],xticks=[-3,-1,0,5,8],xlabel="same-scale integer codes");ax.spines["left"].set_visible(False);save(fig,"tighten")
sequence("induction",[("Base","u ∈ A¹\nfix one execution",GRAY),("Step 1","φ₁(u) ∈ H¹\nH¹ ⊆ A²",GREEN),("Step 2","φ₂(φ₁(u)) ∈ H²\nH² ⊆ A³",GREEN),("Finish","check each rival\non final interface",GREEN)])

fig,ax=canvas("blocks",2.5)
for r,b in enumerate((0,10,5,2,1)):
    y=8.85-1.76*r;label(ax,.1,y,f"β = {b}",fontweight="bold"); size=b or 10
    for i in range(10):
        ix=1.8+i*.73
        ax.text(ix+.27,y,str(i+1),ha="center",va="center",fontsize=8)
        if i%size==0:box(ax,ix-.07,y-.56,.73*min(size,10-i)-.09,1.12,BLUE if b==0 else GREEN,"-" if b else "--")
    label(ax,9.25,y,str((10+size-1)//size),ha="center")
label(ax,9.25,9.92,"groups",ha="center",fontsize=8)
save(fig,"blocks")

def read(name):
    with (RECORDS/name).open() as f:return list(csv.DictReader(f))
block=read("figure_block_cost.csv")
fig,axs=plate("cost",3.16,2,2)
for ax,(key,word,fmt) in zip(axs,[("max_hidden_query_s","Max hidden query (s)",".1f"),("peak_hidden_query_mib","Hidden peak RSS (MiB)",".0f"),("calls","All ESBMC calls",".0f"),("runtime_s","Pipeline wall (s)",".1f")]):
    rs=sorted((r for r in block if r["model"]=="MNIST 10"),key=lambda r:int(r["beta"]))
    vals=[float(r[key]) for r in rs]; ax.bar(range(3),vals,color=[GREEN,"#438778","#73a49b"],width=.56)
    for i,v in enumerate(vals):ax.text(i,v+max(vals)*.045,format(v,fmt),ha="center",fontsize=8.7)
    ax.set(xticks=[0,1,2],xticklabels=["β=1","β=2","β=5"],ylim=(0,max(vals)*1.4));ax.yaxis.set_major_locator(ticker.MaxNLocator(3,integer=True));panel(ax,word)
save(fig,"cost")

fig,axs=plate("margins",2.26,2);ax=axs[0];panel(ax,"A  •  Independent ranges")
ribbon(ax,1,1,4,BLUE);ribbon(ax,0,0,3,ORANGE);ax.axvspan(1,3,alpha=.12,color=GRAY)
ax.set(xlim=(-.2,4.2),ylim=(-.6,1.6),yticks=[0,1],yticklabels=["rival","target"],xticks=range(5),xlabel="logit")
ax=axs[1];panel(ax,"B  •  One common h")
ax.plot([0,3],[1,4],color=BLUE,label="target: h+1");ax.plot([0,3],[0,3],"--",color=ORANGE,label="rival: h")
ax.plot([1.8,1.8],[1.8,2.8],color=GREEN,lw=2);ax.set(xlabel="h",xticks=range(4),yticks=[0,2,4],ylabel="logit");ax.legend(frameon=False,fontsize=8);save(fig,"margins")

fig,axs=plate("cuts",2.27,2)
for ax in axs:
    box(ax,0,0,1,1,GRAY);ax.plot([0,1],[0,1],color=GREEN,lw=2);ax.set(xlim=(-.08,1.08),ylim=(-.08,1.08),xticks=[0,1],yticks=[0,1],xlabel=r"$h_1$",ylabel=r"$h_2$")
panel(axs[0],"A  •  Box abstraction");axs[0].scatter([0],[1],c=RED,marker="x",s=46);axs[0].text(.09,.89,"spurious (0, 1)",fontsize=8)
panel(axs[1],"B  •  A validated strip");x=np.linspace(0,1)
axs[1].fill_between(x,np.maximum(0,x-.15),np.minimum(1,x+.15),color=GREEN,alpha=.15)
axs[1].plot(x,np.clip(x+.15,0,1),":",c=GREEN);axs[1].plot(x,np.clip(x-.15,0,1),":",c=GREEN)
axs[1].text(.30,.1,"|h₁ − h₂| ≤ 0.15",fontsize=8)
save(fig,"cuts")
sequence("cuttest",[("Propose","direction + bounds\nfrom the real prefix",ORANGE),("Translate","integer direction;\nround and widen",ORANGE),("Validate","symbolic input;\nrun exact prefix",GREEN),("Use or drop","proved → assume\ntimeout → discard",GRAY)])

ledger("proof",[
 ("GUIDANCE  /  ◇","Source screen and backward proposals","Choose candidate tensors and formats; freeze their identity.",ORANGE),
 ("PREMISES  /  □","Common C semantics and arithmetic range","The kernels must agree; every intermediate must fit.",GRAY),
 ("CHECK  /  ●","Both extrema satisfy each row enclosure","Generated C assertions, with the required loop bounds.",GREEN),
 ("LEMMA  /  △","Order extends two checks to the full box","Signs select affine extrema; the post-MAC map is monotone.",BLUE),
 ("ARGUMENT  /  △","Reassemble all rows and propagate ReLU","Same box and format per block, no missing row.",BLUE),
 ("HANDOFF  /  □","Successor receives the checked interface","Python must preserve bounds, scale and candidate.",GRAY),
 ("CHECK  /  ●","Validate cuts and check all output rivals","Use shared hidden vector; ties violate strict dominance.",GREEN),
 ("THEOREM  /  ∀","Every encoded u in the first box has winner t","Local checks plus induction close the encoded-domain proof.",GREEN),
 ("EXTRA  /  ?","For raw inputs, prove q(B) ⊆ A¹","Independent encoder inclusion remains an additional obligation.",RED),
],6.05)

fig,axs=plate("coverage",2.16,2);ax=axs[0];panel(ax,"A  •  Magnified half tie")
ax.axhline(0,c=GRAY,lw=1);ax.axvline(0,c=ORANGE,ls="--")
ax.plot(-1,0,"o",c=BLUE);ax.plot(0,0,"D",c=ORANGE)
ax.annotate("true lower\n→ code 0",(-1,0),(-1.17,.6),ha="center",fontsize=9,arrowprops=dict(arrowstyle="->",color=BLUE))
ax.annotate("float32 lower\n→ code 1",(0,0),(.22,-.65),ha="center",fontsize=9,arrowprops=dict(arrowstyle="->",color=ORANGE))
ax.set(xlim=(-1.6,.8),ylim=(-.95,1),yticks=[],xticks=[-1,0],xticklabels=["−1","0"],xlabel=r"offset from 0.0625  ($10^{-12}$)")
ax=axs[1];panel(ax,"B  •  Image of the input box")
for y,lo,t,c in [(1,0,"needed",BLUE),(0,1,"assumed",GREEN)]:
    ax.scatter(np.arange(lo,9),np.ones(9-lo)*y,s=21,c=c,marker="s" if lo else "o")
ax.scatter([0],[0],s=44,marker="x",c=RED)
ax.set(xlim=(-.5,8.5),ylim=(-.7,1.7),yticks=[0,1],yticklabels=["assumed","needed"],xticks=[0,1,4,8],xlabel="integer input code")
for ax in axs:ax.spines["left"].set_visible(False)
save(fig,"coverage")

ledger("worked",[
 ("INPUT","B = [¼, ½] × [0, ¼];  target t","Identity normalization; exact endpoints; radius ⅛.",BLUE),
 ("SOURCE","z₁ ∈ [0, ½],  z₂ ∈ [−⅛, ⅜]","Separate target lower 2 > rival upper 1.75.",BLUE),
 ("PROPOSAL","Choose P = [−½, 1]² by inspection","The real suffix has constant target advantage 2.",ORANGE),
 ("FORMAT","Q6/F3;  A¹ = [2, 4] × [0, 2]","Hidden rows (8, −8) and (8, 8); bias 0 and −3.",ORANGE),
 ("CONTRACT","δ = 2;  [−4, 8] → [−2, 6] → [−4, 8]","Each row's accepted interval is the expanded target.",ORANGE),
 ("HIDDEN","MACs [0, 32], [16, 48]","Divide by 8, add biases: E₁ = [0, 4], E₂ = [−1, 3].",GREEN),
 ("COMPOSE","β = 1; both blocks pass algebraically","ReLU and intersection give A² = [0, 4] × [0, 3].",GREEN),
 ("OUTPUT","Target 2u + 2v + 16; rival 2u + 2v","Maximum target 30 < 31; the margin is 16 codes.",GREEN),
 ("TRANSFER","q(B) ⊆ A¹ by monotone endpoint encoding","Therefore the winner is strict throughout this toy real box.",GREEN),
],6.1)

cohort=read("cohort_summary.csv")
fig,axs=plate("cohort",2.6,2)
names=[r["model"].replace("10x10","10×10") for r in cohort]; yy=np.arange(len(names))
for ax,title in zip(axs,["A  •  Pipeline wall (s)","B  •  Nominal packed saving (%)"]):panel(ax,title)
for i,r in enumerate(cohort):
    d=json.loads(r["runtime_s"]);axs[0].plot([d["q1"],d["q3"]],[i,i],c=GRAY,lw=2.5);axs[0].plot(d["median"],i,"o",c=BLUE,ms=5)
    v=json.loads(r["nominal_packed_saving_pct"])["mean"];axs[1].barh(i,v,color="#719990",height=.43);axs[1].text(v+1,i,f"{v:.1f}",va="center",fontsize=8.2)
for ax in axs:ax.set_ylim(len(names)-.45,-.55)
axs[0].set(yticks=yy,yticklabels=names,xscale="log",xlabel="median and interquartile interval")
axs[1].set(yticks=[],xlim=(0,90),xlabel="relative to float32");save(fig,"cohort")

fig,(ax,)=plate("cover",2.55)
for a in range(2,5):
    vals=[(max(0,a-b),max(0,a+b-3)) for b in range(3)]
    ax.plot([p[0] for p in vals],[p[1] for p in vals],ls=":",color=BLUE,lw=.85)
    ax.scatter(*zip(*vals),s=34,c=BLUE,zorder=3)
box(ax,0,0,4,3,GREEN);ax.text(4.2,2.75,"checked interface",color=GREEN,fontsize=10.5)
ax.text(4.2,1.95,"reachable activations",color=BLUE,fontsize=10.5)
ax.plot([4.16,4.56],[2.36,2.36],ls="--",c=GREEN);ax.plot(4.3,1.56,"o",c=BLUE)
ax.set(xlim=(-.3,7.1),ylim=(-.29,3.4),xticks=range(5),yticks=range(4),
       xlabel="first hidden activation (integer codes)",ylabel="second activation")
save(fig,"cover")

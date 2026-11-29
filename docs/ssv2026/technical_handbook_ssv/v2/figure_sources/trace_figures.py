"""Editable vector illustrations for edition two, in certificate code units."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import FancyBboxPatch
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "figures"
BLUE, ORANGE, GREEN, GRAY = "#245c7d", "#995019", "#126552", "#495b65"
LIGHT = "#eaf1f4"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "pdf.fonttype": 42})

def save(fig, name):
    fig.savefig(OUT / (name + ".pdf"), bbox_inches="tight", pad_inches=.045)
    plt.close(fig)

def box(ax, x, y, w, h, title, detail="", tone=BLUE, fill=LIGHT, fs=9.2):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2), w,h,
                 boxstyle="round,pad=0.006,rounding_size=0.018",
                 facecolor=fill, edgecolor=tone, lw=1))
    if detail:
        ax.text(x, y+h*.16, title, ha="center",va="center", color=tone,weight="bold",fontsize=fs)
        ax.text(x,y-h*.21,detail, ha="center",va="center",color="#23323a",fontsize=fs-.65)
    else:
        ax.text(x,y,title,ha="center",va="center",color=tone,weight="bold",fontsize=fs)

def arrow(ax, start, end):
    ax.annotate("",end,start,arrowprops=dict(arrowstyle="-|>",color=GRAY,lw=1.05,
                                             shrinkA=1.5,shrinkB=1.5,mutation_scale=10))

def canvas(width,height):
    fig,ax=plt.subplots(figsize=(width,height))
    ax.set(xlim=(0,1),ylim=(0,1))
    ax.axis("off")
    fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
    return fig,ax

def strided():
    fig,ax=plt.subplots(figsize=(6.5,1.84),layout="constrained")
    W=np.array([[2,-1,0,0,1,2,0,0],[0,-1,2,-1,0,1,1,2]])
    ax.imshow(np.sign(W),cmap=ListedColormap(["#f2d9c0","#f3f4f2","#bad5df"]),aspect="auto",vmin=-1,vmax=1)
    for (i,j),v in np.ndenumerate(W):
        ax.text(j,i,f"{v:+}" if v else "·",ha="center",va="center",fontsize=12)
    ax.axvline(3.5,color="white",lw=4)
    ax.set_xticks(range(8),[f"$x_{i}$" for i in range(4)]+[f"$y_{i}$" for i in range(4)])
    ax.set_yticks([0,1],["window 0","window 1"])
    ax.set_xlabel("input coordinate")
    ax.set_title("Kernel rows before adding each bias of 1",loc="left",fontsize=11)
    ax.tick_params(length=0)
    save(fig,"strided")

def testdag():
    fig,ax=canvas(7.0,3.6)
    nodes=[(.24,.92,.45,.13,"Clipped byte box + pinned source","ordered weights, HWC layout, encoder"),
           (.76,.92,.43,.13,"Shared arithmetic lemmas","round, clamp, ReLU; representable domains"),
           (.5,.72,.90,.12,"Verified endpoints, links and source binding","signed row extrema + monotone transfer establish box-backed sides"),
           (.5,.51,.90,.13,"Close dependencies for the candidate affine and activation steps","L3[10] raw sides and L2[25] lower come from earlier chains"),
           (.28,.305,.48,.13,"42 raw target-minus-rival chains",r"byte corner: $r_{40}-r_{38} \geq 584$"),
           (.77,.305,.40,.13,"Two raw target-logit chains",r"raw target: $2137 \leq r_{40} \leq 4298$"),
           (.50,.085,.86,.13,"For every admitted byte array, clamped class 40 wins","trusted collector binds every rival and both saturation conditions")]
    for start,end in [((.24,.85),(.30,.785)),((.76,.85),(.70,.785)),((.5,.655),(.5,.58)),
                      ((.36,.44),(.28,.375)),((.64,.44),(.77,.375)),
                      ((.28,.235),(.43,.155)),((.77,.235),(.57,.155))]:
        arrow(ax,start,end)
    for i,(x,y,w,h,head,body) in enumerate(nodes):
        box(ax,x,y,w,h,head,body,GREEN if i==6 else BLUE,"#e5f2eb" if i==6 else LIGHT,9.2)
    save(fig,"testdag")

def gapplot():
    fig,ax=plt.subplots(figsize=(6.4,2.15),layout="constrained")
    z=np.arange(-311,510)
    g=(-10496*np.maximum(z,0)+6515*z)/1e6
    ax.plot(z,g,color=BLUE,lw=2)
    ax.axhline(-2026329/1e6,color=ORANGE,ls="--")
    ax.scatter([-311,0,509],[g[0],0,g[-1]],color=BLUE,s=20,zorder=3)
    ax.annotate("−2,026,165",(-311,g[0]),(8,9),textcoords="offset points",fontsize=9)
    ax.annotate("−2,026,329",(509,g[-1]),(-4,10),textcoords="offset points",ha="right",fontsize=9)
    ax.set(xticks=[-311,0,509],xlabel="raw pre-activation z, L3 neuron 10",
           ylabel="signed gap (millions)",ylim=(-2.24,.18))
    ax.spines[["right","top"]].set_visible(False)
    save(fig,"testgap")

def toyfull():
    fig,ax=canvas(6.3,6.92)
    box(ax,.50,.932,.88,.095,"Three shared bytes   ·   27 possible inputs",
        "center (1, 1, 1)   •   radius 1   •   each code ∈ {0, 1, 2}",fs=10.5)
    for x in [.245,.755]: arrow(ax,(.5,.88),(x,.814))
    box(ax,.245,.768,.45,.085,"Window 0   ·   (x₀, x₁)","δ₀ = x₀ − x₁",fs=10.3)
    box(ax,.755,.768,.45,.085,"Window 1   ·   (x₁, x₂)","δ₁ = x₁ − x₂",fs=10.3)
    for x in [.245,.755]: arrow(ax,(x,.721),(x,.661))
    box(ax,.5,.612,.93,.09,"Each window uses opposite zero-bias kernels",
        "RHAZ(±128δⱼ / 256) gives rⱼ and −rⱼ, both in [−1, 1]",fs=10.3)
    arrow(ax,(.5,.565),(.245,.494));arrow(ax,(.5,.565),(.755,.494))
    box(ax,.245,.434,.45,.108,"Independent boxes",
        "four h entries in [0, 1]\nrival ≤ 4  →  margin ≥ −1",GRAY,"#f1f3f2",10)
    box(ax,.755,.434,.45,.108,"Paired ReLU chords",
        "2h⁺ ≤ 1+rⱼ,  2h⁻ ≤ 1−rⱼ\nso h⁺ + h⁻ ≤ 1 per window",GREEN,"#e5f2eb",10)
    arrow(ax,(.755,.377),(.5,.302))
    box(ax,.50,.247,.90,.094,"Exact dense output and certificate substitution",
        "D = 65,536   •   C starts at 3D   •   four intercepts of −D/2",fs=10.2)
    arrow(ax,(.5,.196),(.5,.128))
    box(ax,.50,.073,.90,.095,"Opposite raw terms cancel   →   Dm ≥ D   →   m ≥ 1",
        "source weights + odd rounding + clamp range + two shared-input links",GREEN,"#e5f2eb",10)
    save(fig,"toyfull")


def testoverlap():
    from matplotlib.patches import Rectangle
    fig,axes=plt.subplots(1,2,figsize=(6.5,1.75),layout="constrained")
    for ax,start,yoff,label in zip(axes,[4,6],[2,0],["output (2, 3)","output (3, 3)"]):
        for dy in range(3):
            for dx in range(3):
                selected=(dy==yoff and dx==1)
                valid=(start+dy<8 and dx<2)
                color="#e5f2eb" if selected else ("#eaf1f4" if valid else "white")
                ax.add_patch(Rectangle((dx,dy),1,1,facecolor=color,edgecolor=GREEN if selected else GRAY,
                                       ls="-" if valid else "--", lw=2 if selected else .8))
                label_cell=("6, 7" if selected else (f"{start+dy}, {6+dx}" if valid else "pad"))
                ax.text(dx+.5,dy+.5,label_cell,ha="center",va="center",fontsize=10,
                        color=GREEN if selected else GRAY, fontweight="bold" if selected else "normal")
        ax.set(xlim=(-.02,3.02),ylim=(3.02,-.02),aspect="equal")
        ax.axis("off");ax.set_title(label+"  ·  input positions",fontsize=10)
    save(fig,"testoverlap")

if __name__ == "__main__":
    testoverlap()
    strided()
    testdag()
    gapplot()
    toyfull()

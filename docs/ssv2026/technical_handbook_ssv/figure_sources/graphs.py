"""Topology and proof-diagram plates. All arrows run from a prerequisite to its consumer."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

def diagram(width,height):
    fig,ax=plt.subplots(figsize=(width,height))
    fig.subplots_adjust(left=.015,right=.985,top=.98,bottom=.02)
    ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
    return fig,ax
def node(ax,x,y,w,h,title,detail,col):
    box=FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.006,rounding_size=.008',
                       facecolor='white',edgecolor=col,lw=1.3,zorder=2)
    ax.add_patch(box)
    ax.text(x,y+.14*h,title,va='center',ha='center',fontsize=9.3,color=col,weight='bold',zorder=3)
    ax.text(x,y-.23*h,detail,va='center',ha='center',fontsize=8.0,color='#273843',zorder=3)
def arr(ax,p,q,col,linestyle='-'):
    ax.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle='-|>',lw=1.15,
                color=col,linestyle=linestyle,mutation_scale=9,shrinkA=1,shrinkB=1),zorder=1)
def graphs(save,blue,orange,green,gray,purple):
    f,a=diagram(6.65,6.35)
    node(a,.5,.94,.59,.083,'Frozen reference C and input interface','Q7.8 arithmetic, weights, bias and channel order',gray)
    a.text(.24,.815,'OFFLINE VERIFICATION',ha='center',color=blue,fontsize=9.5,weight='bold')
    a.text(.76,.815,'ON-TARGET EVALUATION',ha='center',color=purple,fontsize=9.5,weight='bold')
    for x in [.24,.76]:arr(a,(.5,.89),(x,.845),gray)
    for x,y,title,detail,c in [
        (.24,.72,'Declare a byte neighborhood','One labelled resized image at radius one',blue),
        (.24,.585,'Forward boxes and integer finder','Box screen → candidate margin chains',orange),
        (.24,.45,'Export facts and dependencies','Verified box blocks supply cited sides',orange),
        (.24,.315,'ESBMC + Z3','Check C arithmetic and symbolic lemmas',green),
        (.24,.18,'Trusted Python composition','Check identity, references and all roots',gray),
        (.24,.045,'Conditional robustness','All 42 clamped margins ≥ 1 in this region',green),
        (.76,.72,'Build native executables','Reference int64, compact int16, float32',purple),
        (.76,.54,'Run the validation corpus','AArch64 process on the VIM3 under AAOS',purple),
        (.76,.36,'Compare and measure','43 logits, latency distributions, peak RSS',purple),
        (.76,.18,'Empirical deployment evidence','Agreement and cost on measured runs',purple)]:
        node(a,x,y,.445,.08,title,detail,c)
    for x,ys,col in [(.24,[.72,.585,.45,.315,.18,.045],blue),(.76,[.72,.54,.36,.18],purple)]:
        for hi,lo in zip(ys,ys[1:]):arr(a,(x,hi-.049),(x,lo+.049),col)
    a.plot([.50,.50],[.04,.79],ls=':',lw=.8,c=gray)
    save(f,'overview')
    f,a=diagram(6.6,2.65)
    for x1,y1,x2,y2,c in [
        (.12,.74,.32,.78,blue),(.12,.48,.32,.78,blue),
        (.12,.48,.32,.25,blue),(.12,.19,.32,.25,blue),
        (.51,.78,.64,.78,orange),(.51,.25,.64,.25,orange),
        (.79,.78,.95,.50,green),(.79,.25,.95,.50,green)]:
        arr(a,(x1,y1),(x2,y2),c)
    for y,t in [(.77,'x₀'),(.49,'x₁'),(.20,'x₂')]:a.text(.06,y,t,ha='center',va='center',color=blue,weight='bold',fontsize=13)
    for y,j in [(.78,'0'),(.25,'1')]:
        node(a,.42,y,.18,.29,'Window '+j,'A and −A',blue)
        node(a,.71,y,.16,.27,'ReLU pair','h⁺, h⁻',orange)
    a.text(.98,.52,'Σh',ha='center',va='center',color=green,weight='bold',fontsize=13)
    a.text(.98,.31,'rival',ha='center',color=green,fontsize=8.5)
    a.text(.50,.017,'At both positions A = (128, −128). Target row: all weights 0, bias 3.',ha='center',fontsize=8.5)
    save(f,'toynet')
    f,a=diagram(6.6,2.15)
    for x,y,w,title,detail,c in [( .16,.74,.28,'Byte region','image + encoder',gray),(.16,.24,.28,'Earlier raw side','box block or chain',blue),
     (.51,.64,.29,'L2 neuron chain','s0 … s5 → r ≤ 18',orange),(.84,.64,.26,'Dependent step','e.g. ReLU upper side',orange),
     (.51,.19,.29,'Other roots','margin and clamp facts',green),(.84,.19,.26,'Classification','all rivals covered',green)]:
        node(a,x,y,w,.26,title,detail,c)
    for p,q in [((.305,.72),(.355,.67)),((.30,.27),(.36,.52)),((.662,.64),(.70,.64)),
                ((.845,.50),(.845,.34)),((.662,.19),(.70,.19))]:arr(a,p,q,gray)
    save(f,'factdag')


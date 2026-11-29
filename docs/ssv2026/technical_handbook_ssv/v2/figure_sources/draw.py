"""Regenerate handbook figures from explicit mathematical examples and archived tables."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import ListedColormap
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT.parents[1] / 'presentation_sbesc2026'
OUT = ROOT / 'figures'
OUT.mkdir(exist_ok=True)
BLUE, ORANGE, GREEN, RED, GRAY, PURPLE = '#24608a','#a85121','#176b58','#a33b3c','#52636b','#674a87'
plt.rcParams.update({'font.size':9.2,'axes.spines.top':False,'axes.spines.right':False,
                     'pdf.fonttype':42,'axes.titlesize':10,'axes.titleweight':'bold','axes.labelsize':9})
def plate(n=1,height=2.15):
    f,axes=plt.subplots(1,n,figsize=(6.6,height),layout='constrained',squeeze=False)
    return f,axes[0]
def save(f,name):
    f.savefig(OUT/(name+'.pdf'),bbox_inches='tight',pad_inches=.045)
    plt.close(f)
def ledger(name,rows,height=None):
    f,a=plt.subplots(figsize=(6.6,height or (.57*len(rows)+.2)))
    a.set(xlim=(0,1),ylim=(-.65,len(rows)-.4));a.axis('off')
    for i,(title,main,sub,c) in enumerate(rows):
        y=len(rows)-1-i
        a.plot([.015,.015],[y-.40,y+.40],color=c,lw=3)
        a.text(.034,y+.04,title,ha='left',va='center',color=c,weight='bold',fontsize=8.6)
        a.text(.32,y+.12,main,va='center',weight='bold',fontsize=9.3)
        a.text(.32,y-.24,sub,va='center',color=GRAY,fontsize=8.1)
        if i+1<len(rows):a.axhline(y-.52,xmin=.03,xmax=.985,color='#dbe0df',lw=.6)
    f.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02);save(f,name)
def matrix(ax,arr,title,highlight=None):
    z=np.array(arr);ax.imshow(z,cmap='Blues',alpha=.37,aspect='equal')
    for idx,v in np.ndenumerate(z):ax.text(idx[1],idx[0],str(v),ha='center',va='center')
    if highlight:ax.add_patch(Rectangle((highlight[0]-.5,highlight[1]-.5),highlight[2],highlight[3],fill=False,edgecolor=ORANGE,lw=2))
    ax.set(xticks=[],yticks=[],title=title)
def vals(axis):axis.axhline(0,color=GRAY,lw=.6);axis.axvline(0,color=GRAY,lw=.6)
def line(ax,x,y,style,color,label):ax.plot(x,y,style,c=color,label=label,lw=1.8)
def rows(file):
    with (DECK/'data'/file).open() as fp:return list(csv.DictReader(fp))
f,axes=plate(3,2.05)
for ax,(file,title) in zip(axes,[('gtsrb_test_00251_stop.png','GTSRB • Stop'),('eykholt2018_fig1_right_stickers.png','Eykholt et al. • Fig. 1'),('gtsrb_06267_32x32.png','SSV • test 06267')]):
    ax.imshow(Image.open(DECK/'assets'/file),interpolation='nearest');ax.set_title(title,fontsize=8.5);ax.axis('off')
save(f,'signs')
f,(a,b)=plate(2,2.05)
for x,y,d,c in [(.25,.22,.20,GREEN),(.65,.31,.23,RED)]:
    a.add_patch(Rectangle((x-d/2,y-d/2),d,d,edgecolor=c,fill=False,lw=1.6));a.scatter([x],[y],c=c,s=23)
a.plot([0,1],[1,0],color=GRAY);a.set(xlim=(0,1),ylim=(0,1),title='Two regions on a class map',xlabel='feature 1',ylabel='feature 2')
for i,(v,lo,hi) in enumerate([(0,0,1),(42,41,43),(255,254,255)]):
    b.plot([0,hi-lo],[i,i],c=BLUE,lw=2);b.scatter(range(hi-lo+1),[i]*(hi-lo+1),c=BLUE,s=18)
    b.text(2.35,i,'['+str(lo)+', '+str(hi)+']',va='center')
b.set(xlim=(-.15,3.6),ylim=(-.5,2.5),yticks=[0,1,2],yticklabels=['byte 0','byte 42','byte 255'],xticks=[],title='Radius one after clipping');save(f,'region')
f,ax=plate(3,2)
matrix(ax[0],[[1,2,0],[3,1,2],[0,2,4]],'Selected patch',(0,0,2,2))
matrix(ax[1],[[1,-1],[2,0]],'Shared kernel')
matrix(ax[2],[[5,4],[2,3]],'Output + bias 0');save(f,'patch')
f,ax=plate(3,1.75)
matrix(ax[0],[[1,2],[0,1]],'Channel A');matrix(ax[1],[[3,1],[2,0]],'Channel B')
ax[2].axis('off');ax[2].text(0,.72,'A × identity  →  2\nB × off-diagonal  →  3\nbias  +1  →  output  6',va='center',fontsize=10,linespacing=1.7)
save(f,'channels')
ledger('architecture',[('INPUT','32 × 32 × 3 = 3,072 bytes','Nearest-center resize; channels-last (HWC) indexing.',GRAY),('L0  /  CONV','16 × 16 × 24 = 6,144','5 × 5, stride 2, SAME padding.',BLUE),('L1  /  CONV','8 × 8 × 64 = 4,096','3 × 3, stride 2, SAME padding.',BLUE),('L2  /  CONV','4 × 4 × 192 = 3,072','3 × 3, stride 2, SAME padding.',BLUE),('L3  /  POOL','2 × 2 × 192 = 768','2 × 2 depthwise, stride 2; dense channel tensor in C convolution.',BLUE),('L4  /  DENSE','43 signed logits','No output ReLU. Compare target against 42 rivals.',GREEN)])
f,(a,b)=plate(2,1.95);t=np.arange(-420,421);r=np.sign(t)*((abs(t)+128)//256)
line(a,t,r,'-',ORANGE,'RHAZ');a.plot(t,t/256,':',c=GRAY);a.set(title='Rounded quotient',xlabel='wide accumulator',ylabel='code')
line(b,t,256*r-t,'-',BLUE,'residual');b.axhline(128,ls=':',c=GRAY);b.axhline(-128,ls=':',c=GRAY);b.set(title='Error in numerator units',xlabel='wide accumulator',ylabel='256 R − acc');save(f,'round')
ledger('mac',[('INPUT','x = (3, 1);  w = (128, −128)','All entries are integer codes at scale 256.',BLUE),('WIDE','128 × 3 − 128 × 1 = 256','Product scale 65,536. One sum before rounding.',BLUE),('REBASE','RHAZ(256 / 256) = 1','Add bias code −2 to get raw pre-activation −1.',ORANGE),('STORE','Clamp(−1) = −1; ReLU → 0','At the output the signed clamped logit is retained.',GREEN)])
f,(a,b)=plate(2,2.25)
a.add_patch(Rectangle((-1,-1),2,2,facecolor='#e8f0f4',edgecolor=BLUE));a.plot([-1,1],[1,-1],color=ORANGE,lw=2.5);a.scatter([1],[1],marker='x',c=RED,s=38);a.set(xlim=(-1.25,1.25),ylim=(-1.25,1.25),xlabel='u = x',ylabel='v = −x',title='Admissible box and joint states');a.set_aspect('equal')
b.plot([-2,2],[1,1],c=BLUE,lw=4);b.scatter([0],[0],c=GREEN,s=35);b.set(xlim=(-2.4,2.4),ylim=(-.55,1.6),yticks=[0,1],yticklabels=['shared x','boxes'],xlabel='u + v',title='Bounds on the same sum');save(f,'correlation')
f,axes=plate(3,2.0)
for ax,(lo,hi,title) in zip(axes,[(-2,-.1,'Inactive'),(.1,2,'Active'),(-1,2,'Crosses zero')]):
    x=np.linspace(lo,hi,151);y=x.clip(0);vals(ax);line(ax,x,y,'-',BLUE,'ReLU')
    if lo<0<hi:
        u=hi*(x-lo)/(hi-lo);ax.fill_between(x,.5*x,u,color=BLUE,alpha=.10);line(ax,x,u,'--',ORANGE,'chord');line(ax,x,.5*x,':',GREEN,'lower')
    ax.set(title=title,xlabel='pre-activation',ylabel='activation')
save(f,'regimes')
f,(a,b)=plate(2,2.1);x=np.linspace(-1,2,201);y=np.maximum(0,x)
for ax in (a,b):line(ax,x,y,'-',BLUE,'ReLU');vals(ax);ax.set_xlabel('z')
line(a,x,(2*x+2)/3,'--',ORANGE,'chord');a.scatter([-1,2],[0,2],c=ORANGE);a.set_title('Rise 2, run 3');a.legend(fontsize=7)
for v,ls in [(0,'--'),(.5,':'),(1,'-.')]:line(b,x,v*x,ls,GREEN,'α = '+str(v))
b.legend(fontsize=7);b.set_title('Three lower supports');save(f,'chord')
f,axes=plate(3,1.9)
x=np.linspace(-1,2,200)
for ax,(s,k,t) in zip(axes,[(3,0,'Lower bound > 0'),(3,2,'Loose lower bound'),(1.5,0,'Actual violation')]):
    y=s-np.maximum(0,x);lo=s-(2*x+2)/3-k
    line(ax,x,y,'-',BLUE,'margin');line(ax,x,lo,'--',ORANGE,'lower');ax.axhline(0,lw=.8,c=GRAY);ax.set_title(t,fontsize=8.8);ax.set_xlabel('input')
axes[0].legend(fontsize=7);save(f,'margin_cases')
ledger('substitution',[('MARGIN','m = 3 + 2h₁ − h₂','Use a lower support for h₁ and an upper support for h₂.',ORANGE),('SUBSTITUTE','h₁ ≥ z₁ ;  h₂ ≤ (2z₂ + 2)/3','This particular lower support is valid even across zero.',BLUE),('COLLECT','m ≥ 7/3 + 2z₁ − (2/3)z₂','Now replace z₁ = x + 1 and z₂ = 3x − 1.',ORANGE),('CANCEL','m ≥ 5 for every x in [0, 1]','Both paths contain x; coefficients +2 and −2 cancel.',GREEN)])
f,axes=plate(2,2.15)
matrix(axes[0],[[2,-1,0],[0,2,-1]],'Two overlapping rows');matrix(axes[1],[[4,-2,0],[0,-6,3]],'Rows scaled by +2 and −3');save(f,'transpose')
f,axes=plate(3,1.95);matrix(axes[0],[[1,1],[1,1]],'2 × 2 support')
matrix(axes[1],[[1,2,1],[2,4,2],[1,2,1]],'Four overlapping windows');matrix(axes[2],[[1,3,3,1],[3,9,9,3],[3,9,9,3],[1,3,3,1]],'One more full step');save(f,'support')
ledger('scales',[('DEPLOYED VALUE','Integer code n represents n / 256','The C layer converts its dot product back to code units.',BLUE),('PROOF VALUE','D = 65,536 for the pilot chain','D multiplies the objective. Carry integers (a, C) exactly.',ORANGE),('AFFINE STEP','g = Wᵀa;   g = 256q + ρ','Use floor so that 0 ≤ ρ ≤ 255, even when g < 0.',ORANGE),('FINAL STEP','Lower: ceil(s / D); upper: floor(−s / D)','s is a lower bound for the signed, scaled objective.',GREEN)])
ledger('chain',[('ROOT','chain/L2/n3052/upper','Validation pilot 3652. Start with −65,536 on row 3052.',ORANGE),('s0 / s1','Affine L2 → ReLU L1','Pass sparse coefficients, constant, one-sided fact citations.',ORANGE),('s2 / s3','Affine L1 → ReLU L0','Each intermediate interpretation still lower-bounds −D r.',ORANGE),('s4 / s5','Affine L0 → input concretization','Minimize one form at a sign-selected byte corner.',BLUE),('CLOSE','Raw pre-activation ≤ code 18','One internal fact; further roots are required for classification.',GREEN)])
ledger('solver',[('HARNESS','Choose symbolic variables or literal records','Assumptions specify allowed values. Assertions state obligations.',BLUE),('ESBMC','Unwind finite loops; convert to a formula','Bit-vectors preserve C arithmetic at the modelled widths.',BLUE),('Z3','Search A ∧ transitions ∧ ¬assertion','UNSAT discharges this check; SAT provides a harness trace.',GREEN),('RESOURCE','Timeout / memory / unknown','Record an unresolved obligation. Closure cannot use it.',RED)])
ledger('endpoints',[('ROW','w = (2, −3),  x ∈ [1, 4] × [2, 5]','To minimize: low x₀ and high x₁. To maximize: reverse.',BLUE),('MINIMUM','2 × 1 − 3 × 5 = −13','Monotone rounding, bias and clamp preserve the order.',BLUE),('MAXIMUM','2 × 4 − 3 × 2 = 2','Another row can select a different pair of corners.',BLUE),('CONTRACT','Any box member gives acc ∈ [−13, 2]','The sign argument supplies the universal extension.',GREEN)])
ledger('affine',[('COLUMN 3456','−26 × −65,536 = 1,703,936','The CSR row identifies the deployed weight and input column.',ORANGE),('FLOOR','1,703,936 / 256 = 6,656;  ρ = 0','The three assertions check g, q and g − 256q.',GREEN),('CLOSURE','bias dot = −12,779,520; residual dot = 0','128‖a‖₁ = 8,388,608. Divide its negative by 256.',ORANGE),('NEW CONSTANT','0 − 12,779,520 − 32,768 = −12,812,288','Later steps pass this constant and the sparse coefficient vector.',GREEN)])
f,(a,b)=plate(2,2.1);x=np.arange(-3,4);h=x.clip(0);gap=-2*h+x
a.plot(x,h,'o-',c=BLUE);a.plot(x,-.5*(-x-3),'--',c=ORANGE);a.set(title='Upper chord on [−3, 3]',xlabel='raw r',ylabel='hidden h')
b.plot(x,gap,'s-',c=ORANGE);b.axhline(-3,ls=':',c=GREEN);b.set(title='Gap: −2h + r ≥ −3',xlabel='raw r',ylabel='gap');save(f,'breakpoints')
f,(a,b)=plate(2,1.8)
for ax,rs,title in [(a,[32769,32768],'Top-end tie'),(b,[-32768,-32769],'Bottom-end tie')]:
    for j,r in enumerate(rs):ax.plot([0,1],[r,np.clip(r,-32768,32767)],'o-',label=['target','rival'][j],c=[BLUE,ORANGE][j])
    ax.ticklabel_format(style='plain',axis='y',useOffset=False);ax.set(xticks=[0,1],xticklabels=['raw','clamp'],title=title);ax.legend(fontsize=7)
save(f,'clamp')
ledger('dependencies',[('REGION','Byte endpoints + encoder + non-vacuity','A nominal witness establishes that the declared region is inhabited.',GRAY),('LEAVES','Verified box blocks supply initial raw sides','A side is keyed by layer, neuron and lower/upper direction.',GREEN),('CHAINS','Later affine/ReLU steps cite specific sides','A chain can tighten a side used by several downstream roots.',ORANGE),('ROOTS','42 raw margin bounds and clamp edges','Each rival requires strict separation after saturation.',GREEN),('JOIN','One verified source for every referenced fact','Trusted Python checks identities, shards, provenance and closure.',GRAY)])
ledger('encoding',[('OUTSIDE','Camera → crop / decode / resize','Study begins at the resulting 32 × 32 RGB byte array.',GRAY),('BYTE BOX','Example: (0, 12, 255) with ε = 1','Ranges [0, 1] × [11, 13] × [254, 255].',BLUE),('ENCODE','Normalize b / 256 and scale by 256','Code equals b for every byte; same index and channel order.',GREEN),('INSIDE','Use integer box endpoints as circuit inputs','Mixed channel changes allowed simultaneously.',GREEN)])
ledger('binding',[('CERTIFICATE','Layer + ordered CSR rows + bias + geometry','Each sparse row records a precise flattened receptive field.',ORANGE),('SOURCE','Parse arrays and indexing from pinned C','Reconstruct nonzero columns, values and repeated output bias.',GRAY),('COMPARE','Ordered row equality in trusted Python','ESBMC corroborates selected rows. Hash identifies the file.',GRAY),('DEPLOY','Compile and measure on VIM3','Finite logit agreement is evidence about these executions.',PURPLE)])
ledger('toy',[('REGION','(1, 1, 1) ± 1 byte → {0, 1, 2}³','Two overlapping windows (x₀,x₁) and (x₁,x₂).',BLUE),('CONVOLVE','A = (128, −128); B = −A; biases zero','RHAZ of half-difference gives rⱼ and −rⱼ in {−1,0,1}.',BLUE),('ACTIVATE','h⁺ = max(r,0);  h⁻ = max(−r,0)','Each independent activation lies in [0,1].',BLUE),('OUTPUT','Target bias 3; rival weights (256,256,256,256)','Target = 3; rival equals the four hidden codes added.',ORANGE),('BOX ATTEMPT','3 − 4 = −1','The abstract maximum permits two opposite activations to be 1.',RED),('RELATION','2h⁺ ≤ r+1;  2h⁻ ≤ −r+1','The coefficient on r cancels within each window.',ORANGE),('COMPOSE','Each pair sums to at most 1; rival ≤ 2','No clamp saturation. Strict margin at least 1 everywhere.',GREEN)],4.95)
f,(a,b)=plate(2,2);a.add_patch(Rectangle((0,0),1,1,facecolor='#e7edf1',edgecolor=BLUE));a.scatter([1,0,0],[0,0,1],c=GREEN);a.scatter([1],[1],c=RED,marker='x');a.set(xlim=(-.2,1.2),ylim=(-.2,1.2),xticks=[0,1],yticks=[0,1],xlabel='h⁺',ylabel='h⁻',title='One opposite-filter pair')
x=np.arange(-1,2);b.plot(x,x+1,'o--',c=ORANGE,label='r + 1');b.plot(x,-x+1,'s:',c=BLUE,label='−r + 1');b.plot(x,np.full(3,2),c=GREEN,label='sum of upper sides');b.set(title='Two scaled inequalities',xlabel='r');b.legend(fontsize=7);save(f,'toypair')
f,axes=plate(2,2.4)
for ax,row in zip(axes,rows('rq1_outcomes.csv')):
    vals_=[int(row[k]) for k in ['misclassified','certified','solver_cex','finder_inconclusive','checker_inconclusive']]
    bars=ax.barh(['Misclassified','Certified','Solver CEX','Finder inc.','Checker inc.'],vals_,color=[GRAY,GREEN,RED,BLUE,ORANGE]);ax.bar_label(bars,padding=2);ax.set(xlim=(0,63),xlabel='regions out of 80',title=row['run'].split(' (')[0]);ax.invert_yaxis()
save(f,'outcomes')
f,ax=plate(2,2.1);ds=rows('validation_pilot_layers.csv')[:-1];labels=[r['layer'] for r in ds]
for a,vs,t in [(ax[0],[int(r['harnesses'].replace(',',''))/1000 for r in ds],'Harnesses (thousands)'),(ax[1],[float(r['hours']) for r in ds],'Summed ESBMC hours')]:a.bar(labels,vs,color=BLUE);a.set_title(t)
save(f,'layercost')
f,ax=plate(2,2.1);ds=rows('rq3_board.csv')
for a,key,t in [(ax[0],'a73_3pass_ms','A73 median • ms (three passes)'),(ax[1],'rss_kib','Peak RSS • KiB')]:
    bs=a.bar(['float32','int64','int16'],[float(r[key]) for r in ds],color=[GRAY,PURPLE,BLUE]);a.bar_label(bs,fontsize=8);a.margins(y=.22);a.set_title(t,fontsize=9)
save(f,'board')
ledger('audit',[('HISTORICAL','A touched affine column could sum to zero','The renderer omitted its product identity from generated C.',RED),('06267','448 touched columns; 1,344 identities','241 supplementary harnesses; 37.9 s summed.',ORANGE),('04083','535 touched columns; 1,605 identities','264 supplementary harnesses; 42.8 s summed.',ORANGE),('SUPPLEMENT','Both sets of missing identities verified','Separate provenance. Python translation and linkage stay trusted.',GREEN)])
f,(a,b)=plate(2,2.15);vs=[-876,-683,-647];a.plot(range(3),vs,'o-',c=ORANGE);a.axhline(0,ls='--',c=GREEN);a.set(xticks=range(3),xticklabels=['base','P3b','P3c'],ylabel='c5 lower bound',title='Validation 016 • unchecked')
for i,(v,lab) in enumerate([(-647,'parent'),(-644,'[14,15]'),(-646,'[16]')]):b.bar(i,v+660,bottom=-660,color=[GRAY,BLUE,ORANGE][i]);b.text(i,v+.6,str(v),ha='center')
b.set(xticks=range(3),xticklabels=['parent','child A','child B'],ylim=(-660,-640),title='One byte partition',ylabel='c5 lower bound');save(f,'partition')

from obligations import supplementary
supplementary(ledger,plate,save,BLUE,ORANGE,GREEN,RED,GRAY,PURPLE)

from graphs import graphs
graphs(save,BLUE,ORANGE,GREEN,GRAY,PURPLE)

f,(a,b)=plate(2,1.62)
x=np.linspace(-52000,52000,401);z=np.clip(x,-32768,32767)
line(a,x/1000,z/1000,'-',BLUE,'clamp')
line(b,x/1000,np.maximum(0,z)/1000,'-',GREEN,'hidden')
for ax,title_,turns in [(a,'Signed clamp',[-32.768,32.767]),(b,'Clamp then hidden ReLU',[0,32.767])]:
    for v in turns:ax.axvline(v,color=GRAY,ls=':',lw=.75)
    ax.set(title=title_,xlabel='raw code (thousands)',ylabel='output (thousands)',xticks=[-32.768,0,32.767],xticklabels=['−32.768','0','32.767'])
save(f,'hiddenclamp')

# PreQ-BMC at LADC 2026 — Explaining the method at the whiteboard

Imagine the digit reader on slide 3. Suppose the trained network gives zero a small lead over another digit. You would like to store the weights with fewer bits. The new machine has to round each weight to a value it can represent. One score may move down and the other up. The digit on the screen can change even if almost every test image still gets the same answer. Pick a digit and a small neighborhood around it. Can we choose a precision for each layer and give a reason that the intended digit stays ahead throughout that neighborhood?

We could guess every layer’s precision and try to check the whole program for every guess. Most of that effort might go into poor choices. We already own something valuable: the trained network. Follow the input neighborhood forwards through it to see where its hidden values might go and whether the source scores separate. Now stand at the output and look back. If the target has to win, which intermediate values would give the rest of the network room to finish the job? Those two views give us ranges worth aiming at when we choose the precision.

A promising choice still has to work in integer arithmetic. We generate small C programs that check the operations for that choice. For each hidden neuron we can identify the inputs that make its sum smallest and largest. If those two ends fit a promised range, and the arithmetic preserves their order, everything between them fits. Once all neurons in the layer have kept their promises, we know what range the next layer must be prepared to receive. We keep passing this information forward.

At the last layer the question changes. Two scores can each be within their allowed ranges and still appear in the wrong order. Give both scores the **same** possible hidden values and ask whether the rival can draw level. Ask this about every rival. If all rivals are excluded, every starting integer input covered by the chain keeps the target ahead. To say the same about every real input around the digit, one more fact is needed: the actual input encoder must send every one of those inputs into the box where our proof began. That is the research story you can tell before writing an equation.

**Rehearsal route.** Start with the worked network. Cover its final two steps, predict where the tie occurs, then explain slide 16 aloud. In your next rehearsal, trace slides 12–16 using only the pictures. The specialist questions are for follow-up. [Pen-and-paper example](#worked-network) · [Five methodology slides](#five-slides) · [Specialist questions](#defense-practice) · [Recall exercises](#recall) [Illustrated handbook](PreQ-BMC_Illustrated_Technical_Handbook_ladc.pdf) · [Actual v15 slides](../LADC2026_PreQ-BMC_UFAM_v15.pdf) · [Accepted paper](../../../papersANDdissertation/LADC_2026_Jo%C3%BDo_Victor%20%281%29.pdf)

## From a trained classifier to something we can check

### A. Why the accumulator has to be rescaled

Each hidden layer can need a different range and resolution. Spending a bit on range in a layer with large values can prevent clipping. Spending it on resolution in a layer with small values can preserve distinctions. In the paper’s signed format, $I$ counts magnitude-side integer bits, $F$ counts fractional bits, and the sign takes one extra bit. Total width is $Q=1+I+F$. Scale $S=2^F$ means that one code is worth $1/S$. For $I=1,F=2$, the signed codes run from −8 through 7, representing −2 through 1.75. Rounding 0.30 gives 0.25. At a midpoint, both +0.125 and −0.125 move away from zero. Saturation sends 2.40 to 1.75.

Take the incoming activation at scale **4** and this layer’s parameters at scale **8**. The input values $(0.74,-0.50)$ become $(3,-2)$ and the weights $(0.62,0.25)$ become $(5,2)$. The integer dot product is $3(5)-2(2)=11$. Each unit in that accumulator is worth $1/(4\cdot8)$. The bias is stored in eighths, so convert 11 thirty-seconds to eighths by dividing by **4**. Rounded to nearest this is 3. The bias −0.12 has code −1. Adding it gives code 2, or 0.25, before any active clamp.

**Equation 5 in reading order.** For one row, write
$$
 \hat z=\operatorname{sat}_{Q}\left(\operatorname{RHAZ}\left(\sum_k \hat w_k\hat a_k,S_{\rm in}\right)+\hat b\right).
$$
Hats mean integer codes. Multiply and add the products in a wide accumulator, then divide once by the previous activation scale, rounding ties away from zero (RHAZ). Add the bias at the current scale and clamp to the signed logical range. Apply ReLU, $\max(0,\hat z)$, in a hidden layer. The final layer keeps signed scores. Rounding each product could lose fractions that add up to a whole code. Intermediate overflow can destroy order before saturation gets a chance to act. These details define the transition that the C checks must implement. **Say it aloud.** “The product has both scales in it. I remove the input scale so that I can add the bias in the right units.” [Mixed-scale arithmetic figure](figures/mac.pdf)

### B. Why we go forward first

Pick one input and record its hidden values together. That is a **concrete state**. Collect all such states from the input region and you have the **reachable set**. An **abstract state** is a description cheap enough to compute with, for example lower and upper bounds for every coordinate. We can reason about every input at once if this description contains the entire reachable set. It may also contain extra states. This is an overapproximation.

See what goes missing when $u=x$ and $v=x$ for $0\le x\le1$. Taken separately, both variables are between zero and one. Interval subtraction permits $u-v=1$, as if $u$ came from one input and $v$ from another. Keeping the expressions in their common input gives $x-x=0$. DeepPoly keeps affine lower and upper expressions in earlier variables, together with numerical bounds. Substitution can carry part of that shared dependence through the layers.

What happens at a bend? For a ReLU with input $z$ always above zero, keep $z$ exactly. Below zero, keep zero. Across zero, neither straight line describes the whole graph. Between −1 and 3, for example, the line joining $(−1,0)$ and $(3,3)$ gives the upper bound $0.75(z+1)$. Both zero and $z$ are valid lower lines. At $z=0$ the upper line permits 0.75 although the neuron produces zero. Enough such slack can make two score ranges overlap even if the target always wins.

DeepPoly takes the trained model and the source input region. It supplies the **source eligibility screen**, numerical pre-activation bounds, affine expressions in the original inputs, and center values for the backward construction. The historical screen uses target lower bound ≥ largest rival upper bound. Equality would permit a tie. The saved source gaps were positive. The source analysis uses numerical bound propagation, distinct from certifying a particular floating-point binary. Removing it from this search removes the screen and the information used to shape the proposals. A fixed integer candidate could still be checked by some other route. **Say it aloud.** “First I want to know where this input neighborhood could take the original network.” [Reachable states](figures/abstract.pdf) · [ReLU relaxation](figures/relu.pdf)

### C. Why we turn around

For $f(x)=2x+1$, which inputs give an output between 3 and 5? Subtract one and divide by two. The answer is the set $[1,2]$, called the **preimage** of $[3,5]$. You can ask the question even if several inputs give one output. Now picture final scores $h_1+h_2$ and 1. The first wins anywhere above the line $h_1+h_2=1$. A small box entirely above the line would suffice, even if the source reaches only a short segment inside it. Forward reasoning tells you which states may occur. Backward reasoning starts from a requirement on the remaining computation and asks which incoming states could satisfy it. If the interface is before ReLU, the remaining computation includes that ReLU.

**What CBC is asked to optimize.** The Quadapter-derived procedure works back from the decision or the next layer’s bounds. It uses one common expansion variable $s$ for a layer. Each source neuron supplies a nominal center $c$, numerical lower and upper bounds $l,u$, and lower and upper expressions depending on the **same original input**. The lower expression may move down by $s\max(c-l,0.001)$ and the upper up by $s\max(u-c,0.001)$. The small floor allows movement even on a nearly constant side. The optimization uses $0\le s\le100$. It links a pre-activation between the expanded expressions to its ReLU and the next affine layer. A binary variable can select which side of a ReLU is active. Finite bounds make it possible to express those choices with linear inequalities. That combination of continuous quantities and discrete choices is a mixed-integer linear program (MILP).

The objective is the **least expansion at which a downstream violation becomes feasible**. At the output it looks for a rival reaching the target plus the numerical tolerance. At an interior step it allows alternative ways of escaping downstream bounds. If no escape is feasible anywhere in the capped family and the solver proves infeasibility, the procedure can remove the violation constraint and maximize the permitted expansion. On a number line, start with $[0,1]$, expand to $[-s,1+s]$, and call $z\ge2$ a violation. The first feasible escape is at $s=1$. Notice what happens if you include the endpoint 2 in the returned interval. This explains both the objective and the danger of treating a numerical boundary as a strict safety certificate. In the real procedure, tolerance and projecting joint expressions into separate intervals also matter.

What goes forward is a set of **proposed intermediate ranges**. The inclusion in the suffix preimage on slide 13 expresses the intended sufficient condition. The numerical procedure does not independently certify every point of each returned closed box as real-safe. Without backward guidance we lose a property-directed way to select targets, although the fixed integer checks still make sense. **Say it aloud.** “Forward tells me where we might go. Backward tells me where I would like the quantized layer to land. Now I have a concrete choice to try.” [Preimage geometry](figures/inverse.pdf) · [Expansion example](figures/expansion.pdf)

### D. Turning a proposed range into a candidate contract

A weight rounded up by a small amount has little effect on a tiny activation and a larger effect on a large activation. An input already shifted by the previous layer also moves the current sum, especially through a large weight. Equation 9 puts both effects, the rounded division and the rounded bias into **current-layer output codes**. For row $i$,
$$
 \delta_i=
 \left\lceil\frac{\sum_k M_k}{2S_{\rm in}}\right\rceil
 +1+
 \left\lceil\frac{S_{\rm out}}{S_{\rm in}}\sum_k |W_{ik}|\,\delta_k^{\rm in}\right\rceil .
$$

- $M_k$ is the greater absolute endpoint of input coordinate $k$ in codes. A representable nearest-rounded weight can change by half an output grid step. Multiply by $M_k/S_{\rm in}$ in real units, then convert back to output codes. The output scale cancels, leaving the first term. Sum across inputs and round the bound **up**.
- Rounded rescaling can cost half an output code and a representable rounded bias another half. That gives the **one** in the middle.
- $\delta_k^{\rm in}/S_{\rm in}$ is the earlier deviation in real units. Multiply by the magnitude of the original stored weight $W_{ik}$, add across inputs and multiply by $S_{\rm out}$ to get output codes. Absolute values stop favorable cancellations from masking a worst case. ReLU cannot increase the distance between two numbers. Comparing a clipped computation to an out-of-range real reference would require accounting for clipping too.

Try $S_{\rm in}=4$, $S_{\rm out}=8$, $M=(3,2)$, $W=(0.5,-0.25)$ and inherited allowances $(1,0)$. The three terms give $\lceil5/8\rceil+1+\lceil2(0.5)\rceil=3$ codes. Now take a real proposal $[0.1,1.2]$ at scale 8. Round the scaled lower endpoint **down** and upper endpoint **up**. This gives $[0,10]$. Deflate by 3 to leave $[3,7]$. The C harness allows the target plus or minus 3, so the comparison is again against **$[0,10]$**. Code 10 decodes to 1.25. That is a concrete reason to avoid claiming membership in the original real interval.

The allowance has a job before the check. For an outer interval $[2,5]$ and allowance 2, the deflated endpoints cross, yielding $[4,3]$. Reject that candidate. Any empty coordinate suffices. For a fixed nonempty target the inward and outward adjustments cancel exactly in its membership assertion. Changing the format changes the grid, parameters, inherited allowances and possibly which candidates survive. The search tries fractional widths from 3 through 40 in the studied configuration with a range-based integer width and possible adjustments. It advances when all required checks for the choice pass, and can revisit earlier choices if a later layer fails. A timeout leaves a choice unresolved. The first accepting format vector establishes feasibility under the checks. There is no global minimum-storage certificate. Removing the budget changes which candidates the procedure selects. Its cancellation leaves intact the independent argument using checked integer enclosures and actual C output scores. **Say it aloud.** “We reserve room before we try a format. What the integer program actually passes is a separate question.” [Integer intervals](figures/lattice.pdf) · [Budget in output codes](figures/budget.pdf)

### E. What it means to check a C assertion

```c
int x = nondet_int();
__ESBMC_assume(0 <= x && x <= 2);
__ESBMC_assert(x + 1 <= 3, "upper bound");
```

An assumption says which executions count. An assertion says what must hold on each of them. The first line gives the verifier a **symbolic** integer. Any allowed value can stand for it. If you change the assertion to `x + 1 < 3`, you can hand the verifier a failing execution: choose 2. The original assertion has no such execution. These are hand calculations.

ESBMC symbolically executes the C, collecting the conditions for each modeled path. It expands loops up to a bound $k$. An **unwinding assertion** checks that execution could not still need another iteration. This matters when a loop processes all inputs or rows. Missing the last iteration could hide the only failure. Think of the solver question as
$$
 A\ \land\ C_k\ \land\ \neg G .
$$
$A$ describes the allowed inputs, $C_k$ the modeled executions with those loop bounds, and $\neg G$ the failure of the required assertion. SAT asks whether a combination of Boolean choices can satisfy a formula. SMT extends this question to operations with specified meanings, such as fixed-width **bit-vectors**, for which width and signed interpretation affect multiplication, casts and comparisons. ESBMC uses those operations to model the generated integer C.

**SAT** yields values making this harness fail. A possible hidden state in a box may have no originating network input. **UNSAT** rules out a violating execution under the assumptions and modeled bounds. Check that the assumptions admit inputs, the required assertion is enabled and reached, and unwinding is complete. **Timeout or unknown** leaves the question open. Dropping an unresolved *required* check leaves the proof unfinished.

DeepPoly and MILP help *choose* a program. ESBMC checks particular C obligations for that choice, including its rounding rule and finite arithmetic. Without the C checks the search has proposals. Without the search a checker can still evaluate a supplied choice but must obtain it elsewhere. A direct symbolic run on a whole fixed network could retain correlations across layers and could also build a much larger formula. The paper compares groupings within hidden layers. It gives no controlled full-network comparison. **Say it aloud.** “I give the checker the arithmetic and a statement it could falsify. I need to know which statement it actually checked.” [C verification conditions](figures/bmc.pdf) · [Loop unwinding](figures/unwind.pdf)

### F. Why two deterministic calculations per hidden row can be enough

Draw a rectangle. For $z=3x-2y$ with $x\in[1,3]$ and $y\in[2,4]$, walk its four corners before looking for a rule.

| Corner $(x,y)$ | Calculation | $z$ |
|---|---|---:|
| $(1,2)$ | $3-4$ | −1 |
| $(1,4)$ | $3-8$ | **−5** |
| $(3,2)$ | $9-4$ | **5** |
| $(3,4)$ | $9-8$ | 1 |

The all-low and all-high choices would suggest $[-1,1]$. You can disprove that range by pointing at either remaining corner. To minimize, move $x$ down because its weight is positive, and $y$ up because its weight is negative. Reverse both choices to maximize. A zero weight allows either endpoint. Every coordinate in a box is free to take its chosen endpoint simultaneously. A row with hundreds of inputs therefore needs one minimum sum and one maximum sum. The minimizing corner generally changes from one row to the next.

Write $w_k$ for a fixed integer weight and $[L_k,U_k]$ for its input. Sum $\min(w_k L_k,w_k U_k)$ over $k$ to obtain the lowest possible accumulator, and sum the maxima for the highest. Every possible sum is between them. This is exact over a Cartesian integer box. The rounded division by a positive scale preserves order, as do adding one fixed bias, clamping to fixed endpoints and taking a ReLU. These functions can collapse two distinct values to the same result. They cannot reverse their order. Signed overflow in a product, partial sum or rounding intermediate breaks the argument. A final clamp cannot repair it.

Read backup 30 one loop at a time. The row’s weight signs select two inputs per coordinate. The helper widens before multiplying, accumulates, then rescales, adds bias and clamps the two sums. ESBMC checks these **instantiated C endpoint computations and their assertions**. The contract concerns the clamped value before ReLU. On the tightened path an additional enclosure must also be checked. The printed excerpt shows only the target assertion. **The mathematical sign and monotonicity argument is the step from those checked ends to every allowed input.** There is no need to imagine a hidden solver enumerating the rectangle.

Why use ESBMC when one can do the sums on paper? Knowing *which* sums suffice does not check which constants, C types, rounding code and assertions a generator emitted for row 847. ESBMC can check that concrete obligation and use the same verification framework for genuinely symbolic output and prefix obligations. Another exact checker could discharge the deterministic part if it faithfully binds those same tensors, types, range checks and semantics. Removing this step requires supplying equivalent evidence for every row. **Say it aloud.** “For each neuron, I can tell you in advance where the extremes occur. The checker tells me whether the generated C puts both of them inside the promised interval.” [Sign-aware corners](figures/extrema.pdf) · [Endpoint computation](figures/endpoint.pdf)

### G. What gives the next layer permission to assume a box?

Imagine two consecutive components. The first promises to send values from zero through five. The second has been checked for everything from zero through eight. The handoff works. Reverse their promises and a value of seven could arrive at a component that was never checked for seven. Neural-network interfaces also carry a scale and a vector of coordinates, so matching the printed numbers alone is insufficient.

**Equation 7, within a layer.** Let $A^\ell$ be its input box, $z^\ell(a)$ its clamped integer pre-activation for incoming vector $a$, and $G^\ell_{\rm pre}$ its promised pre-activation box. The statement is
$$
       \forall a\in A^\ell,\quad z^\ell(a)\in G^\ell_{\rm pre}.
$$
On the tightened path, Python first computes a proposed per-row enclosure using the integer endpoint arithmetic. The row harness also checks this second enclosure $E^\ell$ for these **same** values, on this same domain and candidate. On slide 14 the first guarantee is $[-3,8]$. Ordinary ReLU propagation yields $[0,8]$. The separately checked $E=[-1,5]$ makes the intersection $[-1,5]$. Applying ReLU gives $[0,5]$. If the second assertion were omitted and the true layer could produce 7, passing $[0,5]$ could make the rest of the proof succeed by overlooking that execution.

**Equation 8, between layers.** Call the post-activation enclosure $H^\ell$. Ordinarily it is $\operatorname{ReLU}(G^\ell_{\rm pre})$. With tightening it is $\operatorname{ReLU}(G^\ell_{\rm pre}\cap E^\ell)$. Require
$$
                  H^\ell\ \subseteq\ A^{\ell+1}.
$$
Read the symbol aloud. **everything the first layer can pass must be accepted by the next assumption**. In the evaluated path Python sets the successor assumption equal to the tightened enclosure. On slide 14 the ordinary post-activation box $[0,8]$ extends beyond that successor, $[0,5]$. The checked intersection supplies the stronger guarantee needed for the inclusion. A larger successor assumption can cost precision. A smaller one requires an additional proof.

**Follow one input.** Choose any integer input in the first assumed box. Equation 7 now applies to its first actual layer computation. Monotonic ReLU puts its activation in the post-activation enclosure. Equation 8 puts it inside the second assumption. That authorizes using Equation 7 again, now for layer two. Repeat until the final hidden vector is in the output harness’s domain. Because the starting input was arbitrary, this argument applies to all of them.

ESBMC checks the generated assertions. Mathematics supplies the endpoint argument and induction. Python builds the intervals, intersects checked bounds, applies the ReLU interval operation, checks for inconsistent bounds and stores and retrieves the predecessor’s box with its fractional width. The proof trusts that wiring, row coverage, identical formats and kernels, and the checker and solver. Recording that a box is contained in the box just assigned from it is easy. Showing where the endpoints came from and what the successor actually reads is what matters. Without that link, you have isolated local theorems. **Say it aloud.** “Choose any input in our first integer box. At each layer its actual activation satisfies the assumption we need for the next check.” [Slide 14 tightening](figures/tighten.pdf) · [The induction](figures/induction.pdf)

### H. Why blocks change the cost of a query

For ten output neurons on one hidden layer, $\beta=0$ uses the whole-layer route, one hidden query. With $\beta=10$ the block route also makes one group of ten. With $\beta=5$ there are two groups, with $\beta=2$ five groups, with $\beta=1$ ten groups. Those are hidden groups for one format attempt. Total pipeline calls include other stages. In each group a neuron still reads **every** input it used before. The input space and network architecture stay the same. We group the assertions about output rows.

Write $G_i(a)$ for “row $i$ meets its bound on input $a$,” $A$ for the full input box, $m$ for the number of rows, and $B_r$ for each group. For one fixed format and fixed tensors, Equation 13 says
$$
 \bigl(\forall a\in A,\ \bigwedge_{i=1}^{m}G_i(a)\bigr)
 \quad\Longleftrightarrow\quad
 \bigwedge_r\bigl(\forall a\in A,\ \bigwedge_{i\in B_r}G_i(a)\bigr).
$$
If all rows pass, each group’s rows pass. Conversely, pick *one arbitrary* $a$. Every group’s proof applies to it. Together they cover every row, including any short final group. Using different input restrictions or mixing successful blocks from different formats would stop you collecting the conclusions about that one program. Without decomposition the whole-layer obligation is still logically available. Smaller queries carry fewer row calculations, but starting and solving more queries has a cost. On slide 19, going from five rows to one lowered the largest hidden check from 68.5 to 2.6 seconds and raised total calls from 14 to 22. **Say it aloud.** “We change how many promises we ask the solver to check at once.” [Ten-row diagram](figures/blocks.pdf) · [Matched cost measurements](figures/cost.pdf)

### I. Why the output needs a different question

Let $h$ range from 0 to 3. The target score is $h+1$ and the rival score is $h$. The target range is $[1,4]$ and the rival range is $[0,3]$. Looking only at those intervals, someone might compare target 1 with rival 3. Ask them to name the input: the first number needs $h=0$, the second needs $h=3$. One inference cannot have both. On a shared $h$, the target always leads by one.

A hidden-row assertion can be settled by bounding that row’s own ends. A classification compares two functions of the **same** activation vector. The output harness chooses one symbolic vector in the final hidden box, applies any prefix-validated relations, and computes both rows with the selected C rounding, bias and clamp. For target $t$ and rival $j$ it asserts $\hat y_t(a)>\hat y_j(a)$ on every allowed $a$ (Eq. 17). A tie violates the stated property even if a prediction library happens to break it in the target’s favor. An independent-interval separation test (Eq. 16) can be sufficient. Its failure is inconclusive, as the example shows. The tightened evaluation used explicit symbolic rival checks.

**Now close the chain.** Every original integer execution arrives at a vector allowed by this final check. Every rival has lost on every such vector. Therefore the target wins on that execution. Hidden bounds alone would leave its identity undecided. **Say it aloud.** “Give me one hidden vector on which a rival can catch up. Both scores must come from that vector.” [Same-input margin figure](figures/margins.pdf)

### J. When a box forgets that two neurons move together

If $h_1=h_2$ always, and both range from 0 to 1, a box includes $(0,1)$. A target score $h_1-h_2+1$ and a rival score zero would tie there. The actual network stays on the diagonal, where the target leads by one. A **relational cut** can remove that spurious point by bounding a weighted sum of coordinates. Equality in this example is $0\le h_1-h_2\le0$.

For output cuts the historical code takes the rival-minus-target weight direction, uses a real-prefix MILP with DeepPoly bounds to bound that direction, quantizes the direction, then scales and widens its proposed limits. Before using the relation it builds another C harness. This one chooses an arbitrary **original encoded input** in the first box and executes the selected integer prefix to obtain the actual hidden vector. It asserts both limits of the proposed integer weighted sum there (Eqs. 14–15). Only a successful prefix check justifies assuming that relation in a subsequent output query on the same instance. An unresolved optional cut can be discarded. The larger box still covers reachable states.

This costs time because a symbolic prefix has to compute the hidden values that a bare output box gives the solver freely. Of 308 recorded validations across the matrix, 208 timed out. Validation took 82.3% of **recorded ESBMC time**. With cuts off, the 26 paired regions already passed with the same formats. This explains how adding valid information can buy no extra successes. The ablation does not isolate every cause of timing variation. Six pairs used different source revisions. Output cuts could be prepared before the first symbolic rival check. The published runs recorded zero hidden counterexample-guided refinement rounds. **Say it aloud.** “Before I remove a possible hidden state, I owe you a reason that no starting input could produce it.” [Cut geometry](figures/cuts.pdf) · [Prefix validation](figures/cuttest.pdf)

### K. State the theorem and identify its first input

**Discover a candidate.** Use the original network, bounds, backward proposals, allowances and format search to find a candidate worth checking. Weak guidance can prevent discovery. Its numerical real-valued preimages need no independent safety theorem to complete the following *direct integer argument*.

**Accept a candidate.** Fix the parameters, formats, target, first nonempty integer box and generated transitions. Require representable intermediate arithmetic, faithful kernel instantiation, reachable and completed assertions with sufficient unwinding, all rows of all required blocks, and correct same-scale chaining. Use only cuts validated on this exact prefix. Require every rival query to pass. Follow any input through the checked extrema and activations, use inclusion at each boundary, and instantiate every final comparison on its actual last hidden vector. Under those premises, every integer input in the first box gives the target a **strict** lead. The generator, arithmetic safety analysis, Python bookkeeping and ESBMC/SMT stack are part of what we trust.

**Transfer to a real neighborhood.** Let $B_\epsilon(x_0)$ denote the original region, $q$ the actual encoder including preprocessing, and $A^1$ the first verified box. The additional obligation is $q(B_\epsilon(x_0))\subseteq A^1$. Only then can we choose any real $x$ there and substitute $q(x)$ into the integer theorem. A larger verified box is fine. One missing reachable code is enough to leave the implication open.

At scale 8 the earlier boundary diagnostic used $x_0=0.5$ and radius $0.437500000001$. The true lower endpoint, about $0.06249999999900002$, is just below half a code. It encodes to **0**. Casting it to float32 first gives exactly $0.0625$ and therefore a half tie, which rounds to **1**. The constructed box was $[1,8]$. On omitted code 0 the diagnostic classifier produced scores $[0,1]$ and lost its target. This is an actual counterexample to the general coverage inference on that toy. It supplies no violating input inside any of the 26 published integer boxes. **Say it aloud.** “Where did our first ‘for every’ begin? If it began at integer code one, it tells us nothing about code zero.” [Encoder boundary](figures/coverage.pdf) · [Existing soundness audit](../SOUNDNESS_AUDIT.md)

<a id="worked-network"></a>

## One network you can reconstruct with a pen

Fold a sheet in half. On the left write the source values in ordinary units. On the right write the candidate’s **integer codes**. Draw a line between the two columns only when you can say which scale or argument lets you cross it. This is the example from chapter 15 of the handbook. Its proposal and format are chosen by inspection. The arithmetic below derives the obligations by hand. It reports no new solver run or MILP optimum. [Worked example figure](figures/worked.pdf) · [Handbook derivation](chapters/worked.tex)

1. **Choose what must survive.** Center $(3/8,1/8)$ and radius $1/8$ give the input box $[1/4,1/2]\times[0,1/4]$ with identity normalization. The two hidden rows are $z_1=x_1-x_2$ and $z_2=x_1+x_2-3/8$. Write $h_i=\max(0,z_i)$. The target is $2h_1+2h_2+2$, and the rival is $2h_1+2h_2$. Circle their shared expression.
2. **Move forwards in source units.** Subtracting opposite endpoints gives $z_1\in[0,1/2]$. Adding like endpoints and subtracting $3/8$ gives $z_2\in[-1/8,3/8]$. ReLU gives $[0,1/2]\times[0,3/8]$. Even separate score bounds suffice here. The target is at least 2 and the rival at most 1.75. This illustrates the source screen and supplies intermediate bounds.
3. **Look back from the winner.** Both source scores share the same hidden contribution, so the target has a lead of 2 for every hidden activation. Choose a deliberately generous hidden pre-activation proposal $P=[-1/2,1]^2$. It contains the forward bounds and the remaining *real* network can tolerate it. This is the point where the research pipeline would use the backward procedure.
4. **Pick a candidate and translate.** Choose $I=2,F=3,Q=6$, scale 8 throughout. Codes range from −32 to 31. The first box is $[2,4]\times[0,2]$. Hidden weights become $(8,-8)$ and $(8,8)$, biases 0 and −3. Both output rows have weights $(16,16)$ and their biases are 16 and 0. All parameters lie on this grid. In this example compare the first layer on the same decoded lattice input, so inherited input deviation is zero. With $M=(4,2)$ Eq. 9 gives $\lceil6/16\rceil+1+0=2$ codes per row. Scaling $P$ gives $[-4,8]$, deflating yields $[-2,6]$, and the expanded target to check is $[-4,8]$.

| Hidden row | Corners for minimum, maximum | Wide sums | Divide by 8, round, add bias, clamp | Proposed enclosure $E_i$ checked at the ends |
|---|---|---|---|---|
| $8a_1-8a_2$ | $(2,2)$, $(4,0)$ | 0, 32 | 0, 4 | $[0,4]$ |
| $8a_1+8a_2$ | $(2,0)$, $(4,2)$ | 16, 48 | $2-3=-1,\ 6-3=3$ | $[-1,3]$ |

5. **Write what the C checks would say.** For each row, require `lo >= -4 && hi <= 8` **and** `lo >= E_low[i] && hi <= E_high[i]` on the computed clamped ends. All four comparisons per row hold by the table. Weight signs and order preservation extend them to every input in the box. With $\beta=1$ two hidden groups use the identical input box and format. With $\beta=2$ one group proves both promises.
6. **Pass what you earned.** The intersection with $E$, followed by ReLU, gives $[0,4]\times[0,3]$ in activation codes. Passing only the target guarantee would give $[0,8]^2$. Circle this fork. It changes what the next query is entitled to assume.
7. **Compare the scores on one pair $(u,v)$.** In the tight box the scores are $2u+2v+16$ and $2u+2v$. The largest target value is $2(4)+2(3)+16=30$, inside the upper code 31. Neither score clips. The gap is 16 codes everywhere. In the loose box try $(8,8)$. The raw scores 48 and 32 **both clamp to 31**. A solver would be right to object to that abstract pair. The hidden enclosures show why the actual prefix cannot reach it. No relational cut is needed here.
8. **Finish in the right units.** Every input in $[2,4]\times[0,2]$ leads to the strict integer win. For this particular toy the exact monotone coordinate encoder maps the real box’s endpoints to those very limits. Thus every input in the stated real toy box also has the result after encoding. This extra endpoint calculation is precisely what you must justify afresh for a deployed preprocessing path.

Close your notes. If you can draw the loose-box tie and then remove it *using the second checked assertion*, you can explain why the methodology has both a local and a final proof.

## Rehearsing the actual v15 talk

The cues below allocate **18:55** across slides 1–26, including the acknowledgement. Allow **1:05** for pauses, pointing and slide changes to fill the **20:00** presentation slot. The **5:00 Q&A** starts afterwards. These are rehearsal targets, not a measured speaking rate. Use the clock at slide 12 (5:40 elapsed), after slide 16 (12:15), and after slide 22 (16:40). Quoted lines are things you could say. Bold text within the stage cues is the one sentence to retrieve if you lose your place. [V15 slide deck](../LADC2026_PreQ-BMC_UFAM_v15.pdf)

### Opening and background

| Slide and allocation | What the audience needs, and your private cue | Where to point and what to say | Handoff and what to save |
|---|---|---|---|
| **1 · Title** · 0:20 | A decision property for one fixed-point implementation. Think of one digit. | Point to “fixed-point.” “A digit reader can round two weights and change its answer. **We want to choose a precision for each layer and check the decision the resulting C arithmetic makes.**” | “Let me show you how we get from a trained model to that check.” Leave the author affiliations on screen. |
| **2 · Agenda** · 0:15 | A route to the result. Think of the audience’s three questions: why, how, what happened? | Point from motivation to methodology, then results. “**I’ll start with the arithmetic that can change a decision, show how we check it, and finish with the scope of the result.**” | “Consider a device that recognizes digits locally.” Skip reading seven lines. |
| **3 · Embedded inference** · 0:30 | Resource constraints motivate the choice. Picture the reader returning a label. | Point to the digit, then the device budgets. “We want this reader to make its decision locally. Memory, compute and battery life all matter. **The reader ultimately returns the class its deployed arithmetic selects.**” | “One way to fit a model on a device is to change how the weights are stored.” Leave device measurements for the results discussion. |
| **4 · Model compression** · 0:25 | Precision is the quantity we vary. Think of keeping the connections. | Point to the three compression examples, stopping at 0.30 → 0.25. “**We keep the trained architecture and choose a fixed-point representation for each layer.** Now the number we use may differ from the one we trained.” | “Here is the grid that forces that choice.” Skip the pruning literature. |
| **5 · Fixed-point quantization** · 0:35 | Resolution, rounding and saturation. Think of gaps on a ruler. | Point at 0.30 above the grid and then at 1.75. “**This format can store a quarter exactly, so 0.30 becomes 0.25.** Halfway values round away from zero, and values beyond the end stop at the endpoint.” | “An entire layer has to compute using codes on grids like this.” Leave general bit-width formulas on the slide. |
| **6 · Fixed-point layer arithmetic in C** · 0:40 | The sequence defines the transition. Think “units before bias.” | Trace the five operations. “**The product carries two scales, so we divide by the input scale to get back into the bias’s units.** Then we add bias, clamp, and apply ReLU in a hidden layer. The last layer keeps signed scores.” | “Small changes in these values can have a visible effect.” Save the helper implementation for backup 30. |
| **7 · Quantization and decision boundaries** · 0:35 | One sign flip suffices. Hold the point still. | Point to the dot and the shaded wedge. “At this same point the original score is +0.02 and the rounded one is −0.10. **Only the weights changed, but the point now lies across the decision boundary.**” | “How do we ask whether that can happen anywhere near one input?” Leave the two line slopes visible. |
| **8 · Local robustness property** · 0:35 | A whole region, one target, every rival. Think about a tie. | Point from the image to the strict sign. “Allow each pixel a small change, clip to the raw range, then encode. **We want the chosen class to stay strictly ahead at every allowed input.** The encoder is one of the things that make that statement precise.” | “Which computation produces the two scores we compare?” Save the coverage diagnostic for slide 23. |
| **9 · Implementation-level verification** · 0:30 | Assumption, program and assertion have different jobs. Think “where, how, what.” | Trace `assume`, the C call and `assert`. “**We choose a domain, execute the integer score calculation, and ask whether a rival can tie or win.** The exact arithmetic between those lines matters.” | “A model checker can look for a bad execution of this small program.” Skip generator internals. |
| **10 · SMT-based bounded model checking** · 0:40 | What a verifier outcome licenses. Imagine producing one witness. | Point at the negated guarantee and the three outcome lines. “**The solver looks for a permitted execution that breaks the assertion.** If there is none under the complete modeled bounds, the obligation holds. A timeout leaves it open. A witness still belongs to the harness that produced it.” | “Earlier systems use these ideas for different verification objectives.” Save loop bounds for questions. |
| **11 · Related work** · 0:35 | Understand the contribution and its ancestry. Think “which object and which property?” | Follow the four rows. “QNNVerifier checks an existing fixed-point program. CEG4N refines precision against top-1 equivalence. Quadapter guides formats with preimages. **Our contribution connects that guidance to composable C checks and a strict output decision.**” | “Here is how the information moves through our method.” Save comparative times for slide 22. |

<a id="five-slides"></a>

### The five methodology slides

For each slide use level 1 to remember *why* its picture is on screen. Level 3 gives you a calculation to reproduce. Level 4 tells you when the claim needs a qualification. Then turn the page over and use level 2 in your own words.

#### Slide 12 · PreQ-BMC methodology overview · 1:05

**1 · Personally.** A format is a guess until a program has kept a promise. Think of two different questions as you follow the arrows. What choice looks promising? What evidence would let me keep that choice? The audience needs to see exactly where the second question begins.

**2 · On stage.** Point along the top row from left to right, then down to “Generate integer C” and back towards “Python composition.” “We already have a trained network, so we start there. DeepPoly follows the input region forward. That gives us information about the original decision and the values inside the network. Now work back from the decision we want. Those proposed ranges guide us toward useful formats. For a particular choice we generate the C operations and check the hidden neurons in groups. If a group fails to verify, we can try another choice. If the checks succeed, we pass their bounds forward. **The source guides the choice, and the generated C has to earn each bound we pass on.** At the very end we check that the target actually wins.” **To the next slide.** “Let’s look at the point where a desired range becomes an integer target.”

**3 · Whiteboard.** Draw three arrows: source box → source bounds, desired winner → proposed hidden bounds, candidate C → checked hidden bounds → checked winner. Write the toy’s $[-1/2,1]$ beside “proposed” and its first checked hidden row $[0,4]$ **in codes** beside “checked.” Different objects can occupy the very same place in a network diagram.

**4 · Specialist.** The source gate can return `Not_Eligible` when the bound screen fails. Exhausted candidate search is inconclusive. A failed abstract query need not expose an original counterexample. The bottom row is a family of local C harnesses under a fixed candidate plus trusted Python chaining. A final symbolic rival query is indispensable on the evaluated path. Save solver flags and the order of backtracking for backup 28.

#### Slide 13 · Preimage-guided quantization · 1:20

**1 · Personally.** Suppose you know where you will finish if I hand you a particular hidden value. Looking backwards lets you tell me which values to aim for. The difficulty is that the source describes those values in real units and a candidate stores integers. The audience needs to see both arrows and that change of units.

**2 · On stage.** Start at the safe output region on the right. Trace the backward arrow to $P$, then the forward arrow below it. “Imagine asking the last part of the network what it needs from the layer before it. We use that idea, inherited from Quadapter, to propose useful intermediate ranges. Going forward, I choose a scale and turn a proposed range into integer endpoints. I round them outward and reserve room for error from the parameters, rounding and earlier layers. Suppose the integer range is zero to ten and the allowance is three. The remaining target is three to seven. If no room remains we reject the choice. When the checker applies the allowance to three through seven, its comparison is again zero through ten. **The backward pass guides which formats we try. The forward C checks tell us what those formats actually do.**” **To the next slide.** “Now suppose one of those checks passes. What can I give to the next layer?”

**3 · Whiteboard.** Derive $f^{-1}([3,5])=[1,2]$ for $f(x)=2x+1$. Beside it write $[0.1,1.2]\xrightarrow{\times8,\ \mathrm{outward}}[0,10]\to[3,7]\to[0,10]$. Decode 10 aloud. It is 1.25. Pointing at this number explains why the integer assertion alone cannot certify real preimage membership.

**4 · Specialist.** The displayed subset is the desired sufficient condition on the real suffix. CBC minimizes a shared expansion until a modeled escape is feasible, using source affine bounds and center distances. Boundary tolerances and box projection limit what the numerical proposal establishes. Eq. 9 is in output codes and Eq. 11 needs the scaled endpoints. Save the individual error terms for backup 29.

#### Slide 14 · Layer-wise verification and contract composition · 1:35

**1 · Personally.** Imagine a colleague checked your second layer only up to five. Before using their result you owe them a reason your first layer cannot send six. The audience should be able to point to that reason on the slide. Think “same neuron, same input, two true statements.”

**2 · On stage.** Trace the top interface left to right, then move to the three interval bars. “Take one neuron. Its contract says that the clamped value before ReLU stays between minus three and eight. That alone would let us send anything from zero to eight to the next layer. Look at the second bar. For these same inputs we also checked a tighter enclosure in C, from minus one to five. So the value has to satisfy both statements. ReLU changes the negative end to zero. We can now give the next layer zero through five. **The second assertion is the reason we are entitled to pass the smaller interval.** Python passes those endpoints with their scale. Pick any starting input and follow it: the first layer puts it inside the second layer’s assumption. The same reasoning works again at the next layer.” **To the next slide.** “We need that promise from every neuron. How many should one solver call handle?”

**3 · Whiteboard.** Write Eq. 7 $\forall a\in A^\ell,\ z^\ell(a)\in G^\ell_{\rm pre}$. Beneath it write $\operatorname{ReLU}([-3,8]\cap[-1,5])=[0,5]\subseteq A^{\ell+1}$ (Eq. 8 with tightening). Test a proposed successor box $[0,4]$. Point to 5: the current evidence permits it, so more evidence would be needed for that handoff.

**4 · Specialist.** The hidden harness checks the instantiated clamped extrema against both enclosures when tightening is used. Monotonicity extends them across the input box. Python applies activation, stores the bound and supplies it at the right scale to the right successor. Nonempty domains, all rows, required reachable assertions, representability and semantic correspondence are premises. A logged inclusion alone gives little information if both operands were copied from the same value. Keep detailed provenance for Q&A.

#### Slide 15 · Block-wise verification of hidden layers · 0:55

**1 · Personally.** Imagine ten signed promises on a sheet. You can ask two people to check five each. Whichever promise they inspect, they must see the same whole input and the same version of the program. The audience needs to identify what was split.

**2 · On stage.** Trace across the row marked $\beta=5$, then the row marked $\beta=2$. “Each square is one hidden output neuron. Five at a time makes two queries. Two at a time makes five. Every neuron still sees all its inputs. Every group uses the same layer format. If I hand you any input from that box, the first group has proved its statements for that input, and so has the second group. Collect all the groups and you have every row for that same input. **We split the list of obligations and keep the layer computation fixed.** Smaller groups can make one query cheaper, but we must run more of them.” **To the next slide.** “Let’s open a hidden query and compare it with an output query.”

**3 · Whiteboard.** Write $G_1(a)\land\cdots\land G_{10}(a)$, circle pairs, then put “for all $a\in A$” over each pair. This is Eq. 13. If you leave out row 10 you cannot reconstruct the original conjunction. With $\beta=0$ or 10 there is one hidden group by different routes.

**4 · Specialist.** Each disjoint group covers fixed rows of a dense layer. Common input, fixed tensor values and identical Q/I/F define the instance. No cross-group neuron output feeds another row of that same layer. Eq. 13 concerns truth of obligations and predicts no numerical speedup. Save per-query budgets and total invocation counts for backups 31 and 34.

#### Slide 16 · Hidden-layer and output verification obligations · 1:40

**1 · Personally.** The hidden question is “How far can one number go?” The output question is “Can this number catch that one *on the same input*?” Say them aloud in that order. Most of the intellectual work on this slide is explaining why the verifier changes tactics.

**2 · On stage.** Point left, then right, then down to cuts. “On the left, consider a hidden neuron with one positive and one negative weight. For the smallest sum, take the smallest input under the positive weight and the largest under the negative one. Reverse those choices for the largest sum. Rounded division and clamping preserve their order when the intermediates fit. The C harness checks those two ends. Now look on the right. Suppose one score is a hidden value plus one and the other score is that hidden value itself. Their ranges can overlap. But if I give both scores the very same value, the first one always wins by one. **At the output we ask whether any rival can catch the target on one shared vector.** We repeat the check for every rival. If we use a relation to restrict that vector, we first prove the relation on the actual integer prefix.” **To the next slide.** “That defines one successful case. Let’s see which cases we evaluated.”

**3 · Whiteboard.** Draw the four corners for $3x-2y$ and label −5 and 5. Beside them draw $h$ and $h+1$ for $0\le h\le3$. Compare both lines at $h=2$. Write $3>2$. Then compare the target at 0 with the rival at 3 and cross out that comparison. Write Eq. 17 as “for every shared $a$ in the final box satisfying the validated cuts, $\hat y_t(a)>\hat y_j(a)$.”

**4 · Specialist.** The mathematical lemma justifies using two sign-selected ends of each hidden row. ESBMC checks the actual instantiated C obligations there. The final queries are genuinely symbolic, compute both integer logits including clipping, and treat ties as violations. Only relations validated by a separate exact-prefix harness on the first integer box may restrict the final domain. An abstract violating vector needs prefix reachability before it is a network counterexample. Keep the cut ablation for backup 35 and use backup 32 for the interval screen.

### Results, scope and closing

On slides 17–22 let the table carry the lookup numbers. Keep three quantities in your head: **26 configured regions**, **68.5 to 2.6 seconds** for the largest hidden check in the matched example, and **roughly 60–78%** nominal packing potential. Attach a noun and a denominator to each. The exact storage interval on the slide is 59.6–78.4%.

| Slide and allocation | Question the audience needs answered, and your private cue | Where to point and what to say | Handoff and what to save |
|---|---|---|---|
| **17 · Experimental setup** · 0:40 | What counts as one case? Think model, center, radius. | Point to “Centers” and “Radii per center.” “Iris varies the center, Seeds varies the radius, and two MNIST models reuse the same digit at several radii. **Five dense networks and sixteen model/sample centers give twenty-six configured regions.** The main setting uses two neurons per block and 300 seconds per query.” | “Each of those regions now has a concrete integer obligation.” The primary commands used ESBMC 7.11.0, Z3 on MNIST and Bitwuzla on Iris/Seeds, 20 GiB per query with reported full unwinding and unwinding assertions. Save the hardware and radii lookup for questions. |
| **18 · Encoded-domain verification results** · 0:55 | What actually passed? Think of the first box and the last rival. | Point first to the formula and then to 26/26. “**On every one of those twenty-six assumed integer boxes, the hidden contracts and all strict output comparisons closed.** That is ten Iris, three Seeds and thirteen MNIST regions. The overall log says `PARTIAL_VERIFIED` because a separate optional no-saturation check was skipped. The checked classifier uses saturation as specified.” | “What did it cost to obtain these checks?” Save the earlier 1/10 figure for backup 37: separate earlier MNIST evaluation, stricter deployed-transfer criterion, nine inconclusive. The headline supplies neither per-case encoder coverage nor a population success rate. |
| **19 · Impact of block size on verification cost** · 0:55 | What did splitting buy and cost? Think of *one* hidden query versus *all* calls. | Point only to the $\beta=5$ and 1 rows first. “**Under the same 300-second limit the largest hidden check fell from 68.5 to 2.6 seconds, while total ESBMC calls rose from 14 to 22.** Sampled hidden process-tree memory fell from 610 to 190 MiB. For this run the full pipeline also fell from 209.2 to 100.8 seconds.” | “Does that direction survive a wider hidden layer?” The separate $\beta=0$ and 10 controls used 1200 and 900 seconds per query. Their ratios to the smaller groups cannot establish a controlled speedup. Backup 34 carries every row. |
| **20 · Block-size trend at widths 10, 25 and 100** · 0:30 | How far did the trend extend? Think maximum per run. | Point to the time axis on panel (a), then the memory axis on (b). “**Smaller groups also reduced the largest hidden-query costs at the other two tested widths.** Each point is one run’s maximum. The width-100 case gives us an exploratory observation beyond the main suite.” | “Those measurements are verifier costs. What kind of classifier did the search select?” Leave numerical values on the axes. |
| **21 · Accuracy and nominal storage reduction** · 0:45 | What did the chosen formats retain and what would packing save? Think “tested,” “estimated,” “measured.” | Point at one row and the packing percentage below the table. “For example, the MNIST 25 candidates average 91.31% C test accuracy. The C and fixed-point Python agreed on the full test splits. **At the selected logical widths, packed parameters would use 59.6 to 78.4 percent fewer bits than float32.** The actual arrays use 64-bit elements.” | “How do these outcomes compare with what other verification tools promise?” Medians and quartiles concern synthesis/verification wall time. Device RAM, latency and energy were unmeasured. Keep model-specific numbers and the exploratory row for backup 33. |
| **22 · Comparison with Quadapter and CEG4N** · 0:40 | What question did each tool answer? Think of the column headings before the stopwatch. | Point across one saved case. “In these four cases Quadapter verified containment in its quantization model. Our generated C checks verified strict integer decisions. CEG4N asked about float-to-quantized top-1 equivalence and timed out. **Each result belongs to a different proof obligation.**” | “Let me draw the exact boundary of our own result.” Budgets and precision searches differ, and the exports do not independently establish Keras/ONNX tensor identity. Save timing ranges for backup 36. |
| **23 · Scope of the encoded-domain guarantee** · 0:50 | What would extend the result to the raw neighborhood? Think “does the image fit?” | Follow the raw box through $q$ and pause at the question mark. “**Every encoded input produced by the actual preprocessing has to land inside the box we verified.** If one boundary value rounds to an omitted code, the integer check says nothing about that input. The campaign did not independently close that bridge for all cases.” | “That missing step gives us a concrete next verification target.” Save the exact float32 value for questions. |
| **24 · Limitations and future work** · 0:35 | Which limitation calls for which test? Think coverage first, cost second. | Point to the first row and the cuts figure at the bottom. “**A direct next step is a checkable certificate tying the real input encoder to the verified box.** We also need better evidence on scale and cost. Cut validation took 82.3% of recorded ESBMC time and added no verified regions in this ablation.” | “With that scope in mind, here is what the work establishes today.” Keep the full list of future work on screen. |
| **25 · Conclusions** · 0:35 | Recover contribution, evidence and scope. Think one complete sentence before any numbers. | Point from “Integration” to “Verification” and “Query cost.” “**We connected property-guided format selection to checked integer computations and a strict final decision.** The contracts closed on the 26 configured encoded domains. Smaller groups reduced individual checking costs in our experiments, and the selected widths offer a nominal packing opportunity.” | “Thank you. I’d be happy to discuss any step of the argument.” Leave the larger-network discussion for Q&A. |
| **26 · Thank you. Questions?** · 0:15 | Acknowledge support and give the audience the floor. Think “stop here.” | Point to acknowledgements. “We thank CETELI and the Department of Electrical Engineering at UFAM, CAPES, and Instituto Serrapilheira. **Thank you. I welcome your questions.**” | Pause on 26 for Q&A. Open a backup only in response to a question. Slides 27–37 are technical backups and 38–41 are references. |

Evidence behind the six results slides is available in the accepted paper’s Table 2 (suite, accuracy, formats and wall time), Table 3 (corresponding tool-native results), Table 4 and Figure 2 (block controls), and the archived records. [Accepted paper](../../../papersANDdissertation/LADC_2026_Jo%C3%BDo_Victor%20%281%29.pdf) · [Cohort summary](../data/cohort_summary.csv) · [Block control records](../data/figure_block_cost.csv) · [Corresponding cases](../data/corresponding_baseline_cases.csv) · [Query stages](../data/query_stages.csv)

## Fourteen transitions you can say in one breath

If a transition feels arbitrary, ask what question the previous slide left unanswered. The right-hand column explains why the next slide belongs there.

| Move | Spoken bridge | Why it follows |
|---|---|---|
| Quantization → robustness | “We just changed a decision at one point. Could that happen anywhere in the neighborhood we care about?” | A point example motivates a property over a set. |
| Robustness → implementation | “Before I can promise the class stays ahead, I need to say exactly which arithmetic produces its score.” | The same weights under different rounding rules can give different decisions. |
| Implementation → SMT/BMC | “Once the arithmetic and the assertion are written in C, we can ask for an execution that breaks the assertion.” | A software assertion turns the desired claim into a solver question. |
| Related work → method | “We borrow the idea of working back from a desired decision. Here is how we connect that idea to checks on the C we generate.” | Prior methods explain where the guidance comes from and what additional evidence is needed. |
| DeepPoly → MILP | “Now we know where the original network might go. Let’s start from the winner and ask which of those intermediate ranges are worth aiming for.” | Source bounds and center values give the backward optimization a starting shape. |
| MILP → format | “The backward pass gives us a proposed range. Which grid might let this layer land there?” | A range in real units still needs a scale and a representable candidate. |
| Format → C | “Now that the scale is fixed, the weights and rounding steps determine a particular integer computation we can check.” | Choosing a candidate fixes the program instance. |
| C → hidden checks | “For a hidden row, we can identify exactly which allowed inputs drive its sum furthest in either direction.” | Fixed weight signs and a box permit endpoint reduction. |
| Hidden checks → contracts | “Both ends fit. What does that entitle the next layer to assume?” | A checked clamped result must become a valid activation enclosure. |
| Contracts → blocks | “This promise is needed for every output neuron. Can we ask for it a few neurons at a time?” | The layer promise is a conjunction over rows. |
| Hidden checks → symbolic output | “We know how far each hidden value can go. To decide the winner, the two scores have to race on the same input.” | Separate extrema can combine mutually incompatible executions. |
| Method → evaluation | “We now know what a successful case would mean. How often did we obtain that evidence on the configured suite, and at what cost?” | A specified success criterion makes the numerator and cost interpretable. |
| Results → limits | “Those successes start at an integer box. Where does that leave the original input neighborhood?” | Moving the domain boundary introduces an additional premise. |
| Limits → conclusions | “With the encoder obligation explicit, we can say precisely what the checks bought us today.” | The scope qualifies the contribution without erasing the integer result. |

<a id="defense-practice"></a>

## Seventeen questions worth practicing aloud

These are selections from the earlier 53-question investigation. Each short answer is meant for roughly twenty seconds. First answer the concern in ordinary language. Reach for the follow-up detail only when someone asks for it. Backup numbers refer to v15. [Full technical defense guide](../LADC2026_Technical_Study_and_Defense_Guide.md) · [Mathematical audit](../MATHEMATICAL_AUDIT_LADC2026.md) · [Recorded boundary diagnostic and implementation audit](../../../ladc2026_review/methodology_audit_response.md)

**1. How can two endpoints say anything about hundreds of inputs?** The concern is whether two tests are being passed off as universal evidence. The idea is to *derive* the worst inputs for each individual row.

*On stage.* “For a fixed neuron, every weight tells me which way its input moves the sum. I can choose all the minimizing endpoints together, and all the maximizing ones together. The C checks those two results. Order-preserving rescaling and clamping put every intermediate result between them.”

*If pressed.* The corners differ by row, and the argument assumes representable partial sums and a Cartesian domain. A box enclosing a more correlated reachable set remains conservative. Saying that the all-low and all-high corners suffice would fail even for $3x-2y$. **Backup 30.**

**2. If the endpoints are simple arithmetic, why do you need a model checker?** The concern is what evidence the tool adds after the mathematical reduction. The idea is to bind a valid lemma to a particular emitted C computation.

*On stage.* “The mathematics tells us which inputs suffice. We still have to show that the generated code, with these constants, types and rounding operations, satisfies its assertions there. ESBMC does that job and also handles the genuinely symbolic comparisons at the output.”

*If pressed.* An independent exact checker could replace the ground checks with a faithful correspondence argument. Direct whole-network BMC is another possible design with different correlation and formula-size trade-offs. The whole-hidden-layer control supplies no end-to-end comparison. Claiming ESBMC is uniquely necessary, or faster than a monolithic network check, would exceed the evidence. **Backups 30, 32 and 34.**

**3. Why do you need DeepPoly and a backward preimage?** The concern is whether analyzing the source buys anything for an integer program. The idea is to spend verification effort on candidates informed by the property.

*On stage.* “There are many ways to assign precision across layers. Forward bounds tell us what the trained network can reach and whether the source decision separates. Working backward gives us ranges to aim for when we try formats. The separate integer checks decide whether a particular choice works.”

*If pressed.* Input-dependent affine bounds, numerical endpoints and centers shape CBC’s expansion search. A poor proposal can hide a useful candidate. Claiming each numerical projected box has been independently proved real-safe would skip the tolerance and projection issues. **Backups 28–29.**

**4. What does the error budget buy if it cancels?** The concern is whether a claimed robustness margin is merely algebra. The idea is to identify precisely where the budget changes the algorithm.

*On stage.* “Take zero to ten with allowance three. The target becomes three to seven. The harness expands it back to zero through ten. The allowance can reject a format when the inner interval is empty. The final integer decision gets its evidence from the C bounds and output comparisons.”

*If pressed.* Changing the fractional width changes the outer hull, coefficients and inherited errors. For a fixed nonempty target the cancellation is exact. Saying the checked value must lie three codes inside the real preimage would misread the assertion. **Backup 29.**

**5. Why can Python pass a narrower interval to the next layer?** The concern is whether orchestration silently removes difficult inputs. The idea is that *two checked facts about the same computation* justify the intersection.

*On stage.* “The first contract allows minus three through eight. The same C computation also satisfies a second enclosure, minus one through five. Both statements hold on the same inputs. Applying ReLU to their intersection gives zero through five, and Python passes that verified range at the same scale.”

*If pressed.* Fix an arbitrary execution and apply Eq. 7 followed by Eq. 8 at each layer. Without the enclosure assertion, or with a differently scaled successor, that induction fails. Saying any smaller assumption makes the proof stronger confuses a stronger premise with a stronger conclusion. **Backup 28; main slide 14 has the bars.**

**6. Why does splitting the layer preserve the claim?** The concern is that each solver could have checked a different, easier problem. The idea is to fix any one input and collect all row facts about that very input.

*On stage.* “Each group proves its rows for the entire same input box and the same selected layer format. Give me any input from that box. Every group’s proof applies to it, so collecting the groups gives me every row of the original layer.”

*If pressed.* This is distribution of universal quantification over conjunction. Check coverage of all row indices and the identity of parameters and scales across groups. Combining successful blocks picked from different format attempts would describe no single verified candidate. **Backup 31.**

**7. How do you know the wide accumulator cannot overflow?** The concern is whether the monotonicity argument survives machine arithmetic. The idea is to make representability an explicit premise.

*On stage.* “We widen before multiplying and accumulate in signed 128-bit arithmetic. Width alone is insufficient. The intermediate products, sums and rescaling operations must fit for this candidate and its input bounds. Otherwise the extremum argument could fail before the logical output clamp runs.”

*If pressed.* The historical safety check uses a static Python bound. The reported ESBMC configuration does not independently prove absence of all signed overflow. Inspect the guard as well as the emitted arithmetic and reports. The prior audit found two main rows whose reported safety field cannot be reconstructed from their named clean source revision alone. That leaves a provenance question about the executed revision. It supplies no observed overflow. A claim that every possible model is safe because it uses 128 bits would be misleading. **Backups 27 and 30; historical evidence in the defense guide.**

**8. What exactly is the object ESBMC verifies?** The concern is whether a theorem about a local program has been extended to the compiler or hardware. The idea is to name the object at each proof boundary.

*On stage.* “ESBMC checks generated C harnesses for a selected candidate. They instantiate the integer kernel for hidden bounds, output comparisons and any prefix relation we use. Connecting those results to the exported inference routine relies on matching tensors, scales, operations and composition.”

*If pressed.* Integer Python and compiled C agreed on tested full splits. That empirical cross-check supports correspondence but does not prove whole-binary equivalence for arbitrary inputs, compiler flags or targets. Avoid saying that ESBMC checked the executable running on a physical device. **Backups 28 and 30.**

**9. What exactly did you prove at the output?** The concern is whether valid hidden ranges suffice to identify a class. The idea is to compare competitors pairwise on a shared state.

*On stage.* “For each rival we choose one symbolic vector in the final hidden box, restrict it only by validated relations, then compute both C scores on that vector. We require a strict lead. The layer contracts put every reachable final state inside this domain.”

*If pressed.* $h+1$ and $h$ have overlapping ranges on $[0,3]$ and a constant positive gap on any one input. A tie fails Eq. 17. A SAT hidden vector can be spurious until a prefix witness establishes reachability. Declaring a network attack from the box witness alone would change its meaning. **Backup 32.**

**10. What is original if Quadapter already synthesizes layer formats?** The concern is how the paper extends established work. The idea is to identify the missing connection between an upstream choice and a downstream program property.

*On stage.* “Quadapter supplies the idea of selecting formats from backward ranges. Our contribution is to connect that search to the generated fixed-point C, carry checked bounds between its layers, split hidden-row obligations, and verify a strict target-versus-rival decision for the selected implementation.”

*If pressed.* QNNVerifier already verifies fixed-point programs and CEG4N already searches precision for another objective. The integration and its evaluated proof obligations are the contribution. Claiming to have invented preimages, model checking or the conjunction law would weaken the answer. **Backups 28 and 36.**

**11. What exactly succeeded 26 times?** The concern is the numerator, denominator and quantifier. The idea is to name one configured *region* and then state the property that closed there.

*On stage.* “Each case fixes a model, sample and radius, then obtains a candidate and a first integer box. Across the 26 configured regions, the recorded evidence supports the hidden contracts and a strict win against every rival throughout that box, under the implementation and composition assumptions.”

*If pressed.* Five dense models, 16 model/sample centers, ten Iris regions, three Seeds, thirteen MNIST. The width-100 pilot stands outside the denominator. Describing 26 independent draws or 26 independently certified real-input neighborhoods would overstate the experiment. **Backup 33; main slides 18 and 23.**

**12. Why does the status literally say `PARTIAL_VERIFIED`?** The concern is selective reporting of a more favorable label. The idea is to open the overall result and identify each relevant obligation.

*On stage.* “The overall status records that we skipped a separate optional check for absence of saturation. Saturation is part of the arithmetic in the classifier we checked. The encoded contracts and strict output comparisons did complete. We report that specific success and keep the original overall status.”

*If pressed.* A selected winner can survive even when a value clamps. Intermediate overflow remains a different issue. The skipped check and the absent independent real-encoder coverage certificate are also distinct issues. Calling the raw result an unconditional `VERIFIED`, or interpreting it as ‘half the inputs passed,’ would both be inaccurate. **Backup 28 for the obligations; main slide 18 gives the literal status.**

**13. Can you extend that claim to the original real inputs?** The concern is whether the first assumption includes every deployed encoding. The idea is set inclusion at the entry point.

*On stage.* “We need the actual encoder’s image of the whole real region inside the first integer box. Near a half step, rounding an endpoint to float32 first can move its code from zero to one. Then a perfectly good proof starting at one has missed a possible input.”

*If pressed.* In the diagnostic, at scale eight the true lower endpoint is about 0.06249999999900002 and float32 gives 0.0625. The omitted code changes the toy’s decision. No such witness was identified inside a published encoded box. Saying a monotone quantizer repairs an endpoint already rounded the wrong way would miss the issue. **Backup 28 for the first box; main slide 23 for the inclusion.**

**14. How do you reconcile 1/10 with 26/26?** The concern is a possible contradiction between the paper’s headline counts. The idea is to compare the success criteria and the cohorts before comparing fractions.

*On stage.* “One in ten belongs to an earlier MNIST evaluation under its deployed-transfer criterion. Nine cases remained inconclusive. Twenty-six in twenty-six belongs to a later configured suite and reports encoded-domain contracts with strict output margins. The two fractions answer different questions.”

*If pressed.* A region whose encoded contract closes still needs an encoder argument for the real neighborhood. Subtracting one numerator from the other or claiming a measured improvement from 10 to 100 percent would compare unlike evaluations. **Backup 37.**

**15. Is there a fair speedup from blocking?** The concern is comparability of the timing evidence. The idea is to compare like budgets and say what the timed quantity measures.

*On stage.* “Look at the one-, two- and five-neuron settings at 300 seconds per query. On the ten-wide example the maximum hidden time falls as groups shrink, while calls rise. The whole-layer and one-full-block runs used longer, different limits, so I would report those controls separately.”

*If pressed.* The 1200-second whole-layer and 900-second full-block controls each finished. Sampled RSS is process-tree memory during checking. One run per configuration offers no distribution over repeated runs. Neither the controls nor Eq. 13 establish a general or end-to-end speedup. **Backup 34.**

**16. How did you know a relational cut was safe to assume?** The concern is whether an appealing inequality might exclude the only counterexample. The idea is to change the proposed assumption into a separate assertion first.

*On stage.* “We go back to a symbolic input in the original encoded box and execute the selected integer prefix. There we assert the proposed relation on the actual hidden values. Only a successful check lets us assume it later when comparing the output scores.”

*If pressed.* Direction coefficients, endpoints, product units, input domain, tensors and prefix formats must match. A timed-out optional cut can be dropped conservatively. Trusting the real MILP proposal on its own would skip the integer validation. **Backup 32 for where cuts enter, 35 for their cost; main slide 16 for the prefix check.**

**17. Why did the cuts cost so much without certifying more cases?** The concern is whether an optional refinement justified its expense. The idea is to separate the cost observed in the log from a universal explanation.

*On stage.* “Checking a cut requires reasoning through the integer prefix. Many such validations timed out, and validation consumed about 82 percent of recorded ESBMC time. The paired runs without cuts already verified the same regions with the same formats, leaving no extra successes to gain in that suite.”

*If pressed.* The matrix records 100 successes and 208 timeouts in 308 validation attempts. Six of the 26 cut-on/off pairs used different revisions. There were zero recorded hidden refinement rounds. The figure is neither total pipeline time nor evidence that cuts never help. **Backup 35.**

<a id="recall"></a>

## Active recall at the whiteboard

Close the page below each question before speaking. Answer with a drawing, a number or one sentence of your own. For each round ask a colleague to change **one** value or premise. An answer you can adapt is more valuable than a sentence you can repeat.

| Round | Prompt to answer aloud | Listen for this idea; if it is missing, try the small test |
|---|---|---|
| 1 | Why divide by the previous activation scale? | Name both scales carried by a product. With input scale 4 and parameter scale 8, ask what one unit of the sum is worth before and after division. |
| 2 | What can the original network produce, and what would the remaining network accept? | Draw the reachable segment and the larger safe half-plane. Give one acceptable point the prefix could never reach. |
| 3 | Where does a backward proposal end and a proof obligation begin? | Work $[0,10]\to[3,7]\to[0,10]$. Change the outer interval to $[2,5]$ with allowance 2. Explain why the candidate stops before a C assertion. |
| 4 | Why does the negative coefficient select the upper input for a minimum? | Hold $x$ fixed in $3x-2y$ and raise $y$. Then choose both coordinates of the minimizing corner without enumerating them. |
| 5 | What does the next layer assume, and who earned that assumption? | Derive $[0,5]$ from two checked pre-activation enclosures. Remove the second assertion and say which larger box is still justified. |
| 6 | Can I prove five pairs of rows separately? | Pick one arbitrary common input. Collect each group’s guarantee on it. Now change the format in just one group and explain the break. |
| 7 | How can overlapping logit ranges coexist with a guaranteed winner? | Ask for the single $h$ that gives target 1 and rival 3 in the $h+1,h$ example. Rephrase the output assertion in spoken English. |
| 8 | Can I use $h_1=h_2$ because many traces show it? | Turn the hoped-for assumption into a prefix assertion over every original integer input. Say what you do if it times out. |
| 9 | Where does the theorem start, and what extra fact changes its domain? | Write $q(B)\subseteq A^1$. Put missing code zero outside the box. Explain how all 26 integer results can stand while a general transfer argument fails. |
| 10 | You have sixty seconds and a blank board. Can you reconstruct the entire contribution? | Draw the search, the C checks, the chain and the final race. State one result and its unit of evidence. Ask your listener which arrow they would challenge. |

In a live coaching exchange, we work on one answer at a time. I’ll identify the step you explained correctly, isolate any substantive mistake, give a smaller case that exposes it, help you phrase the correction naturally, and ask a nearby question to see if it transfers. For instance, if you tell me that passing $[0,5]$ is safe because it fits inside $[0,8]$, we’ll trace a possible value of 7 and locate the assertion needed to exclude it.

## When you lose your place on stage

| Look at | Ask yourself |
|---|---|
| DeepPoly | Where might the original network go from this neighborhood? Do its source score bounds separate? |
| Backward MILP | Given the desired winner, which intermediate ranges should guide the search? |
| Format selection | Which scale and width shall we try, and is there room for the candidate allowance? |
| Generated C and ESBMC | For this choice, do the actual endpoint operations and required assertions keep their promises? |
| Contracts | Does everything this layer can send fit what the next layer assumes, in the same units? |
| Blocks | Have we collected every row’s promise for one and the same layer and input box? |
| Output verification | Could a rival tie or beat the target when they receive one shared hidden vector and only validated cuts are assumed? |
| Encoder coverage | Does every starting real input actually encode to a value where our proof begins? |

If all eight questions disappear under pressure, reconstruct just **one computation**: “Where could this input go? What precision shall we try? What did the C checks let us pass forward? Can a rival catch up there?” Then point to the first box and name the domain. The equations can follow from that drawing.

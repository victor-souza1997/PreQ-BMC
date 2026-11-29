"""Speaker notes for the v4 (Assertion-Evidence) main slides, keyed by slide function.

time: planned seconds; message: the one thing to remember; say: the script; transition: bridge to the next
slide; qualify: limitation to keep in mind (optional). Backup slides keep the notes written in build_deck.py.
"""

NOTES = {
    "s_title": dict(
        time=25, message="We verify the generated fixed-point C, not only the trained model.",
        say=("Hello, everyone. I am João Victor de Souza, from the Federal University of Amazonas, presenting joint "
             "work with Janislley de Sousa, Iury Bessa, Eddie Filho and Lucas Cordeiro. Our question: when a neural "
             "network is quantized and turned into C code, can we prove a property of that C code, and not only of "
             "the model we started from?"),
        transition="I will start with why networks are quantized at all."),
    "s_agenda": dict(
        time=15, message="Seven parts, from motivation to conclusions.",
        say=("The talk has seven parts: motivation, background, related work, the method, the setup, the results, "
             "and the conclusions."),
        transition="First, quantization."),
    "s_why_quantize": dict(
        time=45, message="Quantization puts every value on a grid with a fixed step and range.",
        say=("Embedded targets have little memory and simple arithmetic, so networks are often quantized: every "
             "weight and activation is stored as an integer with a fixed scale. The slide shows a small illustrative "
             "format, one integer bit and two fractional bits. Values sit on a grid with step 0.25, between minus 2 "
             "and 1.75. The weight 0.30 is stored as 0.25. The value 2.4 does not fit, so it saturates at 1.75. In "
             "our method each layer gets its own format, between 6 and 15 bits. Whether this saves memory or time "
             "depends on the implementation."),
        transition="Rounding looks harmless, but it can change a decision.",
        qualify="Our C backend stores parameters as int64, so the reported memory savings are nominal (RQ3 slide)."),
    "s_decision": dict(
        time=35, message="Small numerical differences can change a decision near a boundary.",
        say=("Here is a score with two inputs; positive means class A. In floating point the score is plus 0.02, "
             "so class A. After rounding the weights and inputs to the grid and rescaling the integer sum, the score "
             "is minus 0.25, class B. Small numerical differences can change a decision when an input lies near a "
             "boundary. This is a hand-made example; the full derivation is in the backup."),
        transition="So which property do we want the quantized program to keep?",
        qualify=("Illustrative only: not an experimental result, not an adversarial attack, and quantization does "
                 "not always reduce robustness.")),
    "s_robustness": dict(
        time=55, message="Local robustness: one class wins for every input of a bounded region.",
        say=("We take a reference input, for example MNIST test image 3, a handwritten zero, and every image whose "
             "pixels differ from it by at most epsilon. In our MNIST regions, epsilon goes from a quarter of a grey "
             "level to four grey levels. Local robustness means the target class wins for every image in that "
             "region: its score is strictly larger than every competitor's. This is not accuracy, which counts "
             "correct answers on a test set. It is not correctness either: a network can be robustly wrong. Testing "
             "checks a few images of the region; verification has to cover all of them."),
        transition="This property is usually established for the float network. The question is what happens in the C."),
    "s_bridge": dict(
        time=50, message="The float property must be established again for the generated C.",
        say=("The same region goes through two computations. For the floating-point network, DeepPoly establishes the "
             "property; if it cannot, the region is not eligible. The generated C computes with rounded weights, "
             "integer rescaling, finite accumulation and saturation, in a fixed order. Quantization changes the "
             "numerical behaviour, so even if the original model satisfies the property, we cannot assume the "
             "generated integer implementation preserves it. We have to establish it again for the fixed-point "
             "operations themselves, and that is what PreQ-BMC does, over the encoded integer inputs of the C."),
        transition="Three tools take part in this, with different roles.",
        qualify="We verify C semantics, not the compiler, the binary or the hardware."),
    "s_roles": dict(
        time=45, message="DeepPoly checks the source model, MILP guides synthesis, ESBMC verifies the C.",
        say=("DeepPoly works on the float network and checks the source property; that decides whether a region is "
             "eligible. MILP computes backward preimages, which become targets for the layer contracts; it guides "
             "the search. ESBMC is the bounded model checker: for each generated C harness it builds the formula "
             "'assumption and not guarantee', and Z3 decides it. Unsatisfiable means verified; a timeout is "
             "inconclusive, never a proof. The encoded-domain result rests on these ESBMC checks; DeepPoly and MILP "
             "outputs are not assumptions inside that proof."),
        transition="This division of roles is also what separates us from related work.",
        qualify=("The ESBMC result still trusts ESBMC and Z3, the harness generator, the Python construction of the "
                 "input box and the static 128-bit range bound.")),
    "s_related": dict(
        time=55, message="Analysis is inherited from Quadapter; C-level checking, contracts and blocks are ours.",
        say=("From Quadapter we inherit the analysis side: DeepPoly, the MILP preimages and the layer-wise search over "
             "formats. What we add is the implementation side: C harnesses with the deployed integer arithmetic, "
             "ESBMC checks for every certifying obligation, layer contracts with explicit composition and output "
             "margins, and block-wise decomposition. The related tools prove different guarantees. QNNVerifier runs "
             "ESBMC on an existing implementation as one monolithic query, without synthesis. CEG4N proves top-1 "
             "equivalence between float and quantized networks. Quadapter proves preimage containment on its "
             "quantization model. So later comparisons are about guarantee types, not a ranking."),
        transition="This leads to our research questions."),
    "s_contrib": dict(
        time=40, message="Three RQs: how many regions verify, what blocks buy, what quantization costs.",
        say=("Our research question is how to synthesize fixed-point formats while obtaining formal guarantees about "
             "the generated C. The evaluation answers three questions: how many of the selected regions verify; "
             "whether blocks reduce query time or memory; and what accuracy and memory the formats give. The "
             "contributions are the methodology, the contracts and their composition, the block-wise strategy, and "
             "an evaluation on five networks."),
        transition="Now the method, first as an overview."),
    "s_overview": dict(
        time=55, message="Analyze, synthesize, verify; only a fully verified chain counts.",
        say=("The method has three stages. First, analysis of the float network: DeepPoly checks the source property "
             "and MILP computes a preimage for each layer. Second, synthesis, layer by layer: choose a candidate "
             "format, derive an error budget, turn the preimage into an integer contract and generate C harnesses. "
             "Third, verification: ESBMC checks every neuron block, the composition into the next layer, and finally "
             "the output margins against every competitor. If a check fails we try the next format; if none is "
             "left, the region is inconclusive. Only when everything holds is it reported as verified, over the "
             "encoded input box."),
        transition="Next, what the generated C actually computes.",
        qualify="The full flowchart, with every branch, is in the backup."),
    "s_semantics": dict(
        time=50, message="ESBMC checks the same integer kernel that the backend exports.",
        say=("Each layer multiplies integer weights and activations, divides by the input scale with round half away "
             "from zero, adds the bias, saturates to the layer's width, and, for hidden layers, applies ReLU. A layer "
             "contract has an assumption, an integer input box, and a guarantee, a box for the clamped "
             "pre-activation. The harness and the exported backend use the same arithmetic helpers, so ESBMC checks "
             "the arithmetic that is actually deployed in C. One assumption remains: every 128-bit intermediate "
             "must be representable, which a static bound checks."),
        transition="Where do the contract targets come from?"),
    "s_synthesis": dict(
        time=45, message="Backward preimages give each layer a contract target.",
        say=("Forward, DeepPoly tells us which activations are reachable. Backward, the MILP preimage tells us which "
             "activations are good enough for the float suffix. The preimage cannot be used directly, because "
             "quantization moves the computation, so we shrink it by an error budget delta. If a coordinate becomes "
             "empty, the format is rejected before ESBMC runs. ESBMC then checks that the pre-activation lies in "
             "the target widened again by delta, which is the integer preimage box."),
        transition="One verified layer is not enough; the layers have to compose.",
        qualify="The preimage only guides the search; soundness comes from the ESBMC chain."),
    "s_composition": dict(
        time=55, message="Each verified output box becomes exactly the next layer's assumption.",
        say=("This is the step that turns layer checks into a network result. For layer l, ESBMC proves that every "
             "input of the assumed box produces a clamped pre-activation inside two boxes: the contract and a "
             "separately proposed enclosure E. The next layer then assumes exactly the ReLU of their intersection, "
             "and its harness is generated with that box. So every reachable activation stays inside the next "
             "assumption, layer after layer. At the end, the output margins Psi j show that the target beats every "
             "competitor. Together this proves the statement at the bottom: for every integer input of the first "
             "box, the target wins."),
        transition="Large layers make each harness large; blocks address that.",
        qualify=("The paper's Eq. 8 states the rule without tightening; with tightening the next box is this smaller "
                 "intersection (see SOUNDNESS_AUDIT.md).")),
    "s_blocks": dict(
        time=50, message="Blocks split the query, not the obligation.",
        say=("A dense layer can make one harness large, so we split its output neurons into disjoint blocks of at "
             "most beta neurons. Every block keeps the full input assumption and the same format, and together the "
             "blocks cover every neuron. Because the universal quantifier distributes over the conjunction, "
             "verifying all blocks is exactly the layer obligation. Smaller blocks give smaller formulas and more "
             "solver calls. The block size bounds the outputs per query, not the fan-in."),
        transition="Now the experiments."),
    "s_setup": dict(
        time=40, message="26 regions, 16 centres, five small fully connected ReLU networks.",
        say=("We evaluated five fully connected ReLU networks on Iris, Seeds and MNIST: 26 local regions around 16 "
             "model and sample centres. ESBMC 7.11 with Z3 in bit-vector mode and full unwinding; CBC for the MILP "
             "problems; 300 seconds and 20 gibibytes per query; block size two in the main table. A 100-neuron "
             "MNIST network was run once and stays outside the 26."),
        transition="The first result answers RQ1."),
    "s_outcomes": dict(
        time=55, message="26/26 regions verified over the encoded input box.",
        say=("For all 26 regions, ESBMC discharged every block contract, every composition step and every output "
             "margin: ten Iris, three Seeds and thirteen MNIST regions. Formally, for every integer input of the "
             "first-layer box, the target logit beats every competitor. That box is built by quantizing the endpoints "
             "of the real region. What we have not yet shown is that it contains the deployed encoding of every real "
             "input; the endpoints are computed in float32. So 26 out of 26 is an encoded-domain result."),
        transition="RQ2: what do the blocks buy?",
        qualify="The paper's earlier 1/10 deployed-transfer result comes from a different campaign; it is in the backup only."),
    "s_blocksize": dict(
        time=55, message="Smaller blocks cut the largest hidden query: 68.5 s to 2.6 s, 610 to 190 MiB.",
        say=("On MNIST sample 3, reducing the block size from five to one lowered the largest hidden query from 68.5 "
             "to 2.6 seconds, and its sampled memory from 610 to 190 mebibytes. The 25- and 100-neuron networks show "
             "the same trend. These are the largest single queries, not total runtime: for MNIST 10 the whole "
             "pipeline went from 209 to 101 seconds while the calls grew from 14 to 22. Each point is one run, and "
             "the monolithic controls used longer limits, so we do not claim a controlled speed-up."),
        transition="RQ3: accuracy and memory."),
    "s_accuracy": dict(
        time=40, message="89.00–91.31 % C accuracy; 59.6–78.4 % is a nominal estimate.",
        say=("The generated C reached 89.00 to 91.31 percent full-test accuracy on the five networks. The selected "
             "widths would save 59.6 to 78.4 percent of the parameter bits if they were packed, but that is a "
             "nominal estimate: our C stores int64 parameters and computes in 128 bits. The memory on the previous "
             "slide is the verifier's, not the model's."),
        transition="How does this compare with other tools?"),
    "s_comparison": dict(
        time=50, message="Different properties, different budgets: positioning, not ranking.",
        say=("On four MNIST cases all three tools ran. PreQ-BMC verified its encoded C contracts, Quadapter verified "
             "preimage containment in about seven seconds, and CEG4N timed out on top-1 equivalence. These are "
             "different properties under different budgets, and the Keras and ONNX models were not checked tensor by "
             "tensor, so the table positions the tools; it does not rank them. In the cut ablation, disabling "
             "relational cuts kept all 26 results and the same formats, and cut validation took 82 percent of the "
             "ESBMC time."),
        transition="Let me state exactly what is and is not established."),
    "s_scope": dict(
        time=55, message="Established over the encoded box; real-input coverage is the open step.",
        say=("Established for all 26 regions: block contracts, composition and output margins over the encoded input "
             "box, all checked by ESBMC on generated C. Not yet established: that the box contains the deployed "
             "encoding of every real input of the region; scalability beyond small fully connected networks; and "
             "anything about the compiler, the binary or the hardware. So there is no end-to-end guarantee for a "
             "deployed system yet. We also trust ESBMC and Z3, the harness generator, the Python construction of the "
             "input box and the 128-bit range bound."),
        transition="To conclude."),
    "s_conclusion": dict(
        time=45, message="Feasible over the encoded domain; input coverage is the next step.",
        say=("Three findings. Bit-precise ESBMC checks of generated fixed-point C contracts were feasible for these "
             "networks, for all 26 regions over the encoded input box. Contracts give a region-level result only "
             "through composition and output margins. And smaller blocks cut the largest hidden query from 68.5 to "
             "2.6 seconds on MNIST 10. The main open step is input-encoding coverage; then relational cuts that pay "
             "off, larger networks and CNNs, and repeated timing runs."),
        transition="Thank you."),
    "s_questions": dict(
        time=10, message="Open the floor.", say="Thank you. I am happy to take questions.", transition=""),
}

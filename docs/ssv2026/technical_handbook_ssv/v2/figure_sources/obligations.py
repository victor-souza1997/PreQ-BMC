"""Additional plates, called by draw.py with its plotting context."""
def supplementary(ledger, plate, save, blue, orange, green, red, gray, purple):
    ledger('relurecord',[
        ('INSTANCE 3502','a = −1,536; proposed a′ = −347','Pilot 3652, L2/n3052/upper, step s1 on raw L1 code.',orange),
        ('CITED INTERVAL','−24 ≤ r ≤ 7','Both endpoints lie inside the signed 16-bit clamp.',gray),
        ('THREE GAPS','At −24: −8,328; at 0: 0; at 7: −8,323','Minimum d = −8,328 of a·ReLU(r) − a′·r.',blue),
        ('ASSERTION','For every admitted integer r, gap ≥ −8,328','The candidate slope alone would establish no inequality.',green)])
    ledger('outclosures',[
        ('RAW ROOT','Start with +D on target, −D on one rival','Back-substitute to obtain r_target − r_rival ≥ 1.',orange),
        ('TOP EDGE','r_rival ≤ 32,766 OR r_target ≤ 32,767','Prevents the pair from tying at the upper clamp.',blue),
        ('BOTTOM EDGE','r_target ≥ −32,767 OR r_rival ≥ −32,768','Prevents the pair from tying at the lower clamp.',blue),
        ('CLASSIFY','Repeat independently for all 42 rivals','All signed, clamped logit differences stay positive.',green)])
    ledger('toytrace',[
        ('BYTES','Choose (2, 0, 2), a member of the region','Encoded bytes are the identical three integer codes.',gray),
        ('POSITION 0','A: 128·2 − 128·0 = 256 → +1','B: −256 → −1; hidden pair (1,0).',blue),
        ('POSITION 1','A: 128·0 − 128·2 = −256 → −1','B: +256 → +1; hidden pair (0,1).',blue),
        ('OUTPUT','Target: 0/256 + 3 = 3','Rival: (256 + 256)/256 = 2. Actual margin = 1.',green)])
    ledger('theorem',[
        ('BASE','An arbitrary allowed byte vector enters the box','Encoder, ordered coordinates, inhabited region, same C source.',gray),
        ('STEP','Replace one signed term by its checked lower form','Every side condition refers to a previously established fact.',orange),
        ('INDUCTION','For every reachable state, each chain stays valid','Wide arithmetic and clamp rules must match the reference.',green),
        ('CLOSE','Every rival loses by at least one code','Conjoin 42 lemmas over the same universally quantified input.',green)])
    ledger('positioning',[
        ('CROWN / DeepPoly','Bounds for network-model properties','Basic forms operate on mathematical affine and activation layers.',blue),
        ('QNNVerifier','SMT-based checking of encoded QNN computations','Finite arithmetic and property depend on the selected encoding.',blue),
        ('CEG4N / Quadapter','Verification-guided quantization decisions','Equivalence refinement / layerwise certified format synthesis.',orange),
        ('SSV study','Fixed global format, generated C, integer certificates','Offline local claims plus an independent native board evaluation.',purple)])
    ledger('costs',[
        ('DIRECT','Validation 3652, compact int16, interval query','24 L0 outputs/12 free bytes: 186 s; 18 free bytes: memory out.',gray),
        ('BOX','Test 06267: 689 calls; 2,002 summed seconds','589/589 required blocks. Preliminary margin checks unsuccessful.',blue),
        ('CHAINS 06267','48,871 calls; 42,541 summed seconds','4.1 GiB peak aggregate RSS across jobs.',green),
        ('CHAINS 04083','50,851 calls; 73,714 summed seconds','8.4 GiB peak aggregate RSS across jobs.',green)])


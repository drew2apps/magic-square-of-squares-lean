# Written with Claude (an AI model). rev010_B: Corollary F on the 23 closed fibres with K_B != {1}; same checks as
# corF_check.py (own K_B, own 2-descent, L-value fallback, torsion bounds), plus a comparison of dim K_B.
import json, random, sys, glob
sys.path.insert(0, '.')
import corF_check as C
pari = C.pari
rng = random.Random(7)
rows = []
for f in glob.glob('../../../experiments/exceptional_locus/surface_w/congruent/cong/fibre_close_*.jsonl'):
    for l in open(f):
        x = json.loads(l)
        if x['closed'] and x['kB'] != 0: rows.append(x)
out = open('corF_kb_out.jsonl', 'w')
for x in rows:
    r, s = x['tau']
    K, a, b = C.KB(r, s)
    import math
    dimK = int(math.log2(len(K)))
    rec = {'tau': [r, s], 'KB_mine': K, 'dim_mine': dimK, 'dim_theirs': x['kB'], 'curves': []}
    for d in K:
        for sg in (1, -1):
            dd = sg*d
            e = (0, dd*b*b, -dd*a*a)
            E = pari.ellinit([0, dd*(a*a - b*b), 0, -dd*dd*a*a*b*b, 0])
            sd, msg = C.selmer_dim(e, rng)
            rk = [int(t) for t in pari.ellrank(E)[:3]]
            how = 'Sel2=2' if sd == 2 else None
            if how is None:
                N = int(pari.ellglobalred(E)[0])
                if N < 2*10**12:
                    ar = pari.ellanalyticrank(E)
                    if int(ar[0]) == 0: how = 'L(E,1)!=0'
            if how is None: how = 'ellrank only (Sel2 %s)' % sd
            if d == 1:
                tors = pari.elltors(pari.ellinit(E[:5], pari.nfinit(pari('t^2+1'))))[0] if sg == 1 else None
            else:
                tors = pari.elltors(E)[0]
            rec['curves'].append({'d': dd, 'how': how, 'ellrank': rk, 'tors': int(tors) if tors is not None else None})
    out.write(json.dumps(rec) + '\n'); out.flush(); print(json.dumps(rec), flush=True)

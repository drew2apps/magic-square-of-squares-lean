# Written with Claude (an AI model). Tier D.
# All ordered pairs (T, S), r_T, r_S <= R, passing the joint test, by a complete candidate generation:
#  * g = g' = 1  : T, S in T'                                   (h = core|ab_T| in K_A(T) iff T in T')
#  * g != 1      : g in K_B(S) \ {1}  and  core|ab_T| * g in K_A(T)   -> loop T, g in adm(T)\{1}, S in KBidx[g]
#  * g = 1, g'!=1: g' in K_B(T) \ {1} and core|ab_S| * g' in K_A(S)   -> loop S, g' in adm(S)\{1}, T in KBidx[g']
# adm(T) = { x subset of primes(ab_T) : synd_A(x) = synd_A(core|ab_T|) } (a coset of K_A(T), or empty).
# Every candidate is re-checked with jtest() (the definition); the generation is only a filter.
# Release 0.9.2 (R092): the joint enumeration of fibre pairs (Census A's first part). Supports the LEDGER row
# "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, time, json
sys.path.insert(0, '.')
from fibdata import load
from jtest import jtest, prod

def adm(F):
    """solutions x of XOR_{q in x} colA[q] = sigma (sigma = syndrome of core|ab|)."""
    unk = sorted(F.abP)
    piv = {}
    for j, q in enumerate(unk):
        v, comb = F.colA[q], 1 << j
        while v:
            hb = v.bit_length() - 1
            if hb in piv: pv, pc = piv[hb]; v ^= pv; comb ^= pc
            else: piv[hb] = (v, comb); break
    v, comb = F.sigma, 0
    while v:
        hb = v.bit_length() - 1
        if hb not in piv: return []
        pv, pc = piv[hb]; v ^= pv; comb ^= pc
    part = frozenset(unk[j] for j in range(len(unk)) if (comb >> j) & 1)
    return [part ^ k for k in F.KA]

def run(R, D=None):
    t0 = time.time()
    if D is None: D = load(R)
    keys = sorted(D)
    Tp = [k for k in keys if D[k].Tp]
    KBidx = {}
    for k in keys:
        for x in D[k].KB:
            if x: KBidx.setdefault(x, []).append(k)
    surv = {}
    ncand = 0
    for kt in Tp:                       # g = g' = 1
        for ks in Tp:
            c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks]); ncand += 1
            if c1 and c2 and not g and not g2: surv[(kt, ks)] = (g, h, g2, h2)
    for kt in keys:                     # g != 1
        for x in adm(D[kt]):
            if not x: continue
            for ks in KBidx.get(x, ()):
                c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks]); ncand += 1
                if c1 and c2 and g == x: surv[(kt, ks)] = (g, h, g2, h2)
    for ks in keys:                     # g = 1, g' != 1
        for x in adm(D[ks]):
            if not x: continue
            for kt in KBidx.get(x, ()):
                c1, c2, g, h, g2, h2 = jtest(D[kt], D[ks]); ncand += 1
                if c1 and c2 and g2 == x and not g: surv[(kt, ks)] = (g, h, g2, h2)
    return D, surv, ncand, time.time() - t0

if __name__ == '__main__':
    R = int(sys.argv[1])
    D, surv, ncand, dt = run(R)
    keys = sorted(D)
    print('R', R, 'fibres', len(keys), "T'", sum(D[k].Tp for k in keys), 'KB!=0', sum(len(D[k].KB) > 1 for k in keys),
          'candidates', ncand, 'survivors', len(surv), '%.0fs' % dt, flush=True)
    out = []
    for (kt, ks), (g, h, g2, h2) in sorted(surv.items()):
        out.append(dict(tau=kt, sigma=ks, g=prod(g), h=prod(h), g2=prod(g2), h2=prod(h2),
                        g_pr=sorted(g), g2_pr=sorted(g2), tauTp=D[kt].Tp, sigTp=D[ks].Tp))
    json.dump(out, open(sys.argv[2], 'w'))
    # by range and configuration
    for RR in [40, 64, 100, 150, 200, 300, 400, 500, 600, 700, 850, 1000]:
        if RR > R: break
        sub = [o for o in out if max(o['tau'][0], o['sigma'][0]) <= RR]
        cfg = {}
        for o in sub:
            c = ('g=1' if o['g'] == 1 else 'g!=1') + ',' + ("g'=1" if o['g2'] == 1 else "g'!=1")
            cfg[c] = cfg.get(c, 0) + 1
        nT = sum(1 for k in keys if k[0] <= RR); nTp = sum(1 for k in keys if k[0] <= RR and D[k].Tp)
        print('r,p <=', RR, 'fibres', nT, "T'", nTp, 'pairs', nT * nT, 'survivors', len(sub), cfg, flush=True)
    viol = [o for o in out if o['g'] != 1 and o['g2'] != 1]
    print('J counterexamples (g != 1 and g\' != 1):', len(viol))
    for o in viol[:30]: print('  ', o)

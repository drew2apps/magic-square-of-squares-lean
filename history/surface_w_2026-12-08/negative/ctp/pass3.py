# Written with Claude (an AI model). Tier D. Third pass: for the classes still undecided after pass2, compute the two
# 2-isogeny Selmer groups (selmer.py) Sel (alpha = x on E) and Sel' (alpha' on E' = E/<(0,0)>), the torsion images
# t = dim alpha(E_tors), t' = dim alpha'(E'_tors), and decide CONDITIONALLY on rank(E) = r (r = r2min when PARI's
# lower bound on some curve of the isogeny class equals r2min; for r2min = 1 without a point this is the parity
# conjecture, i.e. finiteness of Sha[2^infinity]).  rank = dim Im alpha + dim Im alpha' - 2 (Silverman-Tate III.6).
# If every feasible (i, i') = (dim Im alpha, dim Im alpha') has i = dim Sel: Im alpha = Sel contains d -> 'i?'.
# If every feasible pair has i = t: Im alpha = torsion image, d not in it -> 'ii?'. Else 'amb'.
# Also records whether each residual d lies in Sel (it must) and in the image of the second descent? (not done).
import sys, json
sys.path.insert(0, '.'); sys.dont_write_bytecode = True
from ctplib import params, curve, pari, oddset
from selmer import selmer

def span(gs):
    out = {frozenset()}
    for g in gs: out |= {h ^ g for h in out}
    return out

def cls_of(n): return oddset(n) | ({-1} if n < 0 else frozenset())

def tors_image(co, a, b):
    E = pari.ellinit(co); T = pari.elltors(E)
    gs = []
    for Q in T[2]:
        for k in range(1, int(pari.ellorder(E, Q)) + 1):
            R = pari.ellmul(E, Q, k)
            if len(R) == 1: continue
            x = pari(R[0])
            gs.append(cls_of(b) if x == 0 else cls_of(int(pari.numerator(x)) * int(pari.denominator(x))))
    return span(gs)

def ab_of(P, which):
    A, B, C = P['A'], P['B'], P['C']
    return (A*A + C*C, A*A*C*C) if which == 'A' else (A*A - B*B, -A*A*B*B)

if __name__ == '__main__':
    cls = json.load(open(sys.argv[1])); cnt = {}
    for key, ent in cls.items():
        r, s = map(int, key.split(','))
        for which, v in ent.items():
            if not any(x['case'] == '?' for x in v['res']):
                for x in v['res']: cnt[(which, x['case'])] = cnt.get((which, x['case']), 0) + 1
                continue
            P = params(r, s); a, b = ab_of(P, which)
            sd, sb, gens = selmer(a, b); sd2, sb2, _ = selmer(-2*a, a*a - 4*b)
            Sel = span([frozenset(q for q in g if q != -1) | ({-1} if -1 in g else frozenset()) for g in sb])
            It = tors_image([0, a, 0, b, 0], a, b); It2 = tors_image([0, -2*a, 0, a*a - 4*b, 0], -2*a, a*a - 4*b)
            t = len(It).bit_length() - 1; t2 = len(It2).bit_length() - 1
            iso = v.get('iso', [])
            r2min = v.get('r2min', v['r2'])
            rcond = r2min if (iso and max(x[0] for x in iso) >= r2min) or v['r1'] >= r2min else None
            feas = []
            if rcond is not None:
                feas = [(i, rcond + 2 - i) for i in range(t, sd + 1) if t2 <= rcond + 2 - i <= sd2]
            v['sel'] = dict(s=sd, s2=sd2, t=t, t2=t2, rcond=rcond, feas=feas)
            for x in v['res']:
                c = frozenset(x['primes'])
                x['inSel'] = (c in Sel) or ((c | {-1}) in Sel)
                if x['case'] == '?':
                    if not feas: x['case'] = 'amb'
                    elif all(i == sd for i, _ in feas): x['case'] = 'i?'
                    elif all(i == t for i, _ in feas): x['case'] = 'ii?'
                    else: x['case'] = 'amb'
                cnt[(which, x['case'])] = cnt.get((which, x['case']), 0) + 1
            print(key, which, 'Sel', sd, "Sel'", sd2, 't', t, "t'", t2, 'r?', rcond, 'feas', feas,
                  [(x['d'], x['case'], x['inSel']) for x in v['res']], flush=True)
    print('COUNTS', sorted(cnt.items()))
    json.dump(cls, open(sys.argv[2], 'w'))

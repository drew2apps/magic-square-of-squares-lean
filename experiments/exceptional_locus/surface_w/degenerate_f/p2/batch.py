# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Batch of informative points with X in Q(i) near chosen 2-adic classes; compare with Lemma P2-5 (sup formula) and NA-3.
# Written with Claude (an AI model), agent p2proof, 23 Dec 2026. Tier D.
import sys, json, math
sys.path.insert(0, ".")
from fractions import Fraction as Fr
import probe_qi as P
import cypari2
pari = P.pari
fibres = [tuple(map(int, t.split("+"))) for t in sys.argv[1].split(",")] if len(sys.argv) > 1 else [(2,1)]
X0s = [P.GI(3,2), P.GI(1,2), P.GI(-5,4), P.GI(-1,8), P.GI(7,8), P.GI(-1,16)]
sel = sys.argv[1] if len(sys.argv) > 1 else 'all'
for (r, s) in fibres:
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    for X0 in X0s:
        m = P.GI(-2*a*b)*(X0 + 2)/X0
        X, w = P.point(r, s, m)
        pr = P.predict(r, s, X)
        try:
            o = P.run(r, s, m)
        except Exception as ex:
            print(json.dumps(dict(r=r, s=s, X0=repr(X0), err=repr(ex))), flush=True); continue
        c2 = {c: o['ident'][c]['coeff'].get(2) for c in ('1', 'i')}
        v3 = int(pari.valuation(s1*s2, 3))
        c3 = {c: o['ident'][c]['coeff'].get(3) for c in ('1', 'i')}
        ok2 = (c2['1'] is not None and abs(Fr(c2['1'])) == Fr(pr['pred_abs_g2'])) and c2['i'] == '0'
        ok3 = (c3['1'] is not None and abs(Fr(c3['1'])) <= 2*v3) and c3['i'] == '0'
        print(json.dumps(dict(r=r, s=s, X0=repr(X0), X=o['X'], n=o['n'], psi=o['psi'], rem=o['rem'], ident={c: o['ident'][c]['raw'] for c in o['ident']},
              resid={c: o['ident'][c]['resid'] for c in o['ident']}, primes=o['primes'], pred=pr, g2=c2, g3=c3, v3=v3, ok2=ok2, ok3=ok3)), flush=True)

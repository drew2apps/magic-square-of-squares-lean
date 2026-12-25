# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Other sheet: the conic point (X, -w) (eta -> -eta = tau1 image); Lemma P2-5 predicts the opposite sign of g_2^(1).
# Written with Claude (an AI model), agent p2proof, 23 Dec 2026. Tier D.
import sys, json
sys.path.insert(0, ".")
import probe_qi as P
for (r, s) in [(2,1),(4,1),(3,2)]:
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    for X0 in (P.GI(3,2), P.GI(1,2)):
        m = P.GI(-2*a*b)*(X0 + 2)/X0
        X, w = P.point(r, s, m)
        m2 = (P.GI(0) - w - 2*a*b)/X
        X2, w2 = P.point(r, s, m2)
        assert (X2 - X).p == 0 and (X2 - X).q == 0 and (w2 + w).p == 0 and (w2 + w).q == 0
        o = P.run(r, s, m2)
        print(json.dumps(dict(r=r, s=s, X0=repr(X0), sheet='-w', pred=P.predict(r, s, X), g2={c: o['ident'][c]['coeff'].get(2) for c in o['ident']},
                              g3={c: o['ident'][c]['coeff'].get(3) for c in o['ident']}, psi=o['psi'], ident={c: o['ident'][c]['raw'] for c in o['ident']})), flush=True)

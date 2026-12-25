# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# One more fibre with larger v: 16+i (v = 7), X0 = 3+2i (predicted 12 = 2v-2) and -1+8i (d = 3, predicted 6).
# Written with Claude (an AI model), agent p2proof, 23 Dec 2026. Tier D.
import sys, json
sys.path.insert(0, ".")
import probe_qi as P
for (r, s) in [(16, 1)]:
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    for X0 in (P.GI(3,2), P.GI(-1,8)):
        m = P.GI(-2*a*b)*(X0 + 2)/X0
        X, w = P.point(r, s, m)
        o = P.run(r, s, m)
        print(json.dumps(dict(r=r, s=s, X0=repr(X0), pred=P.predict(r, s, X), g2={c: o['ident'][c]['coeff'].get(2) for c in o['ident']},
              ident={c: o['ident'][c]['raw'] for c in o['ident']}, primes=o['primes'], psi=o['psi'])), flush=True)

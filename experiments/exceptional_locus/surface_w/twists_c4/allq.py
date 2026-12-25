# Written with Claude (an AI model), agent C4K. Independent check that the local terms of Cassels' formula vanish at
# every prime q not dividing 2k other than those used (all q < 3000 and all q dividing the conic data), on a few fibres.
import sys; sys.path.insert(0, '.')
from ct import *
for k in [17, 977, 67609]:
    pk = sorted(factorint(k)); n = 0
    for (r, s, s1, s2) in fibres(k, 2, 9, 2):
        m = s1*s2*k; e = (0, m, -m); A = (1, k, k); B = (k, k, 1)
        Rp = conic_point(1, -k, m)
        qs = set(q for q in range(3, 3000) if pari.isprime(q) and k % q and pari.kronecker(k, q) == -1)
        for z in Rp + [s1, s2, m]:
            if z: qs |= set(q for q in factorint(abs(z)) if q > 2 and k % q)
        v, det = CT_pair(e, A, B, sorted(qs), (0, 1, 2))
        nontriv = [q for q, t in det.items() if t != 1]
        print(k, (r, s), 'primes tested', len(qs), 'nontrivial local terms at q not dividing k:', nontriv, flush=True)
        n += 1
        if n >= 3: break

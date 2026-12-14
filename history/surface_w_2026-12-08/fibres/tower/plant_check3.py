# Written with Claude (an AI model). Over-rejection test on 3- and 4-form subsystems of F_tau: find rational points
# with t1 t2 != 0, |t| <= B, and check their classes lie in the computed fake Selmer set of the subsystem.
import sys, itertools
from math import gcd, isqrt
sys.path.insert(0, '.')
import fibre_selmer as F
B = int(sys.argv[1]); found = 0; miss = 0
SUBS = [[0, 1, 4], [2, 3, 4], [0, 2, 4], [0, 1, 2, 3], [0, 1, 2], [0, 2, 3]]
for r in range(2, 14):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2, fs = F.forms(r, s)
        sq = {}
        for t1 in range(1, B+1):
            for t2 in range(-B, B+1):
                if t2 == 0 or gcd(t1, t2) != 1: continue
                ok = []
                for (A, Bc, C, D) in fs:
                    X = A*t1 + Bc*t2; Y = C*t1 + D*t2; N = X*X + Y*Y; w = isqrt(N)
                    ok.append(F.sqfree(w + X) if w*w == N else None)
                for sub in SUBS:
                    if all(ok[i] is not None for i in sub): sq.setdefault(tuple(sub), set()).add(tuple(ok[i] for i in sub))
        if not sq: continue
        bad = F.bad_primes(fs); primes = [q for q in bad if q <= 5000] + [q for q in range(5, 200, 4) if all(q % k for k in range(2, int(q**.5)+1)) and q not in bad]
        L = F.candidates(fs, s1, s2)
        for sub, cls in sq.items():
            sf = [fs[i] for i in sub]
            c = [tuple(x) for x in itertools.product(*[L[i] for i in sub])]
            for p in primes:
                img, u, nd = F.local_image(sf, p)
                if u: continue
                c = [t for t in c if tuple(F.cls_of(d, p) for d in t) in img]
            m = [x for x in cls if x not in set(c)]
            found += len(cls); miss += len(m)
            print((r, s), sub, 'classes of points', sorted(cls)[:6], 'all in Sel:', not m, '|Sel|', len(c), flush=True)
print('classes from points:', found, 'missing from Sel:', miss)

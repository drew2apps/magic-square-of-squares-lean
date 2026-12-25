# Written with Claude (an AI model), agent C4K. Check Theorem C4 on fibres: (i) Cassels' formula (general code, local terms
# at p | k and q in {3,5,7}) equals prod_{p|k} (2/p)_4 on EVERY fibre (any root number, any Selmer); (ii) the explicit
# local term at p equals (2/p)_4 (s2/p)(R0/p) and (s2/k) = (R0/k) = 1; (iii) on minimal-Selmer fibres PARI's ellrank
# (with its Cassels-Tate step) gives upper bound 0 exactly when the product is -1.
import sys, time; sys.path.insert(0, '.')
from ct import *
from collections import Counter
k = int(sys.argv[1]); R0_, R = int(sys.argv[2]), int(sys.argv[3]); step = int(sys.argv[4]); tmax = float(sys.argv[5])
pk = sorted(factorint(k)); assert all(p % 8 == 1 for p in pk) and all(e == 1 for e in factorint(k).values())
q4 = 1
for p in pk: q4 *= 1 if pow(2, (p-1)//4, p) == 1 else -1
small = [q for q in (3, 5, 7) if k % q and pari.kronecker(k, q) == -1]
C = Counter(); t0 = time.time(); bad = []
for (r, s, s1, s2) in fibres(k, R0_, R, step):
    if time.time() - t0 > tmax: break
    m = s1*s2*k; e = (0, m, -m); A = (1, k, k); B = (k, k, 1)
    sm = [q for q in small if m % q]
    v, det = CT_pair(e, A, B, pk + sm, (0, 1, 2))
    # explicit local terms: conic point R on z1^2 - k z3^2 + m z0^2 = 0
    Rp = conic_point(1, -k, m)            # (z0, z1, z3)
    expl = 1; chk = True
    for p in pk:
        t = (1 if pow(2, (p-1)//4, p) == 1 else -1) * int(pari.kronecker(s2, p)) * int(pari.kronecker(Rp[0], p))
        chk &= (t == det.get(p)); expl *= t
    j1 = int(pari.kronecker(s2, k)); j2 = int(pari.kronecker(Rp[0], k))
    n = core(m); E = pari.ellinit([0, 0, 0, -n*n, 0]); w = int(pari.ellrootno(E)); se = len(pari.ell2cover(E)) - 2
    key = ['CT=prod' if v == q4 else 'CT!=prod', 'loc-ok' if chk else 'loc-BAD', 'jac-ok' if j1 == j2 == 1 else 'jac-BAD',
           'small' + str(sorted(d for d in det if d in (3, 5, 7) and det[d] != 1))]
    if se == 2:
        rk = pari.ellrank(E, 1); key.append(f'minSel w={w} ellrank={[int(rk[0]), int(rk[1])]}')
    C[tuple(key)] += 1
    if v != q4 or not chk: bad.append((r, s, v, det))
print('k', k, 'primes', pk, 'prod (2/p)_4 =', q4, 'r in', [R0_, R], 'step', step, 'fibres', sum(C.values()), 'time', round(time.time()-t0))
for kk, vv in sorted(C.items()): print('   ', vv, kk)
print('   counterexamples:', bad[:5], flush=True)

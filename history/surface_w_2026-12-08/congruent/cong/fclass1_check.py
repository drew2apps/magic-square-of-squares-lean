# Written with Claude (an AI model). Tier D. push3_cong: sanity check of Theorem T for d = 1 in fibre form.
# On F_tau (tau fixed), f = kappa(Z3 Z4) = 1 at a non-degenerate sigma needs F_tau^{(1)} or F_tau^{(-1)} of positive
# rank (F_tau: y^2 = x(x - b^2)(x + a^2), a, b of tau), when the Q(i)-torsion has order 8.
# Search sigma = p + iq, 0 < q < p <= P, gcd 1 (non-degenerate: t1 t2 != 0), for Z3 Z4 = (t1 tau^2)^2 - (t2 ctau^2)^2
# a square in Q(i) (N square and class 1). Expect none on fibres with both ranks 0.
import math, json, cypari2, numpy as np
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
nf = pari.nfinit('t^2+1')
def core(n): return int(pari.core(abs(n)))
P = 200
res = []
for r in range(2, 41):
    for s in range(1, r):
        if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
        rk = []
        for G in (1, -1):
            E = pari.ellinit([0, G*(a*a - b*b), 0, -a*a*b*b, 0]); rk.append(int(pari.ellrank(E)[1]))
        tors = int(pari.elltors(pari.ellinit([0, (a*a - b*b), 0, -a*a*b*b, 0], nf))[0])
        # tau^2 = s1 + i s2 ; ctau^2 = s1 - i s2
        hits = 0
        for p in range(2, P + 1):
            for q in range(1, p):
                if math.gcd(p, q) != 1: continue
                t1, t2 = p*p - q*q, 2*p*q
                A = (t1*s1, t1*s2); B = (t2*s1, -t2*s2)
                X = A[0]*A[0] - A[1]*A[1] - (B[0]*B[0] - B[1]*B[1]); Y = 2*A[0]*A[1] - 2*B[0]*B[1]
                w2 = X*X + Y*Y; w = math.isqrt(w2)
                if w*w != w2: continue
                c = core(2*(w + X)) if w + X else core(w)
                if c == 1: hits += 1
        res.append(((r, s), rk, tors, hits))
dead = [x for x in res if x[1] == [0, 0] and x[2] == 8]
alive = [x for x in res if not (x[1] == [0, 0] and x[2] == 8)]
print('fibres r <= 40:', len(res), ' F^(+-1) both rank 0 with torsion 8:', len(dead), ' sigma found with f = 1 on them:', sum(x[3] for x in dead))
print('other fibres:', len(alive), ' fibres with some non-degenerate sigma (p <= %d) having f = 1:' % P, sum(1 for x in alive if x[3]), ' total such sigma', sum(x[3] for x in alive))
print('torsion orders seen:', sorted(set(x[2] for x in res)))
print('examples alive with hits:', [x for x in alive if x[3]][:8])
json.dump(res, open('fclass1_check.json', 'w'))

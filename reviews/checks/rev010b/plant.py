# Written with Claude (an AI model). rev010_B: positive control for mydesc.local_image on twisted fibres:
# rational points of 2-form subsystems {Z_i, Z_j} (genus 1) found by search; their global classes must lie in the
# computed local images at every prime used. Independent of the authors' code.
import sys, math, json, itertools
sys.path.insert(0, '.')
import mydesc
def isq(n):
    if n < 0: return False
    r = math.isqrt(n); return r*r == n
def core(n):
    f = mydesc.pari.factor(n); c = 1
    for p, e in zip(f[0], f[1]):
        if int(e) % 2: c *= int(p)
    return c
def gclass(X, Y):
    w = math.isqrt(X*X + Y*Y)
    a, b = w + X, w - X
    if a == 0: return core(abs(X))      # z = X real negative
    return core(2*a)
fibres = [(5233, None, (2, 1)), (5233, None, (4, 1)), (1513, (-27, 28), (2, 1)), (1513, (-27, 28), (5, 2)),
          (2753, None, (3, 2)), (3761, None, (2, 1))]
tot = 0; bad = 0
for k, pi, (r, s) in fibres:
    if pi is None:
        q = mydesc.pari.qfbsolve(mydesc.pari.Qfb(1, 0, 1), k); pi = (int(q[0]), int(q[1]))
    p0, q0 = pi; assert p0*p0 + q0*q0 == k
    tr, ti = r*r - s*s, 2*r*s
    s1, s2 = p0*tr - q0*ti, p0*ti + q0*tr
    forms = mydesc.fibre_forms(s1, s2, p0, q0)
    for (i, j) in itertools.combinations(range(5), 2):
        sub = [forms[i], forms[j]]
        pts = []
        for t1 in range(-300, 301):
            for t2 in range(1, 301):
                if math.gcd(t1, t2) != 1: continue
                vals = [mydesc.form_val(F, t1, t2) for F in sub]
                if all(isq(X*X + Y*Y) and X*X + Y*Y > 0 for X, Y in vals):
                    pts.append((t1, t2, tuple(gclass(X, Y) for X, Y in vals)))
        if not pts: continue
        primes = sorted(set([2] + mydesc.primes_of(mydesc.det(sub[0])) + mydesc.primes_of(mydesc.det(sub[1])) +
                            [int(p) for p in mydesc.pari.primes(30)]))
        primes = [l for l in primes if l < 3000]
        for l in primes:
            im, u = mydesc.local_image(l, sub)
            for t1, t2, cl in pts[:20]:
                tot += 1
                if tuple(mydesc.rclass(d, l) for d in cl) not in im:
                    bad += 1; print('MISSING', k, (r, s), (i, j), (t1, t2), cl, l, im)
        print(k, (r, s), 'pair', (i+1, j+1), 'points', len(pts), 'e.g.', pts[:2], flush=True)
print('total checks', tot, 'missing', bad)

# Written with Claude (an AI model). rev_lawq: own PARI test of C4_d in the shape the chain needs.
# Fibre (s1, s2) of W_k; d odd squarefree, (d/p) = 1 for p | k, every odd q | d has (k/q) = 1; d chosen to SHARE
# primes with s1 s2 in part of the cases (the chain's d = f_tau has primes dividing the other fibre's t1 t2).
# E = y^2 = x^3 - m^2 x, m = d s1 s2 k.  Prediction (C4_d): <A, B> = prod_{p|k} (2d/p)_4 =: eps.
# Tests: (1) on minimal Selmer (dim Sel2 = 4 incl. torsion), PARI's ellrank upper bound is 0 iff eps = -1;
# (2) eps = -1: A, B, AB never in delta(points found + torsion) (falsifier); eps = +1: how often A is (power).
import sys, math, random, json
import cypari2
from sympy import factorint, primerange, isprime
sys.path.insert(0, '<workspace>/conductor/next/rev_lawq')
from rlib import gauss_pi, prim, quart, leg, core, gmul
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
seed = int(sys.argv[1]); NT = int(sys.argv[2]); out = sys.argv[3]
random.seed(seed)
KS = [17, 41, 97, 73, 89, 113, 1241, 697, 1513, 977]
SMALLQ = [q for q in primerange(3, 400)]
def kummer(m, x):
    # classes (x, x - m, x + m) mod squares as squarefree signed integers (x rational)
    xs = [x, x - m, x + m]
    res = []
    for v in xs:
        v = pari(v)
        num = int(pari.numerator(v)); den = int(pari.denominator(v))
        res.append(core(num*den))
    return tuple(res)
def clsmul(a, b): return tuple(core(x*y) for x, y in zip(a, b))
fo = open(out, 'w'); stats = {}
for it in range(NT):
    k = random.choice(KS); P = sorted(factorint(k)); pi = gauss_pi(k)
    while True:
        r = random.randint(2, 40); s = random.randint(-r, r)
        if math.gcd(r, s) == 1 and (r - s) % 2: break
    T = prim(gmul(pi, gmul((r, s), (r, s)))); s1, s2 = T
    # d: product of 0..3 primes q with (k/q) = 1, (q/p) arbitrary but (d/p) = 1 overall; optionally from s1 s2
    pool = [q for q in SMALLQ if all(leg(k, q) == 1 for _ in [0]) and k % q]
    shp = [q for q in factorint(abs(s1*s2)) if q > 2]
    for _ in range(200):
        nq = random.randint(0, 3); qs = set()
        if shp and random.random() < 0.5: qs.add(random.choice(shp))
        while len(qs) < nq: qs.add(random.choice(pool))
        d = 1
        for q in qs: d *= q
        if all(leg(d, p) == 1 for p in P): break
    else:
        continue
    eps = 1
    for p in P: eps *= quart(2*d, p)
    m = d*s1*s2*k
    mm = core(m)
    E = pari.ellinit([0, 0, 0, -mm*mm, 0])
    try:
        rk = pari.ellrank(E)
    except Exception as ex:
        continue
    lo, hi, sh, pts = int(rk[0]), int(rk[1]), int(rk[2]), rk[3]
    # dim Sel2 (incl torsion) via ell2cover count
    nsel = None
    A = (1, core(k), core(k)); B = (core(k), core(k), 1); C = clsmul(A, B)
    imgs = {(1, 1, 1)}
    tors = [kummer(mm, 0), kummer(mm, mm), kummer(mm, -mm)]
    # torsion classes computed by limits: use explicit formulas
    tors = [(-1, core(-mm), core(mm)), (core(mm), 2, core(2*mm)), (core(-mm), core(-2*mm), 2)]
    gens = tors + [kummer(mm, pt[0]) for pt in pts]
    span = {(1, 1, 1)}
    for g in gens:
        span |= {clsmul(x, g) for x in span}
    hitA = A in span; hitAny = A in span or B in span or C in span
    rec = {'k': k, 'tau': (r, s), 'T': T, 'd': d, 'shared': any((s1*s2) % q == 0 for q in factorint(d)),
           'eps': eps, 'rank': [lo, hi, sh], 'npts': len(pts), 'ncov': nsel, 'A_in_img': hitA, 'K_hit': hitAny}
    fo.write(json.dumps(rec) + '\n'); fo.flush()
    key = (eps, 'pts' if len(pts) else 'nopts')
    stats.setdefault(key, [0, 0, 0]); stats[key][0] += 1; stats[key][1] += hitAny; stats[key][2] += (sh >= 2)
print('seed', seed, 'stats (eps, points?) -> [n, n with A/B/AB in image, n with PARI s >= 2]:', stats)

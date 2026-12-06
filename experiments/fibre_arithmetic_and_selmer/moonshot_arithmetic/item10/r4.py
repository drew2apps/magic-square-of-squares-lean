# Written by an AI model (ms), not read by a person.
# Round 4: (1) Gaussian class test on census rows; (3) is the partner map an automorphism of V (B-model forms)?
# (4) the six open on-locus rows: Gaussian square roots (Pythagorean parameters), X_exc twist, TSV details.
import math
from sympy import symbols, factor, cancel, together, Poly, sqrt as ssqrt, gcd as sgcd
from sympy import factorint
# ---- (3) partner map on the five forms
x, t = symbols('x t')
F = {'0': x**2 + t**2, '8': 1 + x**2*t**2, 'L': (x+1)**2*(t-1)**2 + (x-1)**2*(t+1)**2,
     'U': (x-1)**2*(t-1)**2 + (x+1)**2*(t+1)**2, '4': 2*(x**2+1)*(t**2+1)}
xp, tp = (x+1)/(x-1), (t+1)/(t-1)
print("(3) partner map x -> (x+1)/(x-1), t -> (t+1)/(t-1): F_j(x',t') (x-1)^2 (t-1)^2 =")
for j, f in F.items():
    g = factor(cancel(f.subs({x: xp, t: tp}, simultaneous=True) * (x-1)**2 * (t-1)**2))
    match = [k for k, h in F.items() if cancel(g / h).is_number]
    print("   F%s ->" % j, g, "  = const * F%s" % match if match else "")
# ---- Gaussian helpers
def gauss_sqrt_class(m, n):
    """return (eps, s, w) with m + i n = unit * (1+i)^eps * (s + i w)^2, or None"""
    S = m*m + n*n
    k = math.isqrt(S)
    if k*k == S: eps = 0
    else:
        k2 = math.isqrt(S // 2)
        if S % 2 == 0 and 2*k2*k2 == S: eps = 1
        else: return None
    # search s, w with |s+iw|^2 = sqrt(S/2^eps)
    N = math.isqrt(S // (2**eps))
    for s in range(0, math.isqrt(N) + 1):
        w2 = N - s*s; w = math.isqrt(w2)
        if w*w != w2: continue
        for (a, b) in ((s, w), (w, s)):
            z = complex(a, b)**2 * (complex(1, 1)**eps)
            for u in (1, -1, 1j, -1j):
                zz = z*u
                if round(zz.real) == m and round(zz.imag) == n: return (eps, a, b)
    return 'notfound'
# ---- (1) test on census-extended rows
rows = [l.rstrip('\n').split('\t') for l in open(__import__('pathlib').Path(__file__).resolve().parents[4] / 'experiments' / 'census_extended' / 'extended_table' / 'CENSUS_EXTENDED.tsv') if l[0].isdigit()]
bad = 0
for r in rows:
    m, n, typ = int(r[0]), int(r[1]), r[2]
    g = gauss_sqrt_class(m, n)
    triv = g is not None and g != 'notfound'
    if triv != (typ in ('square', 'twice')): bad += 1
    if g == 'notfound': bad += 1
print("(1) extended census rows:", len(rows), " Gaussian class trivial <=> type square/twice: mismatches", bad)
# ---- (4) the six open rows
OPEN = [(11165, 7548), (12201, 7360), (12204, 9853), (13348, 3795), (13899, 1180), (12703, 2767)]
for m, n in OPEN:
    eps, s, w = gauss_sqrt_class(m, n)
    r = [row for row in rows if int(row[0]) == m and int(row[1]) == n][0]
    print("(4) (%d,%d) type %s: m+in = unit*(1+i)^%d*(%d+%di)^2, S = %s, delta = %d; detail: %s | remains: %s"
          % (m, n, r[2], eps, s, w, factorint(m*m+n*n), 2**eps, r[5][:90], r[9][:120]))

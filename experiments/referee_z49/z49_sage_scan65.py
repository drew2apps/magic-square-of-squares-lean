import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
# Written by an AI model (z49), not read by a person.
# (6,5): point counts of C+: y^2 = (x+2) Dt6(x) mod p, to choose a prime for an independent Chabauty check.
import sys; sys.path.insert(0, str(_I16A_HERE))
from sagestub import *
R = PolynomialRing(QQ, 'x'); x = R.gen()
Dt6 = x**12 + x**11 - 12*x**10 - 11*x**9 + 54*x**8 + 44*x**7 - 112*x**6 - 77*x**5 + 105*x**4 + 55*x**3 - 36*x**2 - 10*x + 5
f = (x + 2) * Dt6
print("# Written by an AI model (z49), not read by a person.")
print("f =", f, "; disc:", factor(f.discriminant()))
assert (f - (x+2)**2) % (x**2 + x - 1) == 0
for p in primes(3, 400):
    if f.discriminant() % p == 0: continue
    F = GF(p); fp = f.change_ring(F)
    pts = []
    for a in F:
        v = fp(a)
        if v == 0: pts.append((int(a), 0))
        elif v.is_square():
            s = v.sqrt(); pts += [(int(a), int(s)), (int(a), int(-s))]
    known = set([(2 % p, 6 % p), (2 % p, (-6) % p), ((-2) % p, 0)])
    extra = [q for q in pts if q not in known]
    print(p, "p mod 5 =", p % 5, "#C(F_p) =", len(pts) + 1, "extra affine points:", extra if len(extra) <= 6 else len(extra))

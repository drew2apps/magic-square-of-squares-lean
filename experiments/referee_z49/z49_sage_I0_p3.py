import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
# Written by an AI model (z49), not read by a person.
# Test of X7's pair integration (integral2, used for the base integral I0 of the disk (0,1) at p = 3) against Sage's
# Coleman integration: I0 = int_oo^{(0, sqrt 10)} x^i dx/2y on y^2 = (x+2) Dt6(x), sqrt 10 = 1 mod 3.
import sys, time; sys.path.insert(0, str(_I16A_HERE))
from sagestub import *
R = PolynomialRing(QQ, 'x'); x = R.gen()
Dt6 = x**12 + x**11 - 12*x**10 - 11*x**9 + 54*x**8 + 44*x**7 - 112*x**6 - 77*x**5 + 105*x**4 + 55*x**3 - 36*x**2 - 10*x + 5
f = (x + 2) * Dt6
g = 6
p = Integer(3); K = Qp(p, 60)
H = HyperellipticCurve(f).change_ring(K)
print("# Written by an AI model (z49), not read by a person.")
t0 = time.time()
s10 = K(10).sqrt()
if Integer(s10.lift()) % 3 != 1: s10 = -s10
Q0 = H(K(0), s10); Q0i = H(K(0), -s10); Inf = H(0, 1, 0)
I_a = H.coleman_integrals_on_basis(Inf, Q0)
print("time %.1fs" % (time.time() - t0))
I_b = H.coleman_integrals_on_basis(Q0i, Q0)
print("Sage I0 = int_oo^Q0 (i = 0..5):", [I_a[i] for i in range(g)])
print("check (1/2) int_{iota Q0}^{Q0} - I0: valuations", [(I_b[i] / 2 - I_a[i]).valuation() for i in range(g)])
print("Z49SAGE I0", [str(I_a[i].lift()) + "|" + str(I_a[i].precision_absolute()) for i in range(g)])
print("time %.1fs" % (time.time() - t0))
print("# end")

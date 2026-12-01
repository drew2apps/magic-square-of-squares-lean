#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

check_counter.py -- referee g3check: the counterexample to "only if" of the node criterion, and Lemma 2.8 (iv),(v),
recomputed with own code.  Method (different from proofs_check.py): the tensor on the xi-plane is rewritten in
(z,h) by the inverse Jacobian of xi -> (z,h) = (xi1^2, xi2/xi1) [resp. (z',h') = (xi2^2, xi1/xi2)], with
dxi expressed through dz, dh, and then xi is eliminated; no square roots.
Run: python3 -I check_counter.py ; last line "# matches"/"# DIFFERS".
"""
import itertools, random
import sympy as sp
OK = True
print("Written by an AI model, not read by a person.  Output of check_counter.py (referee g3check, round 17).")
def chk(label, cond):
    global OK
    OK &= bool(cond)
    print(("[ok]   " if cond else "[FAIL] ") + label)
x1, x2, d1, d2, z, h, dz, dh = sp.symbols('xi1 xi2 dxi1 dxi2 z h dz dh')

def chart(tau, which):
    """tau: polynomial in xi1, xi2, dxi1, dxi2, invariant under xi -> -xi.  Returns {l: coefficient of
    dz^(m-l) dh^l as a rational function of (z,h)} in chart 1 (z=xi1^2,h=xi2/xi1) or 2 (z=xi2^2,h=xi1/xi2)."""
    if which == 1:   # xi1 = zeta, xi2 = zeta h ; dxi1 = dz/(2 zeta), dxi2 = h dz/(2 zeta) + zeta dh
        zeta = x1
        sub = {d1: dz/(2*zeta), d2: h*dz/(2*zeta) + zeta*dh, x2: zeta*h}
    else:
        zeta = x2
        sub = {d2: dz/(2*zeta), d1: h*dz/(2*zeta) + zeta*dh, x1: zeta*h}
    t = sp.expand(tau.subs(sub, simultaneous=True))
    P = sp.Poly(t, dz, dh)
    out = {}
    for (i, l), cf in P.terms():
        cf = sp.cancel(cf)
        n, d = sp.fraction(cf)
        # invariance: only even powers of zeta remain
        pn, pd = sp.Poly(n, zeta), sp.Poly(d, zeta)
        assert all(mn[0] % 2 == 0 for mn in pn.monoms()) and all(mn[0] % 2 == 0 for mn in pd.monoms()), "not invariant"
        cf = sp.cancel(sum(c_*z**(mn[0]//2) for mn, c_ in pn.terms())/sum(c_*z**(mn[0]//2) for mn, c_ in pd.terms()))
        out[l] = cf
    return out

def pole_order(co):
    worst = 0
    for cf in co.values():
        n, d = sp.fraction(sp.cancel(cf))
        lo = lambda q: min(mn[0] for mn in sp.Poly(q, z).monoms())
        worst = max(worst, lo(d) - lo(n))
    return worst

def nu_R(tau, m):
    P = sp.Poly(tau, d1, d2)
    lam = sp.symbols('lam')
    nu = min(min(mn[0] for mn in sp.Poly(cf.subs({x1: lam*x1, x2: lam*x2}), lam).monoms()) for _, cf in P.terms())
    R = 0
    for (i, j), cf in P.terms():
        lead = sp.Poly(cf.subs({x1: lam*x1, x2: lam*x2}), lam).coeff_monomial(lam**nu)
        R += lead*x1**i*x2**j
    return nu, sp.expand(R)

ce = (x1*d2 - x2*d1)*d1**2
c1, c2 = chart(ce, 1), chart(ce, 2)
print("       counterexample, chart 1:", c1, "; chart 2:", c2)
chk("counterexample (xi1 dxi2 - xi2 dxi1) dxi1^2: nu = 1 < m = 3, radial contraction 0", nu_R(ce, 3) == (1, 0))
chk("chart 1: (1/4) dz^2 dh", c1 == {1: sp.Rational(1, 4)})
chk("chart 2: -(1/4) h^2 dz^2 dh - z h dz dh^2 - z^2 dh^3   [(2.13) with (z',h') written (z,h)]",
    c2 == {1: -h**2/4, 2: -z*h, 3: -z**2})
chk("so it is regular along E in both charts (pole order 0)", pole_order(c1) == 0 and pole_order(c2) == 0)
t2 = x1*d1**3
chk("xi1 dxi1^3 = dz^3/(8z): pole of order 1 = (m-nu)/2", chart(t2, 1) == {0: 1/(8*z)} and pole_order(chart(t2, 1)) == 1)
# statement (4) of section 2.4 says "may or may not be regular" when R = 0 and nu < m; the text gives no example of "not":
t3 = (x1*d2 - x2*d1)*d1**4
nu3, R3 = nu_R(t3, 5)
c3 = chart(t3, 1)
print("       (xi1 dxi2 - xi2 dxi1) dxi1^4, chart 1:", c3)
chk("example missing from the text: (xi1 dxi2 - xi2 dxi1) dxi1^4 has m = 5, nu = 1, R = 0 and a pole of order 1 "
    "(not 0, and not (m-nu)/2 = 2)", (nu3, R3) == (1, 0) and pole_order(c3) == 1)
# Lemma 2.8 (iv),(v) on random invariant tensors: 40 distinct cases, fixed seed
random.seed(17)
n_iv = n_v = n_R0 = 0
cases = set()
for trial in range(40):
    m = random.choice([2, 3, 4, 5])
    nu = random.choice([k for k in range(0, m + 3) if (k - m) % 2 == 0])
    co = []
    for j in range(m + 1):
        g = sum(random.randint(-3, 3)*x1**(nu + 2*e - k)*x2**k for e in (0, 1) for k in range(nu + 2*e + 1))
        co.append(g)
    tau = sp.expand(sum(co[j]*d1**(m - j)*d2**j for j in range(m + 1)))
    if tau == 0 or tau in cases:
        continue
    cases.add(tau)
    nu_, R = nu_R(tau, m)
    po = max(pole_order(chart(tau, 1)), pole_order(chart(tau, 2)))
    bound = max(0, (m - nu_)//2)
    n_iv += (po <= bound)
    if R != 0:
        n_v += (po == bound)
    else:
        n_R0 += 1
chk(f"Lemma 2.8 (iv): pole order <= max(0,(m-nu)/2) in {len(cases)} random invariant tensors", n_iv == len(cases))
chk(f"Lemma 2.8 (v): pole order = max(0,(m-nu)/2) in the {len(cases) - n_R0} of them with R != 0", n_v == len(cases) - n_R0)
print("# matches" if OK else "# DIFFERS")

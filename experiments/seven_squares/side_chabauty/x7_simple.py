"""Written by an AI model (X7), not read by a person.

The smallest quotients of the curve C' (mu = +3, e1 = e3 = +1) that are defined over Q(i) but not over Q:
    H_1: y^2 = h(w)/3,   H_2: y^2 = (w^2 + 4) h(w)/3,   with U(1, tau) = tau^{K} h(tau - 1/tau)   (deg h = 2K),
(quotients of y^2 = U(1, tau)/3 by tau -> -1/tau; genus K-1 and K).  For split primes l = 1 (mod 4) the reduction
modulo a prime of Z[i] above l is a curve over F_l; if its Frobenius polynomial (PARI hyperellcharpoly) is
irreducible over Q, the Jacobian over Q(i) is simple (an isogeny factor over Q(i) would reduce to one over F_l).
Usage: python3 -I x7_simple.py > x7_simple.txt   (sympy for h, PARI via cypari2 for the Frobenius polynomials)
"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
import cypari2
from x7lib import U_form

pari = cypari2.Pari()
tau, w = sp.symbols('tau w')
I = sp.I
print('# Written by an AI model (X7), not read by a person.')
for (K, m) in [(5, 4), (6, 5)]:
    form = U_form(K, m, 1)
    f = sum((c[0] + I * c[1]) * tau ** j for j, c in enumerate(form))
    # h(w) with f(tau) = tau^K * h(tau - 1/tau)... degree: f has degree 4K, f(-1/tau) = tau^{-4K} f(tau)
    # so f/tau^{2K} is invariant under tau -> -1/tau and is a polynomial of degree 2K in w = tau - 1/tau
    g = sp.expand(f / tau ** (2 * K))
    h = 0
    rem = g
    for d in range(2 * K, -1, -1):
        # leading tau^d coefficient
        c = sp.expand(rem).coeff(tau, d) if d > 0 else sp.expand(rem).subs(tau, 0) if False else None
        if d > 0:
            c = sp.Poly(sp.expand(rem * tau ** (2 * K)), tau).coeff_monomial(tau ** (d + 2 * K))
        else:
            c = sp.Poly(sp.expand(rem * tau ** (2 * K)), tau).coeff_monomial(tau ** (2 * K))
        h += c * w ** d
        rem = sp.expand(rem - c * (tau - 1 / tau) ** d)
    assert sp.expand(rem) == 0
    assert sp.expand(sp.expand(h.subs(w, tau - 1 / tau)) * tau ** (2 * K) - f) == 0
    hp = sp.Poly(h, w)
    coeffs = hp.all_coeffs()
    print('K=%d m=%d: h(w) =' % (K, m), hp.as_expr())
    for name, extra in (('H_1: y^2 = h/3', sp.Integer(1)), ('H_2: y^2 = (w^2+4) h/3', w ** 2 + 4)):
        poly = sp.Poly(sp.expand(extra * h), w)
        results = []
        for l in [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]:
            for r in [x for x in range(l) if (x * x + 1) % l == 0][:1]:
                cs = [int(sp.re(c)) + int(sp.im(c)) * r for c in poly.all_coeffs()]
                inv3 = pow(3, -1, l)
                cs = [(c * inv3) % l for c in cs]
                P = pari('Pol(%s)' % str(cs).replace(' ', '')) * pari('Mod(1,%d)' % l)
                # good reduction: squarefree of full degree
                if cs[0] % l == 0 or pari('poldisc')(P) == 0:
                    results.append('%d: bad' % l)
                    continue
                cp = pari.hyperellcharpoly(P)
                fac = pari.factor(cp)
                degs = [int(pari.poldegree(fac[0][i])) for i in range(len(fac[0]))]
                results.append('%d: %s' % (l, 'irreducible' if len(degs) == 1 and int(fac[1][0]) == 1 else 'factors ' + str(degs)))
        print('  ', name, '(genus %d):' % ((poly.degree() - 1) // 2), '; '.join(results))
print('# end')

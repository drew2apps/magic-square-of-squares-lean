# rev_108f: check of Lemma F4's real-point formula (symbolic). Written with Claude (an AI model).
import sympy as sp
p, q = sp.symbols('p q', real=True); I = sp.I
al = p + I*q; cal = p - I*q; kap = 1 + I       # kappa = (1+i) G_f + T1 (torsion ignored)
for c in (1, I):
    tot = 0
    for e1, e2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        chi = e1*e2
        g = e1*al + c*e2*I*cal + (sp.Rational(1 - e1, 2) + c*sp.Rational(1 - e2, 2))*kap
        tot += chi*sp.expand(g*sp.conjugate(g))
    beta = al - (1 + I)/2
    tgt = 8*sp.im(sp.expand(beta**2)) if c == 1 else -8*sp.re(sp.expand(beta**2))
    print('c =', c, ' sum chi N(gamma) - target =', sp.simplify(sp.expand(tot) - tgt))

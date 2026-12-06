"""Written by an AI model (g1c), not read by a person. Debug: explicit degree-4 cover of the centre line in config 11."""
import sympy as sp
s, t, w = sp.symbols('s t w')
# psi: degree-2 map branched at w1 = sqrt(-1/mu), w2 = sqrt(1/mu); take mu = 1: w1 = I, w2 = 1.
# psi(s) = (A s^2 + ...)  choose psi = (s^2 + c)/(s^2 + d)? simpler: psi(x) = (w1 + w2 x^2)/(1 + x^2) branched at x=0 (value w1) and x=oo (w2)
I = sp.I
mu = 1
x = s / t
q2 = I * t**2 + s**2      # numerator (homogeneous), psi = q2/q1
q1 = t**2 + s**2
al = sp.expand(q1**2)
be = sp.expand(mu * q2**2)
E = 0
# odd points: alpha+beta = 0 and alpha-beta = 0 with odd order
fs = {'a+b': sp.factor(al + be), 'a-b': sp.factor(al - be)}
print(fs)
# odd points
r1 = sp.solve(s**2 + (1 + I), s)       # with t = 1
r2 = sp.solve((1 - I) * s**2 + 1, s)
p1, p2 = r1; p3, p4 = r2
# Moebius M: p1 -> 0, p2 -> oo, p3 -> 1 : M(x) = ((x - p1)(p3 - p2)) / ((x - p2)(p3 - p1))
X = sp.symbols('X')
M = lambda z: sp.simplify((z - p1) * (p3 - p2) / ((z - p2) * (p3 - p1)))
lam = sp.simplify(M(p4))
print('lam =', lam)
# new parameter X = M(x); x = Minv(X)
xinv = sp.solve(sp.Eq(X, (w - p1) * (p3 - p2) / ((w - p2) * (p3 - p1))), w)[0]
# f(x) with x = xinv(X): homogenise: x = num/den
num, den = sp.fraction(sp.together(xinv))
S, T = sp.symbols('S T')
def sub(F):
    G = sp.expand(F.subs({s: num.subs(X, S / T), t: den.subs(X, S / T)}) * T**4)
    return sp.simplify(G)
alN = sp.expand(sp.simplify(sub(al)))
beN = sp.expand(sp.simplify(sub(be)))
P_al = sp.Poly(alN, S, T); P_be = sp.Poly(beN, S, T)
acoef = [sp.simplify(P_al.coeff_monomial(S**(4 - k) * T**k)) for k in range(5)]
bcoef = [sp.simplify(P_be.coeff_monomial(S**(4 - k) * T**k)) for k in range(5)]
# normalise so that f(p1) = (0, 1, -1): p1 = (0:1) -> coefficient of T^4
sc = acoef[4]
acoef = [sp.simplify(x / sc) for x in acoef]; bcoef = [sp.simplify(x / sc) for x in bcoef]
print('f(p1) =', (0, acoef[4], bcoef[4]), ' f(p2) =', (0, acoef[0], bcoef[0]), ' f(p3) =', (0, sp.simplify(sum(acoef)), sp.simplify(sum(bcoef))))
import json
vals = {('e%d' % k): 0 for k in range(5)}
vals.update({('a%d' % k): acoef[k] for k in range(5)}); vals.update({('b%d' % k): bcoef[k] for k in range(5)})
vals['lam'] = lam
vals['c2'] = acoef[0]; vals['c3'] = sp.simplify(sum(acoef)); vals['c4'] = sp.simplify(sum(acoef[k] * lam**(4 - k) for k in range(5)))
# rebuild the equations exactly as gen_magma_d4 does and evaluate
import importlib.util, sys
sys.argv = ['x', '11', '11']
src = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'gen_magma_d4.py')).read()  # path: i20.split("out = []")[0]
exec(src)
cfg = cfgs[11]
eqs = []
for k, (lab, P, odd) in enumerate(cfg):
    P = [sp.Integer(xx) for xx in P.strip('()').split(',')]
    u, v = pts[k]
    val = [xx.subs({s: u, t: v}) for xx in (E, AL, BE)]
    eqs += [('pt%d' % k, val[m] - cs[k] * P[m]) for m in range(3)]
for c in CELLS:
    fc = sp.expand(E + c[0] * AL + c[1] * BE)
    O = sp.Integer(1)
    for k, (lab, P, odd) in enumerate(cfg):
        if list(c) in [list(xx) for xx in odd]:
            O *= lin[k]
    coeffs = [sp.Poly(fc, s, t).coeff_monomial(s**(4 - kk) * t**kk) for kk in range(5)]
    for k, (lab, P, odd) in enumerate(cfg):
        if list(c) in [list(xx) for xx in odd]:
            coeffs, r_ = divide_linear(coeffs, k)
            eqs.append(('rem%s' % (c,), r_))
    eqs += [('sq%s' % (c,), xx) for xx in sq_conditions_coeffs(coeffs)]
subsd = {sp.Symbol(k_): v_ for k_, v_ in vals.items()}
bad = [(nm, sp.N(sp.simplify(ex.subs(subsd)), 6)) for nm, ex in eqs if sp.simplify(ex.subs(subsd)) != 0]
print('failing equations:', bad[:10], len(bad))

# Written by an AI model (REV09-T), not read by a person.
# Independent check of Lemma F, PROOF.md S4/S4b (all 39 atoms smooth of the stated genus at every good r) and part 5
# (hidden identities), with atoms rebuilt here from the recipes of PROOF.md 2.3 (own SymPy code, not lf_model.py) and
# discriminants / factorisations / j-invariants by PARI over Q[r].
import itertools, sympy as sp, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
r, t, s, X = sp.symbols('r t s X')
S = r**2 + 1
F = {'0': r**2 + t**2, '8': 1 + r**2*t**2, 'L': 2*S*t**2 - 8*r*t + 2*S, 'U': 2*S*t**2 + 8*r*t + 2*S, '4': 2*S*(t**2 + 1)}
def PT(T):
    e = sp.Integer(1)
    for j in T: e *= F[j]
    return sp.expand(e)
def even_part(P, var):
    p = sp.Poly(P, var); assert all(m[0] % 2 == 0 for m in p.monoms())
    return sp.expand(sum(c * X**(m[0] // 2) for m, c in zip(p.monoms(), p.coeffs())))
def sigma(P): g = even_part(P, t); return g, sp.expand(X*g)
def tau(P, k, var=t):
    ht = sp.expand(sp.cancel((1 - s)**(2*k) * P.subs(var, (1 + s)/(1 - s))))
    h = even_part(ht, s); return h, sp.expand(X*h)
A = {}  # atom name -> (polynomial in X, formal degree)
for T in itertools.combinations('08LU4', 2): A[''.join(T)] = PT(T).subs(t, X)
for T in ('084', 'LU4', '0LU', '8LU', '0LU4', '8LU4', '08LU4'):
    g, xg = sigma(PT(T)); A[T + '/s'] = g; A[T + '/si'] = xg
for T, k in (('08L', 3), ('08U', 3), ('08L4', 4), ('08U4', 4)):
    h, xh = tau(PT(T), k); A[T + '/t'] = h; A[T + '/ti'] = xh
for T in ('0L4', '0U4', '8L4', '8U4'): A[T] = PT(T).subs(t, X)
g, xg = sigma(PT('08LU')); A['08LU/s'] = g
h, xh = tau(xg.subs(X, t), 3); A['08LU/si/t'] = h; A['08LU/si/ti'] = xh
assert len(A) == 39, len(A)
def formal(q):
    d = sp.Poly(q, X).degree(); return d + (d % 2)
gen = {a: formal(q) // 2 - 1 for a, q in A.items()}
n1 = sum(1 for g_ in gen.values() if g_ == 1); n2 = sum(1 for g_ in gen.values() if g_ == 2)
print('atoms', len(A), 'genus 1:', n1, 'genus 2:', n2, 'sum of genera', sum(gen.values()))
ok = (n1, n2, sum(gen.values())) == (29, 10, 49)
allowed = [pari(f) for f in ('r', 'r-1', 'r+1', 'r^2+1', 'r^4+2*r^3+2*r^2-2*r+1', 'r^4-2*r^3+2*r^2+2*r+1')]
def to_pari(e): return pari(str(sp.expand(e)).replace('**', '^'))
bad = []
for a, q in A.items():
    Q = to_pari(q); D = formal(q)
    d = int(pari.poldegree(Q, 'X'))
    disc = pari.poldisc(Q, 'X')
    if d == D - 1: disc = disc * pari.pollead(Q, 'X')**2
    assert d >= D - 1
    if disc == 0: bad.append((a, 'zero')); continue
    fa = pari.factor(disc)
    for i in range(int(pari.matsize(fa)[0])):
        f = fa[i, 0]
        if pari.poldegree(f, 'r') == 0: continue
        if not any(f == g_ or f == -g_ for g_ in allowed): bad.append((a, str(f)))
print('S4b: binary discriminants of all 39 atoms are constants times powers of r, r+-1, r^2+1, Q1, Q2:', not bad, bad[:3])
ok &= not bad
# j-invariants of the 29 genus-1 atoms via the invariants I, J of the binary quartic
def IJ(q):
    p = sp.Poly(q, X); c = [p.coeff_monomial(X**k) for k in (4, 3, 2, 1, 0)]
    a_, b_, c_, d_, e_ = c
    I = 12*a_*e_ - 3*b_*d_ + c_**2
    J = 72*a_*c_*e_ + 9*b_*c_*d_ - 27*a_*d_**2 - 27*e_*b_**2 - 2*c_**3
    return sp.expand(I), sp.expand(J)
def jac(q):  # Y^2 = X^3 - 27 I X - 27 J
    I, J = IJ(q); return sp.expand(-27*I), sp.expand(-27*J)
def jinv(q):
    a4, a6 = jac(q); return sp.factor(sp.cancel(1728*4*a4**3/(4*a4**3 + 27*a6**2)))
CL = {'E_0L': ['0L', '0U', '8L', '8U'], 'E_04': ['04', '84'], 'E_L4': ['L4', 'U4'], 'E_08': ['08'], 'E_LU': ['LU'],
      "E'": ['084/s', '084/si'], 'E"': ['LU4/s', 'LU4/si'], 'E_1': ['0LU/s', '8LU/si'], 'E_2': ['0LU/si', '8LU/s'],
      'E_t1': ['08L/t', '08U/ti'], 'E_t2': ['08L/ti', '08U/t'], 'E(08LU)': ['08LU/s'], 'E_a': ['08LU/si/t'],
      'E_b': ['08LU/si/ti'], 'E(LU04)': ['0LU4/s', '8LU4/s'], 'E(08L4)': ['08L4/t', '08U4/t']}
J = {}
for c, ats in CL.items():
    js = [jinv(A[a]) for a in ats]
    if any(sp.simplify(j - js[0]) != 0 for j in js): ok = False; print('class j mismatch', c)
    J[c] = js[0]
distinct = []
for c, j in J.items():
    if not any(sp.simplify(j - J[d]) == 0 for d in distinct): distinct.append(c)
print('distinct j-functions among the 16 elliptic classes:', len(distinct), '(non-constant:', sum(1 for j in J.values() if sp.Poly(sp.numer(sp.together(j)), r).degree() > 0 or sp.Poly(sp.denom(sp.together(j)), r).degree() > 0), ')')
# part 5 (a): E_08 vs E_LU
a4, a6 = jac(A['08']); b4, b6 = jac(A['LU'])
same_j = sp.simplify(J['E_08'] - J['E_LU']) == 0
d = sp.factor(sp.cancel(b4*a6/(a4*b6)))  # twist parameter: b4 = d^2 a4, b6 = d^3 a6
sq = sp.factor(sp.cancel(-d))
num, den = sp.fraction(sp.together(sq))
issq = all(m % 2 == 0 for _, m in sp.factor_list(num)[1]) and all(m % 2 == 0 for _, m in sp.factor_list(den)[1]) and sp.factor_list(num)[0] * sp.factor_list(den)[0] > 0 and sp.sqrt(sp.factor_list(num)[0] / sp.factor_list(den)[0]).is_rational
print('part 5(a): j(E_08) = j(E_LU):', same_j, '; twist parameter d =', d, '; -d a square in Q(r):', issq)
ok &= same_j and issq
# part 5 (b): E_04's Jacobian has the 2-torsion abscissa e = -12(r^2+1)^2; 2-isogenous curve twisted by -2 has j(E_L4)
a4, a6 = jac(A['04']); e = -12*(r**2 + 1)**2
on = sp.expand(e**3 + a4*e + a6) == 0
# move e to 0: Y^2 = x^3 + 3e x^2 + (3e^2 + a4) x  (x = X - e)
A2 = 3*e; A4 = sp.expand(3*e**2 + a4)
# Velu 2-isogenous: Y^2 = x^3 - 2 A2 x^2 + (A2^2 - 4 A4) x
B2 = -2*A2; B4 = sp.expand(A2**2 - 4*A4)
jiso = sp.factor(sp.cancel(256*(B2**2 - 3*B4)**3/(B4**2*(B2**2 - 4*B4))))
same = sp.simplify(jiso - J['E_L4']) == 0
# twist parameter between the isogenous curve (as short Weierstrass) and E_L4's Jacobian
c4i = sp.expand(16*(B2**2 - 3*B4)); c6i = sp.expand(-32*B2*(2*B2**2 - 9*B4))  # for y^2 = x^3 + B2 x^2 + B4 x: b2=4B2, b4=2B4, b6=0
l4, l6 = jac(A['L4']); c4L = -48*l4; c6L = -864*l6
dd = sp.factor(sp.cancel(c6L*c4i/(c4L*c6i)))
q2 = sp.factor(sp.cancel(dd/(-2)))
nn, de = sp.fraction(sp.together(q2))
cn, fn = sp.factor_list(nn); cd, fd = sp.factor_list(de)
issq2 = all(m % 2 == 0 for _, m in fn) and all(m % 2 == 0 for _, m in fd) and (cn/cd) > 0 and sp.sqrt(cn/cd).is_rational
print('part 5(b): e on E_04 Jacobian:', on, '; j(2-isogenous) = j(E_L4):', same, '; twist parameter / (-2) a square:', issq2, dd)
ok &= on and same and issq2
# part 5 (c)
target = 256*(r**2 - r + 1)**3*(r**2 + r + 1)**3/(r**4*(r**2 + 1)**2)
c5 = sp.simplify(J["E'"] - target) == 0
print("part 5(c): j(E') = 256(r^2-r+1)^3(r^2+r+1)^3/(r^4(r^2+1)^2):", c5)
ok &= c5
# negative control: a wrong twist (-1 replaced by +1) must fail
nn, de = sp.fraction(sp.together(sp.factor(sp.cancel(d))))
cn, fn = sp.factor_list(nn); cd, fd = sp.factor_list(de)
neg = not (all(m % 2 == 0 for _, m in fn) and all(m % 2 == 0 for _, m in fd) and (cn/cd) > 0 and sp.sqrt(cn/cd).is_rational)
print('negative control (E_LU is not E_08 itself: d not a square):', 'PASS' if neg else 'FAIL')
ok &= neg
print('RESULT', 'PASS' if ok else 'FAIL')

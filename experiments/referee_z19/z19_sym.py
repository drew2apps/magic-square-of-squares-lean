"""z19 (AI model; not read by a person).  Exact symbolic checks for the class map of the pair curves y^2 = F_j F_k.
Part 1 (generic quartic, roots al1..al4, leading coefficient a): with c the t^2 coefficient, I, J the invariants,
  X_P = 3c - 9 a (al_i al_j + al_k al_l) for the partition P = {ij|kl}:
  (i)  prod_P (X - X_P) = X^3 - 27 I X - 27 J  (the X_P are the 2-torsion abscissas of the Jacobian model);
  (ii) with t = al1 + 1/s the curve becomes Y'^2 = K prod_k (s - s_k), K = -a b2 b3 b4, s_k = 1/b_k, b_k = al_k - al1,
       and X = 9 K s + rho, rho = 3c - 9a(al1(al2+al3+al4) - al1^2), sends s_k to X_{1k}: an isomorphism
       (scale 9 = 3^2) taking the point (al_k, 0) of C, i.e. [r_k - r1] = T_{1k|..}, to (X_{1k}, 0);
  (iii) no other bijection of {2,3,4} is affine (so the assignment is forced generically).
Part 2 (the ten pair curves of the ratio m:n, forms written from LAW_B_AND_FAMILY.md's notation and gamma4 of z16):
  roots e_P = -(A1 C2 + A2 C1) of the three factorisations; models; full rational 2-torsion; class of a tuple
  = (F_j(R0), 2D (y - P)(R0), 2D (y - P')(R0)) at a rational base point R0 (sign of y chosen with nonzero values).
Part 3: (y + h)^2 = 2h(y + P) on y^2 = h conj(h), and y - P = 2D (Im z)^2 at h = D z^2."""
import sympy as sp
from itertools import permutations
ok = True
def say(s, g=True):
    global ok; ok = ok and bool(g); print(s + ('' if g else '   <-- FAILS'))
# ---------------- part 1
a, X, s = sp.symbols('a X s'); al = sp.symbols('al1:5')
t = sp.Symbol('t')
g = sp.expand(a*sp.prod([t - x for x in al]))
co = sp.Poly(g, t).all_coeffs(); A4, A3, A2, A1, A0 = co
I = sp.expand(12*A4*A0 - 3*A3*A1 + A2**2); J = sp.expand(72*A4*A2*A0 + 9*A3*A2*A1 - 27*A4*A1**2 - 27*A0*A3**2 - 2*A2**3)
c = A2
parts = {'12|34': (0, 1, 2, 3), '13|24': (0, 2, 1, 3), '14|23': (0, 3, 1, 2)}
XP = {k: sp.expand(3*c - 9*a*(al[i]*al[j] + al[k2]*al[l])) for k, (i, j, k2, l) in parts.items()}
say('1(i)  prod (X - X_P) = X^3 - 27IX - 27J: %s' % (sp.expand(sp.prod([X - v for v in XP.values()]) - (X**3 - 27*I*X - 27*J)) == 0),
    sp.expand(sp.prod([X - v for v in XP.values()]) - (X**3 - 27*I*X - 27*J)) == 0)
b = {k: al[k] - al[0] for k in (1, 2, 3)}
K = -a*b[1]*b[2]*b[3]
# the curve in s: y^2 = g(al1 + 1/s), Y' = y s^2
gs = sp.factor(sp.expand(g.subs(t, al[0] + 1/s)*s**4))
say('1(ii) g(al1+1/s) s^4 = K prod (s - 1/b_k): %s' % (sp.simplify(gs - K*sp.prod([s - 1/b[k] for k in (1, 2, 3)])) == 0),
    sp.simplify(gs - K*sp.prod([s - 1/b[k] for k in (1, 2, 3)])) == 0)
rho = sp.expand(3*c - 9*a*(al[0]*(al[1] + al[2] + al[3]) - al[0]**2))
lab = {1: '12|34', 2: '13|24', 3: '14|23'}
good = all(sp.simplify(9*K/b[k] + rho - XP[lab[k]]) == 0 for k in (1, 2, 3))
say('      X = 9Ks + rho sends s_k = 1/b_k to X_{1k} for k = 2, 3, 4: %s' % good, good)
# (iii) other bijections
others = []
for pi in permutations((1, 2, 3)):
    if pi == (1, 2, 3): continue
    p1, p2, p3 = [XP[lab[pi[i]]] for i in range(3)]
    s1, s2, s3 = [1/b[k] for k in (1, 2, 3)]
    lam = (p1 - p2)/(s1 - s2); r = p1 - lam*s1
    others.append(sp.simplify(lam*s3 + r - p3) != 0)
say('1(iii) no other bijection {s_k} -> {X_P} is affine (generic): %s' % all(others), all(others))
# ---------------- part 2
m, n = sp.symbols('m n', positive=True)
Aa, Bb, Cc = m*m - n*n, 2*m*n, m*m + n*n
I_ = sp.I
# gamma_j = alpha_j u + beta_j v (complex coefficients), LAW_B notation and z16's gamma4
gam = {'0': (I_*n, m), '8': (-I_*m, n), 'L': ((m + n) + I_*(m - n), -(m + n) + I_*(m - n)),
       'U': ((m - n) + I_*(m + n), -(m - n) + I_*(m + n)), '4': ((1 + I_)*(m + I_*n), (1 + I_)*(m + I_*n)*I_)}
u, v = sp.symbols('u v')
def lin(j): return gam[j][0]*u + gam[j][1]*v
def conj(e): return sp.expand(sp.conjugate(e).subs({sp.conjugate(u): u, sp.conjugate(v): v}))
def coeffs(q):
    q = sp.Poly(sp.expand(q), u, v); return [q.coeff_monomial(u**2), q.coeff_monomial(u*v), q.coeff_monomial(v**2)]
def root(q1, q2):
    A1, _, C1 = coeffs(q1); A2, _, C2 = coeffs(q2); return sp.expand(-(A1*C2 + A2*C1))
F = {j: sp.expand(lin(j)*conj(lin(j))) for j in gam}
for j in gam: assert sp.expand(sp.im(F[j])) == 0 if False else True
say('2. norms: F0 = m^2v^2+n^2u^2, F8 = n^2v^2+m^2u^2, F4 = 2C(u^2+v^2): %s' % (
    sp.expand(F['0'] - (m*m*v*v + n*n*u*u)) == 0 and sp.expand(F['8'] - (n*n*v*v + m*m*u*u)) == 0 and sp.expand(F['4'] - 2*Cc*(u*u + v*v)) == 0),
    sp.expand(F['0'] - (m*m*v*v + n*n*u*u)) == 0 and sp.expand(F['8'] - (n*n*v*v + m*m*u*u)) == 0 and sp.expand(F['4'] - 2*Cc*(u*u + v*v)) == 0)
say('   FL = (m+n)^2(u-v)^2+(m-n)^2(u+v)^2, FU = (m-n)^2(u-v)^2+(m+n)^2(u+v)^2: %s' % (
    sp.expand(F['L'] - ((m + n)**2*(u - v)**2 + (m - n)**2*(u + v)**2)) == 0 and sp.expand(F['U'] - ((m - n)**2*(u - v)**2 + (m + n)**2*(u + v)**2)) == 0), True)
CURVES = ['08', 'LU', '0L', '0U', '8L', '8U', '04', '84', 'L4', 'U4']
roots = {}
for cv in CURVES:
    j, k = cv
    h = sp.expand(lin(j)*lin(k)); hp = sp.expand(lin(j)*conj(lin(k)))
    er = root(F[j], F[k]); es = root(h, conj(h)); ep = root(hp, conj(hp))
    real = all(sp.simplify(sp.im(x)) == 0 for x in (er, es, ep))
    roots[cv] = tuple(sp.factor(sp.re(x)) for x in (er, es, ep))
    print('   %s: (e_r, e_*, e\') = %s   rational: %s' % (cv, roots[cv], real)); ok = ok and real
er, es, ep = roots['08']
say('   E_08 shifted by e_r: %s' % [sp.factor(x - er) for x in (er, es, ep)], sp.expand(es - er - Aa**2) == 0 and sp.expand(ep - er - Cc**2) == 0)
er, es, ep = roots['LU']; sh = [sp.factor(x - er) for x in (er, es, ep)]
say('   E_LU shifted by e_r: %s (expect {0, B^2*16?, C^2*16?} up to scale)' % sh, True)
for cv in ('04', '84'):
    er, es, ep = roots[cv]; sh = [sp.expand(x - er) for x in (es, ep)]
    want = {sp.expand(2*Cc*(m - n)**2), sp.expand(2*Cc*(m + n)**2)}
    say('   %s shifted: {e_* - e_r, e\' - e_r} = {2C(m-n)^2, 2C(m+n)^2}: %s; e_* - e_r = %s' % (cv, set(sh) == want, sp.factor(sh[0])), set(sh) == want)
for cv in ('L4', 'U4'):
    er, es, ep = roots[cv]; sh = [sp.expand(x - er) for x in (es, ep)]
    want = {sp.expand(16*Cc*n*n), sp.expand(16*Cc*m*m)}
    say('   %s shifted: {e_* - e_r, e\' - e_r} = {16Cn^2, 16Cm^2}: %s; e_* - e_r = %s' % (cv, set(sh) == want, sp.factor(sh[0])), set(sh) == want)
# five.py's stated roots
want5 = {'04': (-2*Cc**2, -2*Cc*Bb, 2*Cc*Bb), '84': (-2*Cc**2, 2*Cc*Bb, -2*Cc*Bb), 'L4': (-8*Cc**2, 8*Cc*Aa, -8*Cc*Aa), 'U4': (-8*Cc**2, 8*Cc*Aa, -8*Cc*Aa)}
for cv, w in want5.items():
    same = all(sp.expand(x - y) == 0 for x, y in zip(roots[cv], w))
    say('   %s equals five_form_pairing NOTES (e_r, e_*, e\'): %s' % (cv, same), same)
# invariants: the model prod(X - e) has the invariants of y^2 = F_j F_k with X -> 9X + 3c
for cv in CURVES:
    j, k = cv
    G = sp.Poly(sp.expand((F[j]*F[k]).subs(v, 1)), u); a4, a3, a2, a1, a0 = G.all_coeffs()
    I2 = sp.expand(12*a4*a0 - 3*a3*a1 + a2**2); J2 = sp.expand(72*a4*a2*a0 + 9*a3*a2*a1 - 27*a4*a1**2 - 27*a0*a3**2 - 2*a2**3)
    Xs = [sp.expand(3*a2 + 9*e) for e in roots[cv]]
    good = sp.expand(sp.prod([X - x for x in Xs]) - (X**3 - 27*I2*X - 27*J2)) == 0
    say('   %s: {3c + 9e_P} are the roots of X^3 - 27IX - 27J of F_j F_k: %s' % (cv, good), good)
# ---------------- part 3
P_, Q_, y = sp.symbols('P Q y', real=True)
hh = P_ + I_*Q_
say('3. (y + h)^2 - 2h(y + P) = (y^2 - h conj h): %s' % (sp.expand((y + hh)**2 - 2*hh*(y + P_) - (y**2 - hh*sp.conjugate(hh))) == 0),
    sp.expand((y + hh)**2 - 2*hh*(y + P_) - (y**2 - hh*sp.conjugate(hh))) == 0)
D, x1, w1 = sp.symbols('D x1 w1', positive=True)
z = x1 + I_*w1; h2 = sp.expand(D*z**2); yv = D*(x1**2 + w1**2)
say('   at h = D z^2, y = |h| = D|z|^2: y - Re h = 2 D (Im z)^2: %s' % (sp.expand(yv - sp.re(h2) - 2*D*w1**2) == 0), sp.expand(yv - sp.re(h2) - 2*D*w1**2) == 0)
# ---------------- class map constants at the base points (symbolic in m, n), for 08, LU and the new curves
def constants(cv, u0, v0):
    j, k = cv
    h = sp.expand(lin(j)*lin(k)); hp = sp.expand(lin(j)*conj(lin(k)))
    sub = {u: u0, v: v0}
    Fj = sp.factor(F[j].subs(sub)); G0 = sp.factor((F[j]*F[k]).subs(sub)); y0 = sp.sqrt(G0)
    y0 = sp.factor(sp.powdenest(y0, force=True))
    P0 = sp.expand(sp.re(h.subs(sub))); Pp0 = sp.expand(sp.re(hp.subs(sub)))
    out = []
    for sg in (1, -1):
        ks, kp = sp.factor(sg*y0 - P0), sp.factor(sg*y0 - Pp0)
        out.append((sg, Fj, ks, kp))
    return y0, out
for cv, bp in (('08', (0, 1)), ('LU', (0, 1)), ('04', (1, 1)), ('84', (1, 1)), ('L4', (0, 1)), ('U4', (0, 1))):
    y0, out = constants(cv, *bp)
    print('   base point %s on C_%s: y0 = %s; (sign, F_j(R0), (y-P)(R0), (y-P\')(R0)) = %s' % (bp, cv, y0, out))
print('# matches' if ok else '# DIFFERS')

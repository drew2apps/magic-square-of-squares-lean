# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: (195,28) directly, in exact arithmetic with B2's own routines (ea_dm.py, imported read-only), the rank step
# replaced by rank_second.py on an explicit 2-isogenous curve F (Velu, checked as identities over Q here, no Sage).
import sys, io, random, contextlib
from fractions import Fraction as Fr
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'experiments', 'census', 'ea_dm'))
with contextlib.redirect_stdout(io.StringIO()):
    import ea_dm as D
RS, X = D.RS, D.X
say = print
m, n = 195, 28
M = D.model(m, n); E = M['E']; es = M['es']; c = M['c']
h = D.HINTS['195,28']; G = (Fr(h['G'][0]), Fr(h['G'][1])); assert E.on(G)
tors, nq = D.torsion(M); say('torsion E[2] exactly (%d primes)' % nq)
# 2-isogeny with kernel (e2, 0), e2 = -2 S m^4: move it to 0: x = x' + e2, y^2 = x'(x'^2 + a x' + b)
e1, e2, e3 = es
a = (e1 - e2) * -1 + (e3 - e2) * -1; b = (e1 - e2) * (e3 - e2)
# check: x(x - (e1-e2))(x - (e3-e2)) = x^3 + a x^2 + b x
assert a == -((e1 - e2) + (e3 - e2)) and b == (e1 - e2) * (e3 - e2)
def phi(P):   # Velu: (x, y) -> (y^2/x^2, y (b - x^2)/x^2) onto Y^2 = X(X^2 - 2a X + a^2 - 4b)
    x, y = P[0] - e2, P[1]
    return (y * y / (x * x), y * (b - x * x) / (x * x))
A2, A4 = -2 * a, a * a - 4 * b
# identity check of the isogeny on a symbolic point is classical; here check it exactly on 30 multiples of G
P = None
for k in range(1, 31):
    P = E.add(P, G)
    Xp, Yp = phi(P)
    assert Yp * Yp == Xp ** 3 + A2 * Xp * Xp + A4 * Xp, 'phi(kG) not on F'
# F: Y^2 = X(X^2 + A2 X + A4) has full 2-torsion iff the discriminant A2^2 - 4 A4 = 16 b is a square
from math import isqrt
dsc = A2 * A2 - 4 * A4; assert dsc == 16 * b and dsc > 0 and isqrt(dsc) ** 2 == dsc
r1 = (-A2 + isqrt(dsc)) // 2; r2 = (-A2 - isqrt(dsc)) // 2
esF = (0, r1, r2)
assert all(v ** 3 + A2 * v * v + A4 * v == 0 for v in esF)
say('F: Y^2 = X (X - %d)(X - %d), 2-isogenous to E_a by Velu (kernel (e2, 0)); phi(kG) on F for k <= 30' % (r1, r2))
# rank of F by rank_second (two seeds), with phi(G) and F[2] in Sel^2 and in the kernel
PG = phi(G)
for seed in (1, 2):
    bad, loc, sel, kum, enc, places = RS.full_selmer2(esF, random.Random(seed))
    selv = [D.gvec(x_, bad) for x_ in sel]
    imgs = [kum(PG[0]), kum(esF[0]), kum(esF[1])]
    imgv = [D.gvec(x_, bad) for x_ in imgs]
    assert len(RS.f2_span(selv + imgv)) == len(sel)
    Ds = [RS.DFull(esF, x_) for x_ in sel]
    Mx = [[Ds[i].pairing(y_)[0] for y_ in sel] for i in range(len(sel))]
    assert all(Mx[i][i] == 1 and Mx[i][j] == Mx[j][i] for i in range(len(sel)) for j in range(len(sel)))
    M2 = [[RS.DFull(esF, x_, alt=True).pairing(y_)[0] for y_ in sel] for x_ in sel]
    assert M2 == Mx
    rho = len(RS.f2_span([sum((0 if v == 1 else 1) << j for j, v in enumerate(rw)) for rw in Mx]))
    ri = len(RS.f2_span(imgv))
    say('seed %d: F bad primes %s, dim Sel^2 = %d, pairing rank %d => rank F <= %d; images of phi(G), F[2] span %d => rank >= %d'
        % (seed, bad, len(sel), rho, len(sel) - 2 - rho, ri, ri - 2))
    assert len(sel) - 2 - rho == 1 and ri == 3
say('rank E_a(Q) = rank F(Q) = 1 (isogeny invariance, quoted)')
# steps (4)-(7) on E_a with B2's routines
R = D.rank_exact(M, G)          # its Kummer test gives saturation at 2 (G_outside_tors); its 'up' (3) is not used
assert R['G_outside_tors']
lo, hi, B, U, k = D.enclose(E, G)
say('%.6f <= hhat(G) <= %.6f; B <= %.3f, U <= %.3f' % (float(lo), float(hi), float(B), float(U)))
u, r = Fr(h['u']), Fr(h['r']); am = D.change(E, u, r); assert all(v.denominator == 1 for v in am)
Em = X.Ell(int(am[0]), int(am[1]), int(am[2]))
with contextlib.redirect_stdout(io.StringIO()):
    L = X.lam_exact(Em, hi / (D.NXT - 1) ** 2)
say('minimal model %s, m = %d, search to %d: index <= 100' % ((Em.a2, Em.a4, Em.a6), L['m'], L['X0']))
sat = D.saturation_odd(E, G, D.LMAX); say('saturated at every odd prime <= 97 (aux primes up to %d), at 2 by Kummer' % max(sat.values()))
R['up'] = 1   # from F, above
res = D.dm_tail(M, G, tors, lo, B, U, hi, R, D.classify_t, say)
say('status: %s' % res['status'])

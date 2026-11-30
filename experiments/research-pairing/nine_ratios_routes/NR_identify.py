#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

NR_identify.py: where the curve of the (991,263) route sits relative to the curves of last_pair_ranks/LP.md.
(1) It is the curve of the task summary, y^2 = x(x - 42978642333)(x + 43697445792) (exact: a shift of the roots).
(2) It is not isogenous to any curve named in LP.md: E1, E2 (= E(13, +-d) at (627,364)), E1', E2' (= E(13, +-d) at
    (991,263)), E(14, +-d), E(23, +-d) (d = 521266), nor to the five classical curves Ea ... Ee (Jacobians of
    y^2 = F0 F8, GL GU, and the three quotients of y^2 = F0 F8 GL GU), at either ratio: for each of them some
    good prime p <= 200 has a different a_p (PARI ellap: [PARI, trusted]; isogenous curves have equal a_p).
(3) In the coordinate of (627,364) (M = 627, N = 364) it is the twist by M(M - N) of y^2 = x(x - (M^2 - N^2))(x + 2N^2).
usage (from the repository root):  python3 -I experiments/research-pairing/nine_ratios_routes/NR_identify.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fractions import Fraction as Fr
import cypari2
from NR_lib import quartic, weier, polmul, sqfree
print("Written by an AI model, not read by a person.")
pari = cypari2.Pari(); pari.allocatemem(10 ** 9, silent=True)
ok = True
m, n = 991, 263
Q, r = quartic(m, n, '1235'); ai, A = weier(Q, r, -263)
lin_roots = [Fr(-m, n), Fr(-n, m), Fr(1)]
xs = sorted(A / (rr - r) for rr in lin_roots)
shifted = [(x - xs[1]) / 4 for x in xs]          # x -> x/2^2: an isomorphism
print('roots of the model of Jac(Y^2 = -263 Q_1235) minus the middle one, divided by 2^2:', [str(x) for x in shifted])
same = shifted == [Fr(-43697445792), Fr(0), Fr(42978642333)]
print('equal to the roots of y^2 = x(x - 42978642333)(x + 43697445792):', same); ok &= same
M, N = 627, 364
tw = M * (M - N)
same2 = [Fr(-2 * N * N * tw), Fr(0), Fr((M * M - N * N) * tw)] == shifted
print('equal to the twist by M(M - N) = %d of y^2 = x(x - (M^2 - N^2))(x + 2 N^2), M = 627, N = 364: %s' % (tw, same2)); ok &= same2
E = pari.ellinit([0, -43697445792 + 42978642333, 0, -42978642333 * 43697445792, 0])
E = pari.ellinit(pari.ellminimalmodel(E))
print('minimal model', [int(c) for c in E[:5]], 'conductor', pari.factor(pari.ellglobalred(E)[0]))
badE = set(int(p) for p in pari.factor(E[11])[0])

def jac_quartic(c):
    """Jacobian of y^2 = c[4] x^4 + ... + c[0] by the invariants I, J: y^2 = x^3 - 27 I x - 27 J."""
    e, d, cc, b, a = [Fr(x) for x in c]
    I = 12 * a * e - 3 * b * d + cc * cc; J = 72 * a * cc * e + 9 * b * cc * d - 27 * a * d * d - 27 * e * b * b - 2 * cc ** 3
    return pari.ellinit([0, 0, 0, pari(str(-27 * I)), pari(str(-27 * J))])

def others(m, n):
    S = m * m + n * n; D = m * m - n * n; d = 521266; out = {}
    for key in ('+13', '+14', '+23'):
        Qk, rk = quartic(m, n, key)
        for sg in (1, -1):
            out['E(%s, %sd) at (%d,%d)' % (key[1:], '+' if sg == 1 else '-', m, n)] = pari.ellinit([pari(str(c)) for c in weier(Qk, rk, sg * d)[0]])
    F0 = [m * m, 0, n * n]; F8 = [n * n, 0, m * m]
    GL = [(m + n) ** 2 + (m - n) ** 2, 2 * ((m - n) ** 2 - (m + n) ** 2), (m + n) ** 2 + (m - n) ** 2]
    GU = [(m + n) ** 2 + (m - n) ** 2, -2 * ((m - n) ** 2 - (m + n) ** 2), (m + n) ** 2 + (m - n) ** 2]
    out['Ea (y^2 = F0 F8) at (%d,%d)' % (m, n)] = jac_quartic(polmul(F0, F8))
    out['Eb (y^2 = GL GU) at (%d,%d)' % (m, n)] = jac_quartic(polmul(GL, GU))
    out['Ec (T = t^2) at (%d,%d)' % (m, n)] = jac_quartic(polmul(polmul([m * m, n * n], [n * n, m * m]), [S * S, 2 * S * S - 4 * D * D, S * S]))
    out['Ed (z = t + 1/t) at (%d,%d)' % (m, n)] = jac_quartic(polmul([D * D, 0, m * m * n * n], [-4 * D * D, 0, S * S]))
    out['Ee (z = t - 1/t) at (%d,%d)' % (m, n)] = jac_quartic(polmul([S * S, 0, m * m * n * n], [16 * m * m * n * n, 0, S * S]))
    return out

primes = [p for p in range(3, 200) if all(p % q for q in range(2, int(p ** .5) + 1))]
count = 0
for (mm, nn) in ((627, 364), (991, 263)):
    for name, F in others(mm, nn).items():
        bad = set(int(p) for p in pari.factor(pari.ellinit(pari.ellminimalmodel(F))[11])[0])
        wit = next((p for p in primes if p not in bad and p not in badE and int(pari.ellap(E, p)) != int(pari.ellap(F, p))), None)
        count += 1; ok &= wit is not None
        print('%-32s not isogenous to the route curve: a_p differs at p = %s' % (name, wit))
print('curves compared: %d' % count)
print('# matches' if ok else '# DIFFERS')

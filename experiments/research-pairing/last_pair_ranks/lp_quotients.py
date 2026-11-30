#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

The elliptic quotients over Q of the curve of solutions of the last pair, with multiplicities and rank bounds.
Experiment, not counted.  Every rank bound here is "computed (PARI)": ellrank (efforts 1 to 4), least upper bound over
the isogeny class; the lower bound printed is 1 when PARI returns a point of infinite order on a curve of the class,
else 0 (only this is printed, not the points).

    python3 -I experiments/research-pairing/last_pair_ranks/lp_quotients.py          (from the repository root, under a minute)

W (genus 9; LAST_PAIR.md Theorem B) is a double cover of X: u^2 = F0 F8, v^2 = GL GU (genus 5), and
Jac(W) ~ Jac(X) x E1^2 x E2^2 over Q (LP.md section 3).  Jac(X) ~ five elliptic curves, the Jacobians of
  Ea: y^2 = F0 F8 (t),   Eb: y^2 = GL GU (t),
  Ec: y^2 = (m^2 + n^2 T)(n^2 + m^2 T) K(T),  T = t^2,        K(T) = 4 S^2 (T + 1)^2 - 64 m^2 n^2 T  (= GL GU),
  Ed: y^2 = (m^2 n^2 z^2 + D^2)(4 S^2 z^2 - 64 m^2 n^2),  z = t + 1/t,
  Ee: y^2 = (m^2 n^2 z^2 + S^2)(4 S^2 z^2 + 16 D^2),      z = t - 1/t      (S = m^2 + n^2, D = m^2 - n^2).
The identities behind Ec, Ed, Ee are checked below at 9 rational values of t (degree 8: enough).
The partner map t -> (t + 1)/(t - 1) is an isomorphism over Q between the curves of the two ratios, so the list is
computed for (627,364) and compared with the list for (991,263).
"""
import sys, pathlib
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9, silent=True)
OK = True
def forms(m, n, t):
    S = m * m + n * n
    return (m * m + n * n * t * t, n * n + m * m * t * t,
            (m + n) ** 2 * (t - 1) ** 2 + (m - n) ** 2 * (t + 1) ** 2, (m - n) ** 2 * (t - 1) ** 2 + (m + n) ** 2 * (t + 1) ** 2)
def quartics(m, n):
    S, D = m * m + n * n, m * m - n * n
    x = pari('x')
    return {'Ea  y^2 = F0 F8': (m * m + n * n * x**2) * (n * n + m * m * x**2),
            'Eb  y^2 = GL GU': 4 * S * S * (x**2 + 1)**2 - 64 * m * m * n * n * x**2,
            'Ec  (T = t^2)': (m * m + n * n * x) * (n * n + m * m * x) * (4 * S * S * (x + 1)**2 - 64 * m * m * n * n * x),
            'Ed  (z = t + 1/t)': (m * m * n * n * x**2 + D * D) * (4 * S * S * x**2 - 64 * m * m * n * n),
            'Ee  (z = t - 1/t)': (m * m * n * n * x**2 + S * S) * (4 * S * S * x**2 + 16 * D * D)}
def check_identities(m, n):
    global OK
    S, D = m * m + n * n, m * m - n * n
    for k in range(2, 11):
        t = Fr(k, 3); F0, F8, GL, GU = forms(m, n, t); P = F0 * F8 * GL * GU
        T = t * t; z = t + 1 / t; w = t - 1 / t
        c = (m * m + n * n * T) * (n * n + m * m * T) * (4 * S * S * (T + 1) ** 2 - 64 * m * m * n * n * T)
        d = (m * m * n * n * z * z + D * D) * (4 * S * S * z * z - 64 * m * m * n * n) * t ** 4
        e = (m * m * n * n * w * w + S * S) * (4 * S * S * w * w + 16 * D * D) * t ** 4
        if not (P == c == d == e): OK = False; print('identity fails', m, n, t)
def data(q):
    E = pari.ellinit(pari.ellfromeqn(pari('y')**2 - q)); E = pari.ellminimalmodel(E)
    N = pari.ellglobalred(E)[0]
    iso = pari.ellisomat(E, 0, 1)[0]
    hi = 10**9; lo = 0
    for F in iso:
        for eff in (1, 2, 3, 4):
            r = pari.ellrank(pari.ellinit(F), eff); hi = min(hi, int(r[1])); lo = max(lo, len(r[3]))
            if lo >= 1: break
    return dict(ai=[int(E[i]) for i in range(5)], N=int(N), w=int(pari.ellrootno(E)), tors=[int(v) for v in pari.elltors(E)[1]], lo=lo, hi=hi,
                cls=sorted(tuple(int(v) for v in pari.ellminimalmodel(pari.ellinit(F))[:5]) for F in iso))
res = {}
for (m, n) in ((627, 364), (991, 263)):
    check_identities(m, n)
    print('=== (%d,%d): the five elliptic factors of Jac(X), each with multiplicity 1 in Jac(W)' % (m, n))
    for name, q in quartics(m, n).items():
        d = data(q); res[(m, n, name[:2])] = d
        print('  %-18s minimal model %s' % (name, d['ai']))
        print('  %-18s conductor about 10^%d, torsion %s, root number %+d; %d <= rank <= %d;'
              ' rank 0 (= rank < multiplicity): %s'
              % ('', len(str(d['N'])) - 1, d['tors'], d['w'], min(d['lo'], 1), d['hi'], 'excluded by a point of infinite order' if d['lo'] >= 1 else 'not excluded by a point (root number %+d)' % d['w']))
print('=== the same five isogeny classes at both ratios (as sets of minimal models)?')
A = sorted(tuple(res[(627, 364, k)]['cls']) for k in ('Ea', 'Eb', 'Ec', 'Ed', 'Ee'))
B = sorted(tuple(res[(991, 263, k)]['cls']) for k in ('Ea', 'Eb', 'Ec', 'Ed', 'Ee'))
print('  ', A == B)
if A != B: OK = False
print('# matches' if OK else '# DIFFERS')

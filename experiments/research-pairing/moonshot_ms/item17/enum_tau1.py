# Written by an AI model (ms), not read by a person.
# Round 11, item 2: exact enumeration for E_tau1 at (12204,9853) to a <= A (default 150), as item16/dm_margin.py:
# all aG + T (T torsion), X/c3 = s^2 a rational square, t = (1+s)/(1-s); plus the relation-polynomial roots
# (T'' = O: X^2 = c3^2; T'' = (e,0): e X^2 + (K - e^2 - c3^2) X + c3^2 e = 0, K = f'(e)), all exact.
import sys, math, json, cypari2
from fractions import Fraction as Fr
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
A = int(sys.argv[1]) if len(sys.argv) > 1 else 150
m, n = 12204, 9853
ainv = [0, 215976665156335779422772284, 0, 14160586635749925734109996300793290353878184428310000,
        18564586543582536606729702917018924145059681440728466820420374095015625000000]
c3 = 117785266752999111999722500
G = [142330026351460928803960900, 3048369989614926591076525457540007724800]
E = pari.ellinit(ainv); T = [pari('[0]')] + list(pari.elltors(E)[2])
def sq(q): return q >= 0 and math.isqrt(q.numerator)**2 == q.numerator and math.isqrt(q.denominator)**2 == q.denominator
def fr(z): return Fr(int(pari.numerator(z)), int(pari.denominator(z)))
cand = set(); P = pari('[0]')
for k in range(A + 1):
    for Tp in T:
        Q = pari.elladd(E, P, Tp)
        if len(Q) == 2: cand.add(fr(Q[0]))
    P = pari.elladd(E, P, G)
x = pari('x'); a2, a4 = ainv[1], ainv[3]
roots = [fr(r) for r in pari.nfroots(None, x**2 - c3**2)]
for Tp in T[1:]:
    e = Tp[0]; K = 3*e**2 + 2*a2*e + a4
    roots += [fr(r) for r in pari.nfroots(None, e*x**2 + (K - e**2 - c3**2)*x + c3**2*e)]
cand |= set(roots)
ts = set()
for X in cand:
    w = X / c3
    if sq(w):
        r = Fr(math.isqrt(w.numerator), math.isqrt(w.denominator))
        for sv in {r, -r}:
            if sv != 1: ts.add((1 + sv) / (1 - sv))
def forms(t):
    S = m*m + n*n
    return [m*m + n*n*t*t, n*n + m*m*t*t, (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2, (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, 2*S*(t*t+1)]
on_D = sorted(str(t) for t in ts if sq(forms(t)[0]*forms(t)[1]*forms(t)[2]) and sq(forms(t)[0]*forms(t)[1]*forms(t)[3]))
print(json.dumps(dict(A=A, ncand=len(cand), t_from_candidates=sorted(str(t) for t in ts), t_on_D_08L_x_08U=on_D,
                      all_five_square=sorted(str(t) for t in ts if all(sq(v) for v in forms(t))),
                      direct_pm1={str(t): [sq(v) for v in forms(Fr(t))] for t in (1, -1)})), flush=True)

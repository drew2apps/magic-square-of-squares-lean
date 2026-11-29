"""Written by an AI model, not read by a person.

Task (A), controls with real squares.  A partial configuration is: centre e^2, two full lines e^2 +- a, e^2 +- b
(four squares) and ONE more square e^2 + eps*c with c = a + s*b (s, eps = +-1), all of a, b, c nonzero.  It must give a
rational point of the partial cover {xi = sq, d(xi+1) = sq, A xi + B = sq} (genus 1, covering E1) or the same with
B xi + A (covering E2), for the P attached to the pair of lines, and its image on Y^2 = X(X+dA)(X+dB) must be a
rational point in the prescribed class; the engine must report that class in the 2-Selmer group and not killed.
Sources: Bremner's square (centre 425^2) and an exhaustive search over all centres e <= EMAX.
Run from the repository root:  python3 -I experiments/research-pairing/hourglass_four_forms/a_controls.py
"""
import sys, pathlib
from fractions import Fraction as Fr
from math import isqrt, gcd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dplib import gmul, gconj, gnorm, issq, issq_q, ABd, sqf, Curve, sorted_class, trivial_xi

EMAX = 12000
ok = True

def lines_of(e):
    """all Gaussian integers (r, s), r > s > 0, r^2 + s^2 = e^2; the line is x = 2rs"""
    out = []
    for s in range(1, isqrt(e*e//2)+1):
        r2 = e*e-s*s; r = isqrt(r2)
        if r*r == r2 and r > s: out.append((r, s))
    return out

def qmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def attach(e, Ga, Gb):
    """P = 1 + Ga*Gb/e^2, Q = Ga/P (rational Gaussian numbers) with Ga = PQ, Gb = P conj(Q)"""
    z = gmul(Ga, Gb); P = (Fr(z[0], e*e)+1, Fr(z[1], e*e)); nP = P[0]**2+P[1]**2
    Q = qmul((Fr(Ga[0]), Fr(Ga[1])), (P[0]/nP, -P[1]/nP))
    assert qmul(P, Q) == Ga and qmul(P, (Q[0], -Q[1])) == Gb
    den = P[0].denominator*P[1].denominator//gcd(P[0].denominator, P[1].denominator)
    Pi = (int(P[0]*den), int(P[1]*den)); g = gcd(Pi[0], Pi[1]); Pi = (Pi[0]//g, Pi[1]//g)
    return Pi, Q

def cls_of(x):
    x = Fr(x); return sqf(x.numerator*x.denominator)

configs = []          # (e, a, b, s, eps)
# Bremner's square: centre 425^2, full lines 97104 (289^2, 527^2) and 138600 (205^2, 565^2), and 373^2 = 425^2 + (a - b)
configs.append((425, 97104, 138600, -1, +1, 'Bremner'))
for e in range(5, EMAX+1):
    f = e; good = True
    q = 2
    while q*q <= f:
        if f % q == 0:
            if q % 4 != 1: good = False; break
            while f % q == 0: f //= q
        q += 1
    if not good or (f > 1 and f % 4 != 1): continue
    L = lines_of(e)
    if len(L) < 2: continue
    xs = [2*r*s for r, s in L]
    for i in range(len(xs)):
        for j in range(len(xs)):
            if i == j: continue
            a, b = xs[i], xs[j]
            for s in (1, -1):
                if s == 1 and i > j: continue          # a + b symmetric
                c = a+s*b
                if c == 0: continue
                full = issq(e*e+c) and e*e-c >= 0 and issq(e*e-c)
                for eps in (1, -1):
                    v = e*e+eps*c
                    if v > 0 and issq(v):
                        configs.append((e, a, b, s, eps, 'full' if full else 'search'))

seen = set(); n = 0; nfull = 0; bad = 0; curves_seen = set(); rows = []
for (e, a, b, s, eps, src) in configs:
    key = (e, a, b, s, eps)
    if key in seen: continue
    seen.add(key)
    # Gaussian representatives with Im(G^2) = 2 r s = the line with its sign
    def rep(x):
        for r, t in lines_of(e):
            if 2*r*t == abs(x): return (r, t) if x > 0 else (r, -t)
        raise ValueError
    Ga = rep(a); Gb = rep(s*b)                 # c = a + (s*b): sum variant for the pair (a, s*b)
    assert 2*Ga[0]*Ga[1] == a and 2*Gb[0]*Gb[1] == s*b
    P, Q = attach(e, Ga, Gb)
    A, B, d = ABd(P)
    xi = (Q[0]/Q[1])**2
    c = a+s*b
    # with the integer primitive P the rational Q is rescaled; conditions are homogeneous
    c1 = issq_q(xi) and issq_q(d*(xi+1))
    plus = issq_q(A*xi+B); minus = issq_q(B*xi+A)
    want_plus = issq(e*e+c); want_minus = e*e-c >= 0 and issq(e*e-c)
    good = c1 and (plus == want_plus) and (minus == want_minus) and (plus or minus)
    # image on E1 = E2: Y^2 = X(X+dA)(X+dB)
    for use, M, Nn, clM in ((plus, A, B, sqf(A)), (minus, B, A, sqf(B))):
        if not use: continue
        X = d*M*xi
        good = good and issq_q(X*(X+d*M)*(X+d*Nn))
        cl = {0: cls_of(X), -d*M: cls_of(X+d*M), -d*Nn: cls_of(X+d*Nn)}
        good = good and cl == {0: sqf(d*M), -d*M: clM, -d*Nn: d}
        ee, cc = sorted_class((0, -d*A, -d*B), cl)
        C = Curve(ee)
        good = good and C.insel(cc) and (C.killed(cc) is False)
        curves_seen.add(ee)
    nontriv = xi not in trivial_xi(P)
    good = good and nontriv
    n += 1; nfull += (plus and minus); bad += (not good)
    rows.append((e, a, b, s, eps, src, P, str(xi), 'ok' if good else 'FAIL'))
for r in rows[:12]: print('config e=%d a=%d b=%d s=%+d eps=%+d (%s)  P=%s  xi=%s  %s' % r)
print('...')
print('partial configurations (centre <= %d, plus Bremner): %d distinct (e, a, b, s, eps); on %d distinct curves E1' % (EMAX, n, len(curves_seen)))
print('each gives a non-trivial rational point of the partial cover, in the prescribed class, class in Sel^2 and not killed: failures %d' % bad)
print('of these, configurations with BOTH e^2 + c and e^2 - c squares (a full hourglass): %d' % nfull)
ok = (bad == 0) and nfull == 0 and n > 1
print('# matches' if ok else '# DIFFERS')

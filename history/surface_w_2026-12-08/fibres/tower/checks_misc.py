# Written with Claude (an AI model). (1) swap identity Z1(tau,sigma) = Z3(sigma,tau), Z2 <-> Z4 on random Gaussian pairs;
# (2) forged classes: a few explicit non-degenerate tuples must be rejected on F_tau (they are, see output);
# (3) degenerate classes recomputed directly from the points (1,0), (0,1) with the class rule.
import random, sys
sys.path.insert(0, '.')
import fibre_selmer as F
def Zs(tau, sigma):
    T2, S2 = tau*tau, sigma*sigma
    s1, s2, t1, t2 = T2.real, T2.imag, S2.real, S2.imag
    Sc, Tc = S2.conjugate(), T2.conjugate()
    return (s1*S2 + s2*Sc, s1*S2 - s2*Sc, t1*T2 + t2*Tc, t1*T2 - t2*Tc)
bad = 0
for _ in range(1000):
    a, b = complex(random.randint(-9, 9), random.randint(-9, 9)), complex(random.randint(-9, 9), random.randint(-9, 9))
    z, w = Zs(a, b), Zs(b, a)
    bad += abs(z[0] - w[2]) + abs(z[1] - w[3]) + abs(z[2] - w[0]) + abs(z[3] - w[1]) > 1e-6
print('swap identity failures in 1000 random pairs:', bad)
from math import isqrt
def cls_point(fs, t1, t2):
    out = []
    for (A, B, C, D) in fs:
        X = A*t1 + B*t2; Y = C*t1 + D*t2; w = isqrt(X*X + Y*Y); assert w*w == X*X + Y*Y
        out.append(F.sqfree(w + X) if Y != 0 or X > 0 else F.sqfree(2*w))
    return tuple(out)
for (r, s) in [(2, 1), (8, 5), (13, 10)]:
    s1, s2, fs = F.forms(r, s)
    S = F.selmer(r, s)
    direct = sorted({cls_point(fs, 1, 0), cls_point(fs, 0, 1)})
    forged = [(1, 1, 1, 1, 1), (2, 2, 2, 2, 2), tuple(S['deg'][0][:4]) + (3 - S['deg'][0][4],), (S['deg'][0][1], S['deg'][0][0]) + tuple(S['deg'][0][2:])]
    print((r, s), 'direct degenerate classes == formula:', direct == S['deg'], '| forged rejected:', [f not in S['sel'] for f in forged])

"""Written by an AI model, not read by a person.

Exact integer checks of the identities behind statements 7G-F (three product forms) and 7G-W (four integers).
None of these identities assumes the relation: I = e1 x1 + e2 x2 + e3 x3 appears explicitly.
(A) near-corner support (k, l), (k, -l), (k-1, s(l-1)), s = +-1: for each pair of lines (a, b) Gaussian integers
    P, Q (explicit monomials) with G_a = P Q, G_b = P conj(Q), and
        x_a + x_b = 2 Im(P^2) Re(Q^2),      x_a - x_b = 2 Re(P^2) Im(Q^2).
(B) every support of shape 2a (interior) and 2b, k, l <= 3, all sign patterns:
        T0 = T1 + T2 + T3
        T0 T_a = 4 t^2 - e^4 + I (I - 2 X_b - 2 X_c),  t = Re(G_b conj G_c) if e_b e_c = +1 else Im(G_b conj G_c)
        T_a T_b = e^4 - 4 s^2 - I (I - 2 X_a - 2 X_b), s = Im(G_a G_b) if e_a e_b = +1 else Re(G_a G_b)
(C) the monomial form of the product S_p S_q for the two families of the residual list:
    2a, third line (k-j, l-h):  T0 T2 - I(I - 2X1 - 2X3) = p^(4k-2j) q^(4l-2h) (p^(2j) q^(2h) + 2 e3 Re(pi^(4j) sigma^(4h)))
    2b, lines (k,l), (k,-(l-h)), (-(k-j), l):  T2 T3 + I(I - 2X2 - 2X3) = -p^(4k-2j) q^(4l-2h) (p^(2j) q^(2h) - 2 e2 e3 Re(pi^(4j) sigma^(4h)))
Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_cones/web_identities.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from g7 import *
from hgfix import configs_2a, configs_2b, EPS

print("Written by an AI model, not read by a person.")
ok = True
PR = [5, 13, 17, 29, 37, 41]
def setup(p, q, cq, n):
    pi = gauss_prime(p); sg = gauss_prime(q)
    if cq: sg = gconj(sg)
    return powers(pi, n), powers(sg, n)

# ---------------- (A)
nA = 0; table = {}
for p in PR:
    for q in PR:
        if p == q: continue
        for cq in (0, 1):
            pw, sw = setup(p, q, cq, 16); cs = [gconj(x) for x in sw]
            for k in range(2, 5):
                for l in range(2, 5):
                    for s in (1, -1):
                        lines = [(k, l), (k, -l), (k-1, s*(l-1))]
                        Gs = [G(pw, sw, k, l, m, n) for m, n in lines]
                        xs = [gmul(g, g)[1] for g in Gs]
                        S = sw if s == 1 else cs      # sigma or conj(sigma): the third line's sigma-direction
                        Sb = cs if s == 1 else sw
                        PQ = {(0, 1): (pw[2*k], sw[2*l]),
                              (0, 2): (gmul(pw[2*k-1], sw[2*l-1]), gmul(pw[1], sw[1])) if s == 1 else (gmul(pw[2*k-1], sw[1]), gmul(pw[1], sw[2*l-1])),
                              (1, 2): (gmul(pw[2*k-1], cs[1]), gmul(pw[1], cs[2*l-1])) if s == 1 else (gmul(pw[2*k-1], cs[2*l-1]), gmul(pw[1], cs[1]))}
                        for (a, b), (P, Q) in PQ.items():
                            ok &= gmul(P, Q) == Gs[a] and gmul(P, gconj(Q)) == Gs[b]
                            P2 = gmul(P, P); Q2 = gmul(Q, Q)
                            ok &= xs[a] + xs[b] == 2*P2[1]*Q2[0] and xs[a] - xs[b] == 2*P2[0]*Q2[1]
                            nA += 1
print("(A) pairs of lines checked (primes, conjugate, k, l in 2..4, s, pair):", nA)
print("    sign table: the relation x1 + e2 x2 + e3 x3 = 0 in its three product forms, third line (k-1, s(l-1)):")
print("    (12) P = pi^(2k), Q = sigma^(2l):  e2 = +1: 2 Im(P^2) Re(Q^2) = -e3 x3;   e2 = -1: 2 Re(P^2) Im(Q^2) = -e3 x3")
print("    (13) s = +1: P = pi^(2k-1) sigma^(2l-1), Q = pi sigma;  s = -1: P = pi^(2k-1) sigma, Q = pi sigma^(2l-1):")
print("         e3 = +1: 2 Im(P^2) Re(Q^2) = -e2 x2;   e3 = -1: 2 Re(P^2) Im(Q^2) = -e2 x2")
print("    (23) s = +1: P = pi^(2k-1) conj(sigma), Q = pi conj(sigma)^(2l-1);  s = -1: P = pi^(2k-1) conj(sigma)^(2l-1), Q = pi conj(sigma):")
print("         e2 e3 = +1: 2 Im(P^2) Re(Q^2) = -e2 x1;   e2 e3 = -1: 2 Re(P^2) Im(Q^2) = -e2 x1")

# ---------------- (B), (C)
nB = 0; nC = 0
for p in PR[:4]:
    for q in PR[:4]:
        if p == q: continue
        for cq in (0, 1):
            pw, sw = setup(p, q, cq, 12)
            for k in range(1, 4):
                for l in range(1, 4):
                    e4 = p**(4*k)*q**(4*l)
                    cfgs = [c for c in configs_2a(k, l) if abs(c[2][0]) < k and abs(c[2][1]) < l] + configs_2b(k, l)
                    for lines in cfgs:
                        Gs = [G(pw, sw, k, l, m, n) for m, n in lines]
                        for eps in EPS:
                            I, T0, T, X, Y = four_integers(pw, sw, k, l, lines, eps)
                            ok &= T0 == sum(T)
                            for a in range(3):
                                b, c = [i for i in range(3) if i != a]
                                gg = gmul(Gs[b], gconj(Gs[c])); t = gg[0] if eps[b]*eps[c] == 1 else gg[1]
                                ok &= T0*T[a] == 4*t*t - e4 + I*(I - 2*X[b] - 2*X[c])
                                gg = gmul(Gs[b], Gs[c]); s_ = gg[1] if eps[b]*eps[c] == 1 else gg[0]
                                ok &= T[b]*T[c] == e4 - 4*s_*s_ - I*(I - 2*X[b] - 2*X[c])
                            nB += 1
                            (m, n) = lines[2]
                            if lines[1] == (k, -l) and m > 0 and n > 0:
                                j, h = k - m, l - n
                                mono = gmul(pw[4*j], sw[4*h])[0]
                                ok &= T0*T[1] - I*(I - 2*X[0] - 2*X[2]) == p**(4*k-2*j)*q**(4*l-2*h)*(p**(2*j)*q**(2*h) + 2*eps[2]*mono)
                                nC += 1
                            if lines[1][0] == k and lines[1][1] < 0 and lines[2][1] == l and lines[2][0] < 0 and abs(lines[1][1]) < l:
                                h = l + lines[1][1]; j = k + lines[2][0]
                                mono = gmul(pw[4*j], sw[4*h])[0]
                                ok &= T[1]*T[2] + I*(I - 2*X[1] - 2*X[2]) == -p**(4*k-2*j)*q**(4*l-2*h)*(p**(2*j)*q**(2*h) - 2*eps[1]*eps[2]*mono)
                                nC += 1
print("(B) (support, sign pattern, primes, conjugate) cases with all 7 identities:", nB)
print("(C) cases of the monomial form of S_p S_q:", nC)
print("all identities hold:", ok)
print("# matches" if ok else "# DIFFERS")

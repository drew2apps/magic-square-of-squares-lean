# Written with Claude (an AI model). Tier D. Check (i) the genus-2 pieces split: #C_S(F_p) = p + 1 - a_p(E') - a_p(E'')
# for S of size 3; (ii) E'_1234 over Q(i) is the base change of Jac(D), D: y^2 = (c/2)(s1^2X^2+s2^2)(bX+a)(aX-b).
import sys, random
sys.path.insert(0, '.')
from qiq_lib import *
random.seed(11)
def legendre(v, p):
    v %= p
    return 0 if v == 0 else (1 if pow(v, (p-1)//2, p) == 1 else -1)
def redK(z, p, root):
    L = pari.lift(z); c0 = pari.polcoef(L, 0); c1 = pari.polcoef(L, 1)
    return int((c0 + c1*root) % p)
def count_hyper(coeffs, p):
    """#C(F_p) for y^2 = F(x), F given by coefficient list (deg 2g+2), smooth model, points at infinity included."""
    deg = len(coeffs) - 1
    tot = 0
    for x in range(p):
        v = sum(c * pow(x, k, p) for k, c in enumerate(coeffs)) % p
        tot += 1 + legendre(v, p)
    lead = coeffs[-1] % p
    if deg % 2 == 0: tot += 1 + legendre(lead, p)
    else: tot += 1
    return tot
def ap_curve_X(coeffsX, p):
    """a_p of genus-1 curve y^2 = F(X) (deg 3 or 4) over F_p: p + 1 - #."""
    return p + 1 - count_hyper(coeffsX, p)
bad = 0; tested = 0; bad2 = 0; tested2 = 0
for it in range(6):
    while True:
        r, s = random.randint(2, 40), random.randint(1, 39)
        if r > s and (r - s) % 2 and gcd(r, s) == 1: break
    c = random.choice([1, 7, 17, 23])
    Z = forms_tau((r, s))
    T = fibre_data(r, s)
    for p in [13, 17, 29, 37, 41, 53]:
        if (T['m'] * T['a'] * T['b'] * T['N'] * c) % p == 0: continue
        root = int(pari.lift(pari.sqrt(pari.Mod(-1, p))))
        lin = {j: (redK(Z[j][0], p, root), redK(Z[j][1], p, root)) for j in Z}   # Zj(X) = u X + v
        def polyX(S, extraX=False):
            P = [c % p]
            for j in S:
                u, v = lin[j]; P2 = [0]*(len(P)+1)
                for k, cc in enumerate(P): P2[k] = (P2[k] + cc*v) % p; P2[k+1] = (P2[k+1] + cc*u) % p
                P = P2
            if extraX: P = [0] + P
            return P
        for S in [(1,2,3),(1,2,4),(1,3,4),(2,3,4)]:
            PX = polyX(S)                       # cubic in X
            Px = [0]*(2*len(PX)-1)
            for k, cc in enumerate(PX): Px[2*k] = cc   # in x = sqrt X
            nC = count_hyper(Px, p)
            pred = p + 1 - ap_curve_X(PX, p) - ap_curve_X(polyX(S, True), p)
            tested += 1
            if nC != pred: bad += 1
        # E'_1234 base change check: a_p of y^2 = c Z1Z2Z3Z4(X) over F_p vs a_p of Jac D over Q at p
        PX = polyX((1,2,3,4))
        Ej = jac_quartic_Q(quartic_Q_1234((r, s), c))
        if int(pari.ellap(Ej, p)) != ap_curve_X(PX, p): bad2 += 1
        tested2 += 1
print('genus-2 pieces: #C_S(F_p) = p+1-a_p(E\'_S)-a_p(E\'\'_S):', tested, 'tests,', bad, 'mismatches')
print('E\'_1234 = base change of Jac D:', tested2, 'tests,', bad2, 'mismatches')

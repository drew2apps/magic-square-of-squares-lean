# Written with Claude (an AI model). Tier D. Level-2 classes on the twist V_T, T = (p,1,1,1) (exact classes in Q*/Q*^2).
# Points of V with centre e = 1 are given by the nine roots z1..z9. Circle pairs (x, y):
#   a = (z2, z8) middle column, b = (z4, z6) middle row, d = (z9, z1) diagonal, e = (z7, z3) antidiagonal.
# eta = ((x+y) + i(y-x))/2, c(eta) = 2 + x + y (Kummer class of the circle point; c(-1) = 1, c(i) = 2).
# Twist V^(T): c_k in t_k Q_v*^2 EXACTLY, after the sign normalisation x -> -x (which multiplies c_k by 2 mod squares).
# Level 2: for k = b, d, e (t_k = 1): eta_k = mu_k^2, mu_k = (1+eta_k)/w_k, w_k = sqrt(c_k), and u_k = c(mu_k) = 2 + w_k.
#          for k = a (t_a = p): eta' = eta_a * conj(pi)^2 / p (pi = X + iY fixed, X^2 + Y^2 = p), c(eta') is a square,
#          u_a = 2 + sqrt(c(eta')),  c(eta') = 2 + 2 (Re_a (X^2 - Y^2) + 2 Im_a X Y) / p.
# u_k is well defined in Q*/<Q*^2, 2> (eta -> -eta gives mu -> i mu, u -> 2u; mu -> -mu gives u).
import sys
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9) if False else None

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def is_zero(x, l, prec):
    return x == 0 or int(pari.valuation(x, l)) >= prec - 12

def magic_ok(z, l, prec):
    sq = [w**2 for w in z]
    s0 = sum(sq[i] for i in LINES[0])
    return all(is_zero(sum(sq[i] for i in L) - s0, l, prec) for L in LINES) and is_zero(s0 - 3*sq[4], l, prec)

def cls(x, l):
    """class of x in Q_l*/<Q_l*^2, 2>: string. odd l = 1,7 mod 8: v%2 and Legendre; l = 3,5 mod 8: v%2 only; l = 2: odd part mod 8."""
    v = int(pari.valuation(x, l)); u = x / pari(l)**v
    if l == 2:
        if int(pari.padicprec(u, 2)) < 3: return '?'
        return str(int(pari.lift(pari.Mod(pari.truncate(u), 8))))
    if l % 8 in (3, 5): return 'p' if v % 2 else '1'
    chi = int(pari.kronecker(int(pari.lift(pari.Mod(pari.truncate(u), l))), l))
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'

def sqcls(x, l):
    """class in Q_l*/Q_l*^2 (finer: keeps the factor 2)."""
    v = int(pari.valuation(x, l)); u = x / pari(l)**v
    if l == 2:
        if int(pari.padicprec(u, 2)) < 3: return '?'
        return ('2*' if v % 2 else '') + str(int(pari.lift(pari.Mod(pari.truncate(u), 8))))
    chi = int(pari.kronecker(int(pari.lift(pari.Mod(pari.truncate(u), l))), l))
    return ('p' if v % 2 else '') + ('e' if chi == -1 else '') or '1'

def two_sqrt_pi(p):
    for X in range(1, int(p**0.5) + 2, 2):
        Y2 = p - X*X
        if Y2 > 0:
            Y = int(round(Y2**0.5))
            if Y*Y == Y2: return X, Y
    raise ValueError

def level2(z, l, p, XY, variants=False):
    """z = (z1..z9) l-adic with z5 = 1. Returns list of (u-tuple of class strings) over the sign-normalised variants
    that lie in V^(T), T = (p,1,1,1) exact; [] if the point is not in V^(T)(Q_l)."""
    z1, z2, z3, z4, z5, z6, z7, z8, z9 = z
    X, Y = XY
    pairs = [(z2, z8), (z4, z6), (z9, z1), (z7, z3)]
    tk = [pari(p), pari(1), pari(1), pari(1)]
    per = []
    for k, (x, y) in enumerate(pairs):
        opts = []
        for (xx, yy) in ((x, y), (-x, y)):
            c = 2 + xx + yy
            if c == 0 or not pari.issquare(c / tk[k]): continue
            if k == 0:
                Re, Im = (xx + yy)/2, (yy - xx)/2
                cp = 2 + 2*(Re*(X*X - Y*Y) + 2*Im*X*Y)/p
                if cp == 0 or not pari.issquare(cp): return None   # should not happen (c(eta') = c_a p mod squares)
                w = pari.sqrt(cp)
            else:
                w = pari.sqrt(c)
            u = 2 + w
            if u == 0 or int(pari.valuation(u, l)) > int(pari.valuation(2 - w, l)) + 30: u = 2 - w
            opts.append(cls(u, l))
        if not opts: return []
        per.append(sorted(set(opts)))
    out = []
    for a in per[0]:
        for b in per[1]:
            for d in per[2]:
                for e in per[3]:
                    out.append((a, b, d, e))
    return out

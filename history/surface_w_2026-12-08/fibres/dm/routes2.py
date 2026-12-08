# Written with Claude (an AI model). Four more elliptic curves with two maps from F_tau, from the genus-2 quotients
# C134: y^2 = C1 C3 C4 and C234 (swapped by x -> 1/x), and C123, C124 (swapped by x -> -x). Each pair is y^2 = R(v^2)
# and y^2 = v^6 R(1/v^2) in a coordinate v (v = x for C134/C234; v = u = (x-1)/(x+1) for C123/C124, where
# x -> -x becomes u -> 1/u). Curves: 'cubic' y^2 = R(T) (maps T = v^2 and T = 1/v^2) and 'quartic' w^2 = T R(T)
# (w = v y; maps T = v^2, 1/v^2), both put in the form Y^2 = X^3 + a2 X^2 + a4 X + a6 with X1 * X2 = c^2.
from fractions import Fraction as Fr
from routes import params, five
def Rpoly(fam, r, s):
    s1, s2, A, B, N, M = params(r, s)
    if fam == 'p':   # C1 * C3 * C4 at x^2 = T: (A^2 T + B^2)(N^2 (T+1)^2 - 4 M^2 T)
        q = [N * N, 2 * N * N - 4 * M * M, N * N]; l = [B * B, A * A]
    else:            # C1 C2 C3 (1-u)^6 / 16 at u^2 = U: (N^2 (1+U)^2 - 16 s1^2 s2^2 U)(s1^2 + s2^2 U)
        q = [N * N, 2 * N * N - 16 * s1 * s1 * s2 * s2, N * N]; l = [s1 * s1, s2 * s2]
    R = [q[0] * l[0], q[0] * l[1] + q[1] * l[0], q[1] * l[1] + q[2] * l[0], q[2] * l[1]]   # R[i] = coeff of T^i
    return R
def route2(name, r, s):
    fam, kind = name[1], name[2]          # names: Epc, Epq, Euc, Euq
    d, c1, b, a = Rpoly(fam, r, s)        # R = a T^3 + b T^2 + c1 T + d
    if kind == 'c':   # y^2 = R(T); X = a T, Y = a y: Y^2 = X^3 + b X^2 + a c1 X + a^2 d; X1 = a v^2, X2 = a / v^2
        ai = (b, a * c1, a * a * d); c = a; tmap = 'v'
    else:             # w^2 = T R(T); S = 1/T, X = d S, Y = d w S^2: Y^2 = X^3 + c1 X^2 + b d X + a d^2; X1 = d / v^2
        ai = (c1, b * d, a * d * d); c = d; tmap = 'inv'
    vx = 'x' if fam == 'p' else 'u'
    src = [(0, 2, 3), (1, 2, 3)] if fam == 'p' else [(0, 1, 2), (0, 1, 3)]
    return dict(ainv=ai, c=c, tmap=tmap, vx=vx, src=src, R=(d, c1, b, a))
def t_to_x(t, rt):
    """route coordinate t (X1 = c t^2) -> x (Fraction or None = infinity)"""
    if t is None: v = Fr(0) if rt['tmap'] == 'inv' else None
    elif rt['tmap'] == 'inv': v = None if t == 0 else 1 / t
    else: v = t
    if rt['vx'] == 'x': return v
    if v is None: return Fr(-1)          # u = infinity <-> x = -1
    if v == 1: return None
    return (1 + v) / (1 - v)

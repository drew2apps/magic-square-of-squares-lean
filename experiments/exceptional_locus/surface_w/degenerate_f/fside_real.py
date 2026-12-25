# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# reality test on one fibre: which alpha*G_f + T (alpha in a box, T in E[2]) have |x_D| = 1 on D_f: 2v^2 = b^2 + a^2 x^4.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import sys; sys.path.insert(0, '.')
from fside import *
def setup_inv(r, s):
    d, EW, ES, R = setup(r, s)
    a, b, N = d['a'], d['b'], d['N']
    A = 2*a*a; B = 4*A; C = 6*A; D = 4*A; q = 2*N
    a1 = pari(D)/q; a2 = C - pari(D)**2/(4*q*q); a3 = 2*q*B
    b2 = a1*a1 + 4*a2
    def xD(P):
        if len(P) == 1: return pari(1)
        X = (P[0] - 3*b2)/36; Y = (P[1]/108 - a1*X - a3)/2
        Nu = 2*q*(X + C) - pari(D)**2/(2*q)
        if pari.lift(Y) == 0 and pari.lift(Nu) == 0:
            return 1 + (X*D/(2*q*q) + B)/(X*X/(4*q*q) - A)   # Washington's 0/0 branch (as in review_r3c r_box16.py)
        return 1 + Nu/Y
    return d, ES, R, xD
if __name__ == '__main__':
    r, s, K = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    d, ES, R, xD = setup_inv(r, s)
    G = R(I, 2*d['N']); m = pari.sqrtint(-ES[3]); Ts = [[0], [0, 0], [m, 0], [-m, 0]]
    # sanity: xD inverts R on degenerate points
    for k in range(1, 4):
        for sg in (1, -1):
            assert pari.lift(xD(R(I**k, sg*2*d['N'])) - I**k) == 0
    real = []
    for x in range(-K, K+1):
        for y in range(-K, K+1):
            for j, T in enumerate(Ts):
                P = lin(ES, (x, y), G, T); z = xD(P)
                if z is None: real.append((x, y, j, 'branch')); continue
                if pari.lift(z*conjz(z) - 1) == 0: real.append((x, y, j))
    print(r, s, d, 'real candidates:', real)

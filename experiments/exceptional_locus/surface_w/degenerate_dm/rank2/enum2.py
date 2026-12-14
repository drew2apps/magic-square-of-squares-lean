# Written with Claude (an AI model). Tier D.
# Enumeration of ALL delta in Z[i]^2 with |delta^T M delta| <= Cb and |delta_2| < Bmax (sup over both coords also
# reported), M real positive definite 2x2.  Complete by the elementary lemma:
#   B(delta) = m11 (d1 - l+ d2)(d1 - l- d2),  (d1 - l- d2) - (d1 - l+ d2) = (l+ - l-) d2,  |l+ - l-| = 2 sqrt(det)/m11
#   => |d2| * min_pm |d1 - l_pm d2| <= Cb / sqrt(det)  =: K     (and d2 = 0 => m11 |d1|^2 <= Cb).
# For each dyadic shell 2^j <= |d2| < 2^(j+1) the solutions lie in the ellipsoid
#   F_j(d) = K |d2|^2 / 4^j + 4^j |d1 - l d2|^2 / K <= 5K  (K replaced by max(K, 1)),
# enumerated with PARI qfminim (Fincke-Pohst), then filtered exactly at high precision. Also a brute-force check.
# Release 0.9.2 (R092): the enumeration of the thin set to a bound on |gamma2|. Supports the LEDGER row "Searches and
# censuses of W" (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run
# from this folder.
import sys, math, json
sys.path.insert(0, '.')
import cypari2
P = cypari2.Pari()

BITS = [64]
def setprec(d):
    P.set_real_precision(d); BITS[0] = int(d*3.33) + 64

def lambdas(M):
    m11, m12, m22 = M[0][0], M[0][1], M[1][1]
    det = m11*m22 - m12*m12
    sd = P.sqrt(det, precision=BITS[0])
    I = P('I')
    return [(-m12 + I*sd)/m11, (-m12 - I*sd)/m11], det

def Bval(M, d):
    d1, d2 = d
    return M[0][0]*d1*d1 + 2*M[0][1]*d1*d2 + M[1][1]*d2*d2

def enumerate_shells(M, Cb, log2B, digits=None):
    """all delta (as tuples of 4 ints x1,y1,x2,y2) with |B| <= Cb, 1 <= |d2| < 2^(log2B+1); plus d2 = 0 ones."""
    lams, det = lambdas(M)
    Kp = Cb/P.sqrt(det, precision=BITS[0]); K = float(Kp)
    Kf = P(max(int(K*10**6) + 1, 10**6))/10**6   # exact rational >= max(K, 1)
    sols = set(); npts = 0
    for lam in lams:
        lr, li = P.real(lam), P.imag(lam)
        for j in range(0, log2B + 1):
            a = P(4)**j/Kf; b = Kf/P(4)**j
            sa = P.sqrt(a, precision=BITS[0]); sb = P.sqrt(b, precision=BITS[0])
            # rows: u1 = sa (x1 - lr x2 + li y2), u2 = sa (y1 - li x2 - lr y2), u3 = sb x2, u4 = sb y2
            L = P.matrix(4, 4, [sa, 0, -sa*lr, sa*li,
                                0, sa, -sa*li, -sa*lr,
                                0, 0, sb, 0,
                                0, 0, 0, sb])
            G = P.mattranspose(L)*L
            res = P.qfminim(G, 5*Kf*(1 + P('1e-20')), None, 2)
            V = res[2]
            npts += int(res[0])
            for c in range(int(P.matsize(V)[1])):
                v = [int(V[i][c]) if False else int(P.component(P.component(V, c+1), i+1)) for i in range(4)]
                for sg in (1, -1):
                    w = tuple(sg*x for x in v)
                    d = (w[0] + w[1]*P('I'), w[2] + w[3]*P('I'))
                    if abs(Bval(M, d)) <= Cb: sols.add(w)
    # d2 = 0
    R = int(math.isqrt(int(float(Cb/M[0][0])) + 1)) + 1
    for x in range(-R, R+1):
        for y in range(-R, R+1):
            if (x, y) != (0, 0) and (x*x + y*y)*M[0][0] <= Cb: sols.add((x, y, 0, 0))
    return sols, npts, K

def brute(M, Cb, box):
    """all delta with |B| <= Cb and all four integer coordinates in [-box, box], by the disc argument:
    for fixed d2, |B| <= Cb forces min_pm |d1 - l_pm d2| <= sqrt(Cb/m11)."""
    import numpy as np
    lams, det = lambdas(M)
    m11 = float(M[0][0]); m12 = float(M[0][1]); m22 = float(M[1][1]); C = float(Cb)
    rad = math.sqrt(C/m11) + 1e-9
    L = [complex(float(P.real(l)), float(P.imag(l))) for l in lams]
    sols = set(); ir = int(rad) + 2
    off = np.array([(u, v) for u in range(-ir, ir+1) for v in range(-ir, ir+1)])
    for x2 in range(-box, box+1):
        for y2 in range(-box, box+1):
            d2 = complex(x2, y2)
            for l in L:
                c = l*d2
                cx, cy = round(c.real), round(c.imag)
                X1 = cx + off[:, 0]; Y1 = cy + off[:, 1]
                d1 = X1 + 1j*Y1
                Bv = m11*d1*d1 + 2*m12*d1*d2 + m22*d2*d2
                ok = (np.abs(Bv) <= C*(1 + 1e-12)) & (np.abs(X1) <= box) & (np.abs(Y1) <= box)
                for x1, y1 in zip(X1[ok], Y1[ok]):
                    if (x1, y1, x2, y2) != (0, 0, 0, 0): sols.add((int(x1), int(y1), x2, y2))
    return sols

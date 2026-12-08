# Written with Claude (an AI model). Tier D.
# Core objects for rank-2 fibres: quartic D (e0-model), S over Q(i), E_n over Q, Z-basis P1, P2 of E_n(Q),
# their images Q1, Q2 on S, the Z[i]-lattice of S(Q(i)), G (image of the degenerate point x = i, +), kappa,
# the Gram matrix M (PARI normalisation over Q, = absolute; PARI over nfinit(w^2+1) returns 2x and is halved here).
# Model code (build, toS_from_En, iS, xD_from_S, S_from_D) is copied from next/push3/cm1/step1.py (read-only source),
# only the PARI stack size is changed.
# Release 0.9.2 (R092): the rank-2 identity 4(Psi1 + i Psi_i) = conj(mu) gamma^T M gamma and the curve arithmetic.
# Supports the LEDGER row "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import cypari2, math, json, sys
pari = cypari2.Pari(); pari.allocatemem(12*10**8)
P = pari
nf = P('nfinit(w^2+1)')
W = P('Mod(w, w^2+1)')

def build(r, s):
    s1, s2 = r*r - s*s, 2*r*s
    ab = s1*s1 - s2*s2
    e0 = int(P.core(abs(ab)))
    k = int(math.isqrt(abs(ab)//e0)); assert k*k*e0 == abs(ab)
    eps = 1 if ab > 0 else -1
    n = s1*s2*ab
    ap = -e0*s2*s2
    A4, B, C, D = ap, 4*ap, 6*ap, 4*ap
    q = P(e0*k) if eps == 1 else e0*k*W
    a1 = P(D)/q; a2 = C - P(D)**2/(4*q**2); a3 = 2*q*B; a4 = -4*q**2*A4; a6 = a2*a4
    EW = P.ellinit([a1, a2, a3, a4, a6], nf)
    b2 = a1**2 + 4*a2
    rr = -b2/12; ss = -a1/2; tt = -(a3 + rr*a1)/2
    chg = [1, rr, ss, tt]
    S = P.ellchangecurve(EW, chg)
    Acoef = S[3]; assert S[0] == 0 and S[1] == 0 and S[2] == 0 and S[4] == 0, S[:5]
    En = P.ellinit([0, 0, 0, -n*n, 0])
    ratio = Acoef / (-n*n)
    roots = P.nfroots(nf, P('x^4') - P.lift(ratio))
    return dict(r=r, s=s, s1=s1, s2=s2, ab=ab, e0=e0, k=k, eps=eps, n=n, q=q, C=C, D=D, EW=EW, chg=chg, S=S,
                En=En, A=Acoef, roots=roots, ratio=ratio, a=[a1, a2, a3, a4, a6])

def toS_from_En(pt, lam):
    if len(pt) == 1: return pt
    return [lam**2*pt[0], lam**3*pt[1]]

def iS(pt):
    if len(pt) == 1: return pt
    return [-pt[0], W*pt[1]]

def conjpt(pt):
    if len(pt) == 1: return pt
    return [P.subst(P.lift(c), 'w', P('-w'))*P(1) for c in pt]

def nfify(pt):
    if len(pt) == 1: return pt
    return [P.Mod(P.lift(P(c)), P('w^2+1')) for c in pt]

def S_from_D(B, x, sgn):
    u = x - 1
    q = B['q']
    if u == 0:
        if sgn == 1: return [0]
        EW = B['EW']; a1, a2, a3 = EW[0], EW[1], EW[2]
        return P.ellchangepoint([-a2, a1*a2 - a3], B['chg'])
    v = sgn*q
    C, D = B['C'], B['D']
    Xw = (2*q*(v+q) + D*u)/u**2
    Yw = (4*q**2*(v+q) + 2*q*(D*u + C*u**2) - P(D)**2*u**2/(2*q))/u**3
    return P.ellchangepoint([Xw, Yw], B['chg'])

def add(E, X, Y): return P.elladd(E, X, Y)
def neg(E, X): return P.ellneg(E, X)
def mul(E, X, k): return P.ellmul(E, X, k)

def gmul(S, pt, a, b):
    """[a + b i] pt on S."""
    return add(S, mul(S, pt, a), mul(S, iS(pt), b))

def torsion(S):
    tors = P.elltors(S)
    gens = list(tors[2]); orders = [int(o) for o in tors[1]]
    T = [[0]]
    for g, o in zip(gens, orders):
        newT = []
        for t in T:
            cur = t
            for j in range(o):
                newT.append(cur); cur = add(S, cur, g)
        T = newT
    return T

def hpair_S(S, X, Y):
    """absolute canonical height pairing on S over Q(i) (PARI gives 2x over nfinit(w^2+1))."""
    return P.ellheight(S, X, Y)/2

def H_S(S, X, Y):
    """Hermitian pairing H(X, Y) = <X, Y> + i <X, iY> (absolute)."""
    return hpair_S(S, X, Y) + P('I')*hpair_S(S, X, iS(Y))

def rational_basis(En, rk_expected=2, satB=100):
    R = P.ellrank(En, 2)
    lo, hi = int(R[0]), int(R[1])
    pts = list(R[3])
    if lo != rk_expected or hi != rk_expected: return lo, hi, None
    if len(pts) == 0 or int(P.matrank(P.ellheightmatrix(En, pts))) < rk_expected:
        # E_n: y^2 = x^3 + a4 x (a4 = -N^2); points of the 2-isogenous E': Y^2 = X^3 - 4 a4 X, mapped back by the dual
        # isogeny (X, Y) -> (Y^2/(4X^2), Y(-4 a4 - X^2)/(8 X^2))
        a4 = En[3]
        E2 = P.ellinit([0, 0, 0, -4*a4, 0])
        R2 = P.ellrank(E2, 2)
        for q2 in R2[3]:
            X, Y = q2[0], q2[1]
            p = [Y**2/(4*X**2), Y*(-4*a4 - X**2)/(8*X**2)]
            if P.ellisoncurve(En, p): pts.append(p)
    eff = 3
    while int(P.matrank(P.ellheightmatrix(En, pts))) < rk_expected if len(pts) else True:
        R = P.ellrank(En, eff, pts); pts = list(R[3]); eff += 1
        if eff > 4: return lo, hi, None
    # greedy independent subset before saturation (ellsaturation needs independent points)
    ind = []
    for p_ in pts:
        if int(P.matrank(P.ellheightmatrix(En, ind + [p_]))) == len(ind) + 1: ind.append(p_)
        if len(ind) == rk_expected: break
    pts = ind
    pts = list(P.ellsaturation(En, pts, satB))
    # LLL-reduce w.r.t. height matrix
    Mh = P.ellheightmatrix(En, pts)
    U = P.qflllgram(Mh)
    basis = []
    for j in range(len(pts)):
        acc = [0]
        for i in range(len(pts)):
            c = int(U[i][j]) if False else int(P.component(P.component(U, j+1), i+1))
            if c: acc = add(En, acc, mul(En, pts[i], c))
        basis.append(acc)
    return lo, hi, basis

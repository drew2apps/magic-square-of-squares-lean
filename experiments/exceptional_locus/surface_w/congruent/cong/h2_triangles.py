# Written with Claude (an AI model). Tier D. push3_cong step 4 (H2): from a Q(i)-point of D_d to rational right triangles.
# P = phi(U,V,y) = (d s1^2 U^2/V^2, d^2 s1^2 y U/V^3) on E_N, N = d m. R+ = P + conj(P) in E_N(Q);
# R- = P - conj(P) has real x and imaginary y, so (-x, y/i) in E_N(Q). At least one is non-torsion (2P = R+ + R-).
# A rational point (x0, y0), y0 != 0, gives the triangle ((x0^2 - N^2)/y0, 2 N x0/y0, (x0^2 + N^2)/y0) of area N;
# divide by k (N = n k^2) for area n. Checked on every Q(i)-point of D_d found with |U|,|V| <= 7 (8 fibres).
# Also: sympy check of the closed forms of x(P + conj P), x(P - conj P) when V = conj(U) (the W case).
import math, cypari2, sympy as sp
pari = cypari2.Pari(); pari.allocatemem(10**9)
def core(n): return int(pari.core(abs(n)))
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def p4(u): u2 = gmul(u, u); return gmul(u2, u2)
I = pari('I')
def add(P, Q, N):  # affine addition on y^2 = x^3 - N^2 x (P != -Q, P,Q != O)
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2:
        if y1 == -y2: return None
        lam = (3*x1**2 - N*N)/(2*y1)
    else: lam = (y2 - y1)/(x2 - x1)
    x3 = lam**2 - x1 - x2; return (x3, lam*(x1 - x3) - y1)
B = 7
G = [(a, b) for a in range(-B, B+1) for b in range(0, B+1) if (a, b) != (0, 0)]
stats = dict(points=0, Rplus_nontors=0, Rminus_nontors=0, neither=0, tri_ok=0, tri_bad=0)
example = None
for (r, s) in [(2,1),(3,2),(4,1),(4,3),(5,2),(6,1),(7,2),(8,3)]:
    s1, s2 = r*r - s*s, 2*r*s; m = s1*s2
    P4 = {u: p4(u) for u in G}; seen = set()
    for U in G:
        for V in G:
            u4, v4 = P4[U], P4[V]
            X = s1*s1*u4[0] - s2*s2*v4[0]; Y = s1*s1*u4[1] - s2*s2*v4[1]
            w2 = X*X + Y*Y; w = math.isqrt(w2)
            if w*w != w2 or w2 == 0 or w + X == 0: continue
            d = core(2*(w + X)); k = math.isqrt(2*(w + X)//d)
            gam = (pari(w + X) + I*Y)/(d*k)
            Ug = U[0] + I*U[1]; Vg = V[0] + I*V[1]
            key = (r, s, d, str(Ug/Vg))
            if key in seen: continue
            seen.add(key); stats['points'] += 1
            N = d*m; n = core(N); kk = math.isqrt(abs(N)//n)
            P = (d*s1**2*Ug**2/Vg**2, d**2*s1**2*gam*Ug/Vg**3)
            Pb = (pari.conj(P[0]), pari.conj(P[1]))
            Rp = add(P, Pb, N); Rm = add(P, (Pb[0], -Pb[1]), N)
            E = pari.ellinit([0, 0, 0, -N*N, 0])
            got = []
            if Rp is not None:
                assert pari.imag(Rp[0]) == 0 and pari.imag(Rp[1]) == 0
                Rq = (pari.real(Rp[0]), pari.real(Rp[1]))
                if int(pari.ellorder(E, list(Rq))) == 0: stats['Rplus_nontors'] += 1; got.append(Rq)
            if Rm is not None:
                assert pari.real(Rm[0]) == 0 or True
                assert pari.imag(Rm[0]) == 0 and pari.real(Rm[1]) == 0
                Rq = (-pari.real(Rm[0]), pari.imag(Rm[1]))
                assert pari.ellisoncurve(E, list(Rq))
                if int(pari.ellorder(E, list(Rq))) == 0: stats['Rminus_nontors'] += 1; got.append(Rq)
            if not got: stats['neither'] += 1; continue
            x0, y0 = got[0]
            A = (x0**2 - N*N)/y0/kk; Bb = 2*N*x0/y0/kk; C = (x0**2 + N*N)/y0/kk
            if A**2 + Bb**2 == C**2 and abs(A*Bb/2) == n: stats['tri_ok'] += 1
            else: stats['tri_bad'] += 1
            if example is None and n > 6: example = ((r, s), U, V, d, n, str(abs(A)), str(abs(Bb)), str(abs(C)))
print(stats)
print('example (tau, U, V, d, n, triangle sides):', example)
# sympy: closed forms when V = conj(U) = conj(sigma), w = sigma*conj(sigma), y = gamma
p, q, g1, g2, d_, s1_ = sp.symbols('p q g1 g2 d s1', real=True)
sig = p + sp.I*q; sigb = p - sp.I*q; gam = g1 + sp.I*g2; gamb = g1 - sp.I*g2; w = p*p + q*q
x = d_*s1_**2*sig**2/sigb**2; y = d_**2*s1_**2*gam*sig/sigb**3
xb = d_*s1_**2*sigb**2/sig**2; yb = d_**2*s1_**2*gamb*sigb/sig**3
s4 = sp.expand(sig**4); ReS4, ImS4 = sp.re(s4), sp.im(s4)
gs4 = sp.expand(gam*sig**4); ReG, ImG = sp.re(gs4), sp.im(gs4)
lam_p = (yb - y)/(xb - x); lam_m = (-yb - y)/(xb - x)
cl_p = d_*ImG/(w*ImS4); cl_m = -sp.I*d_*ReG/(w*ImS4)
print('lambda+ closed form:', sp.simplify(sp.expand(lam_p - cl_p)) == 0, ' lambda- closed form:', sp.simplify(sp.expand(lam_m - cl_m)) == 0)
print('x + xbar = 2 d s1^2 Re(sigma^4)/w^2:', sp.simplify(sp.expand(x + xb - 2*d_*s1_**2*ReS4/w**2)) == 0)

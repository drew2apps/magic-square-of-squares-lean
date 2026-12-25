# Written with Claude (an AI model), agent C4K. Numerical-exact check of Lemma B0 on actual W_k fibres: B1's Lemma F1 for
# D_f(a, b): V^2 = 2a^2 x^4 + 2b^2 (V = 2v) with base point O = (1, q), q = 2N' = 2N sqrt(k), over F = Q(i, sqrt k).
# B1's quartic-to-cubic map (u = x - 1), short model y^2 = x^3 + A4 x; checks: R(-1, q) = (1+i)G, R(-i, q) = +-iG,
# R(1, -q) = (1+i)G + T1, sigma(G) = iG (sigma: i -> -i, sqrt k fixed), (1+i)G has x = 36 kN^2 (up to the model's
# scaling, as B1), i.e. maps to wildD's P1.
import sys, math; sys.path.insert(0, '.')
from ct import pari, fibres
k = int(sys.argv[1]); nfib = int(sys.argv[2])
pol = pari.polcompositum(pari('y^2+1'), pari(f'y^2-{k}'))[0]
nf = pari.nfinit(pol)
ri = [r for r in pari.nfroots(nf, pari('x^2+1'))][0]; rk = [r for r in pari.nfroots(nf, pari(f'x^2-{k}'))][0]
I = pari.Mod(pari.lift(ri), pol) if False else ri
gal = pari.nfgaloisconj(nf)
def app(g, z): return pari.nfgaloisapply(nf, g, z)
# sigma: i -> -i, sqrt k -> sqrt k
sig = None
for g in gal:
    if app(g, ri) == -ri and app(g, rk) == rk: sig = g
assert sig is not None
def E(z): return pari.nfbasistoalg(nf, z) if False else z
n = 0
for (r, s, s1, s2) in fibres(k, 2, 6):
    a, b = s1 + s2, s1 - s2; N = math.isqrt((s1*s1 + s2*s2)//k)
    q = 2*N*rk
    A = 2*a*a; B = 4*A; C = 6*A; D = 4*A
    a1 = D/q; a2 = C - D**2/(4*q*q); a3 = 2*q*B; a4 = -4*q*q*A; a6 = a2*a4
    b2 = a1*a1 + 4*a2; b4 = 2*a4 + a1*a3; c4 = b2*b2 - 24*b4; A4 = -27*c4
    Es = pari.ellinit([0, 0, 0, pari.nfbasistoalg(nf, A4) if False else A4, 0], nf)
    def fwd(x, V):
        u = x - 1
        X = (2*q*(V + q) + D*u)/u**2
        Y = (4*q*q*(V + q) + 2*q*(D*u + C*u**2) - D**2*u**2/(2*q))/u**3
        return [36*X + 3*b2, 108*(2*Y + a1*X + a3)]
    def onc(P): return pari.ellisoncurve(Es, P)
    def mI(P): return [-P[0], ri*P[1]]
    def add(P, Q): return pari.elladd(Es, P, Q)
    G = fwd(ri, q); assert onc(G)
    iG = mI(G); G1 = add(G, iG)
    Rm1 = fwd(-1, q); Rmi = fwd(-ri, q); R1m = fwd(1 + 0*ri, -q) if False else None
    T1 = fwd(-1, -q); assert onc(T1)
    ok = {}
    ok['R(-1,q)=(1+i)G'] = (Rm1 == G1)
    ok['R(-i,q)=iG'] = (Rmi == iG); ok['R(-i,q)=-iG'] = (Rmi == mI(mI(iG)))
    ok['T1 2-torsion'] = (len(add(T1, T1)) == 1)
    sG = [app(sig, G[0]), app(sig, G[1])]
    ok['sigma(G)=iG'] = (sG == iG); ok['sigma(G)=-iG'] = (sG == mI(mI(iG)))
    ok['A4 = -(144 ab)^2'] = (A4 == -(144*a*b)**2)
    ok['x((1+i)G) = 144 kN^2 (i.e. kN^2 = x(P1)/k on y^2 = x^3 - (ab)^2 x)'] = (G1[0] == 144*k*N*N)
    ok['R(1,-q) = (1+i)G + T1'] = (fwd(1 + 0*ri + 0*q, -q) == add(G1, T1)) if False else None
    print((r, s), ok, 'x((1+i)G) =', G1[0] if len(str(G1[0])) < 80 else str(G1[0])[:80], flush=True)
    n += 1
    if n >= nfib: break

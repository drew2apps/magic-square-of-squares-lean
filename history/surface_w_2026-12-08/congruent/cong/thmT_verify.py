# Written with Claude (an AI model). Tier D. push3_cong: validation of Theorem T (transposed curve) on actual points.
# C_g(sigma): g y^2 = q(U,V) = (R U^4 + 2 i S U^2 V^2 + R V^4)/2, R + iS = sigma^4. Map to
# E'_g: Y^2 = X (X^2 + 4 i g S X + 4 g^2 R^2): P = (2 g R U^2/V^2, 4 g^2 R U y / V^3).  E'_g ~ F_sigma^{(g)} over Q(i).
# Search U, V in Z[i] (|coords| <= B), record class g of q(U,V) when N(q) is a square, check P on E'_g, its order,
# and the ranks of F^{(g)}, F^{(-g)} over Q. Expect: every point with proved rank 0 on both twists is torsion, and
# torsion points never have |U| = |V| (the W case) when sigma is non-degenerate.
import math, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
nf = pari.nfinit('t^2+1'); TT = pari('t'); MODP = pari('t^2+1'); I = pari('I')
def conv(z): return pari.Mod(pari.real(z) + pari.imag(z)*TT, MODP)
def core(n): return int(pari.core(abs(n)))
B = 6
G = [(x, y) for x in range(-B, B+1) for y in range(0, B+1) if (x, y) != (0, 0)]
rk = {}
stats = dict(points=0, on=0, nontors=0, tors=0, tors_unit_circle=0, rank0_nontors=0, rank0_tors=0)
examples = []
for (pp, qq) in [(2, 1), (3, 2), (4, 1), (5, 2), (4, 3), (6, 1)]:
    sig = pp + I*qq; s4 = sig**4; R = int(pari.real(s4)); S = int(pari.imag(s4))
    t1, t2 = pp*pp - qq*qq, 2*pp*qq; a, b = t1 + t2, t1 - t2
    seen = set()
    for U in G:
        for V in G:
            Ug = U[0] + I*U[1]; Vg = V[0] + I*V[1]
            z2 = R*Ug**4 + 2*I*S*Ug**2*Vg**2 + R*Vg**4      # = 2 q
            X, Y = int(pari.real(z2)), int(pari.imag(z2)); w2 = X*X + Y*Y; w = math.isqrt(w2)
            if w2 == 0 or w*w != w2: continue
            if w + X != 0:
                c2 = core(2*(w + X)); k = math.isqrt(2*(w + X)//c2); root = (pari(w + X) + I*Y)/(c2*k)  # z2 = c2 root^2
            else:
                c2 = core(w); k = math.isqrt(w//c2); root = I*k
            # q = z2/2 = (2 c2) (root/2)^2 ; class g = core(2 c2) with q = g y^2
            g = core(2*c2); y = root/2 * (2*c2//g if (2*c2) % g == 0 else 1)
            if (2*c2) != g:  # 2 c2 = g * 4  (c2 even)
                assert 2*c2 == 4*g; y = root
            q = z2/2
            assert q == g*y**2, (pp, qq, U, V)
            key = (pp, qq, g, str(Ug/Vg))
            if key in seen: continue
            seen.add(key); stats['points'] += 1
            E = pari.ellinit([0, 4*I*g*S, 0, 4*g*g*R*R, 0])
            E = pari.ellinit([0, conv(4*I*g*S), 0, conv(pari(4*g*g*R*R)), 0], nf)
            P = [conv(2*g*R*Ug**2/Vg**2), conv(4*g*g*R*Ug*y/Vg**3)]
            if pari.ellisoncurve(E, P): stats['on'] += 1
            o = int(pari.ellorder(E, P))
            if (g, pp, qq) not in rk:
                rr = []
                for G2 in (g, -g):
                    F = pari.ellinit([0, G2*(a*a - b*b), 0, -G2*G2*a*a*b*b, 0]); rr.append(int(pari.ellrank(F)[1]))
                rk[(g, pp, qq)] = rr
            r0 = rk[(g, pp, qq)] == [0, 0]
            if o == 0:
                stats['nontors'] += 1
                if r0: stats['rank0_nontors'] += 1
            else:
                stats['tors'] += 1
                if r0: stats['rank0_tors'] += 1
                if abs(Ug)**2 == abs(Vg)**2 if False else (pari.norm(Ug) == pari.norm(Vg)): stats['tors_unit_circle'] += 1; examples.append(((pp, qq), U, V, g, o))
print(stats)
print('torsion points with |U| = |V| (sigma, U, V, g, order):', examples[:12])

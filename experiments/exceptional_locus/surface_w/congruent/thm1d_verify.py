# Written with Claude (an AI model). Tier D. push3_cong step 1: numerical checks of Theorem 1(d).
# (a) a_p: #D_d(F_p) = p + 1 - a_p(E_{core(d m)}) for p = 1 mod 4 good, many (tau, d); and that the wrong twists differ.
# (b) explicit map D_d -> E_{dm}: (U,V,y) -> (d s1^2 U^2/V^2, d^2 s1^2 y U / V^3), on every Q(i)-point found by search;
#     check on curve, non-torsion (ellorder over Q(i) = 0), and that ellrank upper bound of E_n is > 0.
# (c) torsion of E_n over Q(i) (elltors over nfinit(t^2+1)).
# Release 0.9.2 (R092): numerical checks of Theorem 1(d): point counts #D_d(F_p) = p + 1 - a_p(E_core(dm)), the wrong
# twist separated, points of D_d mapped to non-torsion points of E_dm (thm1d_verify_out.txt). Supports the LEDGER row
# "Theorem 1(d) and 1(d)^k" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import math, random, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
random.seed(1)
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'lib'))
from swlib import core, gmul
def leg(a, p): a %= p; return 0 if a == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)
def count_D(d, s1, s2, p):
    tot = 1 + leg(d, p)  # V = 0
    A, B = s1*s1 % p, s2*s2 % p
    for U in range(p):
        tot += 1 + leg(d*(A*pow(U, 4, p) - B), p)
    return tot
def ap(n, p):
    return int(pari.ellap(pari.ellinit([0, 0, 0, -n*n, 0]), p))
primes = [p for p in range(13, 400) if p % 4 == 1 and int(pari.isprime(p))]
taus = [(r, s) for r in range(2, 30) for s in range(1, r) if (r - s) % 2 == 1 and math.gcd(r, s) == 1]
random.shuffle(taus); taus = taus[:40]
ds = [1, 2, 3, 5, 6, 7, 10, 14, 17, 23, 31, 34, 41, 46, 62, 89, 161, 2*17, 3*7*11]
ok = bad = 0; wrong_detect = 0; wrong_total = 0; badlist = []
for (r, s) in (taus if __import__('sys').argv[-1] != 'bonly' else []):
    s1, s2 = r*r - s*s, 2*r*s; m = s1*s2; N = r*r + s*s
    for d in ds:
        n = core(d*m); n2 = core(2*d*m)
        sepd = False
        for p in primes:
            if (2*d*m*(s1*s1 - s2*s2)*N) % p == 0: continue
            c = count_D(d, s1, s2, p)
            if c == p + 1 - ap(n, p): ok += 1
            else: bad += 1; badlist.append((r, s, d, p))
            if c != p + 1 - ap(n2, p): sepd = True
        wrong_total += 1; wrong_detect += sepd
print('(a) a_p checks: agree', ok, 'disagree', bad, badlist[:5])
print('    wrong twist E_{core(2dm)} separated by some p on', wrong_detect, 'of', wrong_total, '(tau, d) pairs')
# (c) torsion over Q(i)
nf = pari.nfinit('t^2+1')
tors = {}
for n in ([1, 2, 3, 5, 6, 7, 10, 13, 14, 15, 21, 34, 41, 4*9, 2*25, 9] if __import__('sys').argv[-1] != 'bonly' else []):
    E = pari.ellinit([0, 0, 0, -n*n, 0], nf)
    tors[n] = str(pari.elltors(E)[1])
print('(c) torsion structure over Q(i) of y^2 = x^3 - n^2 x:', tors)
# (b) explicit map on points of D_d found by search (U, V Gaussian integers, |coords| <= B)
def p4(u): u2 = gmul(u, u); return gmul(u2, u2)
B = 7
G = [(a, b) for a in range(-B, B+1) for b in range(0, B+1) if (a, b) != (0, 0)]
I = pari('I')
TT = pari('t'); MODP = pari('t^2+1')
def conv(z): return pari.Mod(pari.real(z) + pari.imag(z)*TT, MODP)
npts = 0; nonTors = 0; onC = 0; rankpos = 0; deg = 0; rk = {}
for (r, s) in [(2,1),(3,2),(4,1),(4,3),(5,2),(6,1),(7,2),(8,3)]:
    s1, s2 = r*r - s*s, 2*r*s; m = s1*s2
    P4 = {u: p4(u) for u in G}
    seen = set()
    for U in G:
        for V in G:
            u4, v4 = P4[U], P4[V]
            X = s1*s1*u4[0] - s2*s2*v4[0]; Y = s1*s1*u4[1] - s2*s2*v4[1]
            w2 = X*X + Y*Y; w = math.isqrt(w2)
            if w*w != w2 or w2 == 0: continue
            t = w + X
            if t == 0: t = w - X; gam_num = (t, Y) if False else None
            if w + X != 0:
                d = core(2*(w + X)); k2 = 2*(w + X)//d; k = math.isqrt(k2); assert k*k == k2
                gam = (pari(w + X) + I*Y)/(d*k)
            else:
                d = core(w); k = math.isqrt(w//d); gam = I*k   # z = -w = d (i k)^2
            Ug = U[0] + I*U[1]; Vg = V[0] + I*V[1]
            z = s1**2*Ug**4 - s2**2*Vg**4
            assert z == d*gam**2, (r, s, U, V)
            key = (r, s, d, str(Ug/Vg))
            if key in seen: continue
            seen.add(key); npts += 1
            if p4(U) == p4(V) or (u4[0] == -v4[0] and u4[1] == -v4[1]): deg += 1
            Nn = d*m
            x = d*s1**2*Ug**2/Vg**2; y = d**2*s1**2*gam*Ug/Vg**3
            E = pari.ellinit([0, 0, 0, -Nn*Nn, 0], nf)
            Pt = [conv(x), conv(y)]
            if pari.ellisoncurve(E, Pt): onC += 1
            if int(pari.ellorder(E, Pt)) == 0: nonTors += 1
            n = core(Nn)
            if n not in rk:
                rk[n] = int(pari.ellrank(pari.ellinit([0, 0, 0, -n*n, 0]))[1])
            if rk[n] > 0: rankpos += 1
print('(b) distinct Q(i)-points (U:V) of D_d found', npts, '(of which U^4 = V^4, degenerate:', deg, ') on E_{dm}:', onC,
      'non-torsion:', nonTors, 'with ellrank upper bound > 0:', rankpos)

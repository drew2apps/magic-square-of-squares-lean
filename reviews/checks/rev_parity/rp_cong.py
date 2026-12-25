# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# (a) Residue-class checks of every congruence the proofs use (polynomials with Z-coefficients: value mod p^e depends on
#     (r, s) mod p^e).  (b) Table-free 2-adic checks via Tate's algorithm only (elllocalred), no root-number tables:
#     M4a^{eps ab} (x) chi_{2 eps} has GOOD reduction at 2 when v2(rs) = 1 (=> w2 = chi_{2eps}(-1) = eps, Rohrlich);
#     M4b^{+-}: some twist by 2u (u = +-1) good when v2(rs) = 1; M6^{+2ab} split I_n at 2 (Tamagawa c = n); M6^{-2ab} I_n*;
#     M4a^{+-} for v2(rs) >= 2: I_n* (ramified Tate twists).
import sympy as sp, pickle, math, random, sys, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(10**9)
r, s = sp.symbols('r s')
d = pickle.load(open('rp_res.pkl', 'rb')); inv = d['inv']
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; N = r*r + s*s
def core(curve, which):
    # the degree-16 (or degree-8 pair) cores of c4/c6 for each curve
    out = []
    for f, mult in inv[curve][which][2]:
        if sp.Poly(f, r, s).total_degree() >= 8: out.append(sp.expand(f))
    return out
named = {}
for cu in inv:
    for wh in ('c4', 'c6'):
        for j, f in enumerate(core(cu, wh)): named[f'{cu}.{wh}.{j}'] = f
P8m = r**8 - 4*r**7*s + 4*r**6*s**2 + 28*r**5*s**3 + 6*r**4*s**4 - 28*r**3*s**5 + 4*r**2*s**6 + 4*r*s**7 + s**8
named['P8-'] = P8m; named['P8+'] = sp.expand(P8m.subs(s, -s)); named['ab'] = sp.expand(a*b); named['N'] = N
fl = {k: sp.lambdify((r, s), f, 'math') for k, f in named.items()}
# 2-adic: r - s odd, classes mod 2^5 (enough for mod 8 / mod 16 statements)
res2 = {k: set() for k in named}
for r0 in range(32):
    for s0 in range(32):
        if (r0 - s0) % 2 == 0: continue
        for k, f in fl.items(): res2[k].add(int(f(r0, s0)) % 16)
print('values mod 16 over r - s odd:')
for k in named: print('  ', k, sorted(res2[k]))
# 3-adic: gcd(r, s, 3) = 1, classes mod 3^4: v3 of each core (capped at 4)
def v3(x):
    x = abs(int(x)); k = 0
    if x == 0: return 9
    while x % 3 == 0 and k < 9: x //= 3; k += 1
    return k
res3 = {k: set() for k in named}
for r0 in range(81):
    for s0 in range(81):
        if r0 % 3 == 0 and s0 % 3 == 0: continue
        for k, f in fl.items(): res3[k].add(min(v3(f(r0, s0)), 4))
print('3-adic valuations (capped at 4) over gcd(r, s, 3) = 1:')
for k in named: print('  ', k, sorted(res3[k]))
# (b) table-free 2-adic checks
def v2(x):
    x = abs(int(x)); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
def twist(c, dd): return [0, 0, 0, c[3]*dd**2, c[4]*dd**3]
rng = random.Random(3); bad = []; n1 = n2 = 0
for it in range(1500):
    kk = rng.choice([1, 1, 1, 2, 3, 4, 7, 12, 25])
    u = rng.randrange(1, 10**6, 2); w = rng.randrange(1, 10**6, 2)
    R, S = (w, 2**kk*u) if rng.random() < .5 else (2**kk*u, w)
    if rng.random() < .3: R = -R
    if math.gcd(R, S) != 1: continue
    C = coeffs(R, S)
    if kk == 1:
        n1 += 1
        for e in (1, -1):
            f = int(pari.elllocalred(pari.ellinit(twist(C[('M4a', e)], 2*e)), 2)[0])
            if f != 0: bad.append(('M4a twist by 2eps not good', R, S, e, f))
        for e in (1, -1):
            fs = [int(pari.elllocalred(pari.ellinit(twist(C[('M4b', e)], 2*uu)), 2)[0]) for uu in (1, -1)]
            if 0 not in fs: bad.append(('M4b no good 2u-twist', R, S, e, fs))
    else:
        n2 += 1
        for e in (1, -1):
            lr = pari.elllocalred(pari.ellinit(C[('M4a', e)]), 2)
            if int(lr[1]) > -5: bad.append(('M4a not I_n* at 2 (k>=2)', R, S, e, lr))
    lr = pari.elllocalred(pari.ellinit(C[('M6', 1)]), 2); nn = int(lr[1]) - 4
    if not (nn >= 1 and int(lr[0]) == 1 and int(lr[3]) == nn): bad.append(('M6+ not split I_n', R, S, lr))
    lr = pari.elllocalred(pari.ellinit(C[('M6', -1)]), 2)
    if int(lr[1]) > -5: bad.append(('M6- not I_n*', R, S, lr))
print('table-free 2-adic checks: v2(rs)=1 fibres', n1, '; v2(rs)>=2 fibres', n2, '; failures', len(bad), bad[:5])

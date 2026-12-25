# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# R4/R5 proof inputs: resultants of the new cores with the forms, P8+- over Q(i), 2-adic and 3-adic unit facts,
# and the table rows used at 2 checked against PARI. Written with Claude (an AI model), agent RANKSTONES. Tier D.
import sympy as sp, math, random, cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**8)
r, s = sp.symbols('r s'); I_ = sp.I
P8m = r**8 - 4*r**7*s + 4*r**6*s**2 + 28*r**5*s**3 + 6*r**4*s**4 - 28*r**3*s**5 + 4*r**2*s**6 + 4*r*s**7 + s**8
P8p = sp.expand(P8m.subs(s, -s)); a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; N = r*r + s*s
Uc = 3*r**16 - 88*r**14*s**2 + 628*r**12*s**4 - 2792*r**10*s**6 + 5266*r**8*s**8 - 2792*r**6*s**10 + 628*r**4*s**12 - 88*r**2*s**14 + 3*s**16
Wc = 9*r**16 - 200*r**14*s**2 + 2012*r**12*s**4 - 8440*r**10*s**6 + 15542*r**8*s**8 - 8440*r**6*s**10 + 2012*r**4*s**12 - 200*r**2*s**14 + 9*s**16
Ue = 3*r**16 - 24*r**14*s**2 - 268*r**12*s**4 + 1240*r**10*s**6 - 1134*r**8*s**8 + 1240*r**6*s**10 - 268*r**4*s**12 - 24*r**2*s**14 + 3*s**16
Ve = 9*r**16 - 72*r**14*s**2 + 220*r**12*s**4 - 376*r**10*s**6 + 2742*r**8*s**8 - 376*r**6*s**10 + 220*r**4*s**12 - 72*r**2*s**14 + 9*s**16
Yb = r**16 + 56*r**14*s**2 - 644*r**12*s**4 + 3080*r**10*s**6 - 4730*r**8*s**8 + 3080*r**6*s**10 - 644*r**4*s**12 + 56*r**2*s**14 + s**16
Z8m = r**8 - 12*r**7*s + 4*r**6*s**2 + 84*r**5*s**3 + 6*r**4*s**4 - 84*r**3*s**5 + 4*r**2*s**6 + 12*r*s**7 + s**8
Z8p = sp.expand(Z8m.subs(s, -s))
forms = {'r': r, 's': s, 'r-s': r - s, 'r+s': r + s, 'N': N, 'a': a, 'b': b, 'P8-': P8m, 'P8+': P8p}
cores = {'Uc': Uc, 'Ue': Ue, 'Ve': Ve, 'Yb': Yb}
def hres(f, g):
    if f in (r, s) or g in (r, s):
        z, h = (f, g) if f in (r, s) else (g, f)
        v = sp.Poly(sp.expand(h.subs(z, 0)), r, s).coeffs(); return v[0] if len(v) == 1 else None
    F1 = sp.Poly(sp.expand(f.subs(s, 1)), r); G1 = sp.Poly(sp.expand(g.subs(s, 1)), r)
    assert F1.degree() == sp.Poly(f, r, s).total_degree() and G1.degree() == sp.Poly(g, r, s).total_degree()
    return sp.resultant(F1.as_expr(), G1.as_expr(), r)
bad = []
for cn, c in cores.items():
    for fn, f in forms.items():
        R = hres(c, f); pf = sorted(sp.factorint(abs(int(R)))) if R else R
        if not R or any(p > 3 for p in pf): bad.append((cn, fn, pf))
print('core/form pairs with a prime > 3 in the resultant:', bad)
print('P8- over Q(i):', sp.factor(P8m, extension=I_))
# 2-adic: cores odd for r - s odd; 3-adic: cores 3-units when 3 does not divide gcd
ok2 = all(int(c.subs({r: x, s: y})) % 2 == 1 for c in list(cores.values()) + [Wc, Z8m, Z8p] for x in range(4) for y in range(4) if (x - y) % 2)
ok3 = all(int(c.subs({r: x, s: y})) % 3 != 0 for c in list(cores.values()) + [Wc, Z8m, Z8p] for x in range(3) for y in range(3) if (x, y) != (0, 0))
print('cores odd (r - s odd):', ok2, '| cores prime to 3:', ok3)
# c4' mod 4 data are not needed; the row check: for curves with reduced triple (0, C6 >= 6, 2), w2(E) = w2(E^-1)?
def v2(x):
    x = int(x); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
random.seed(5); n = 0; mism = 0
while n < 1500:
    A = random.randrange(-10**6, 10**6); B = random.randrange(-10**8, 10**8)
    sc = random.choice([1, 2, 4]); A *= sc**4; B *= sc**6
    if 4*A**3 + 27*B**2 == 0 or B == 0 or A == 0: continue
    c4, c6, D = -48*A, -864*B, -16*(4*A**3 + 27*B**2)
    v4, v6, vD = v2(c4), v2(c6), v2(D); m = min(vD // 12, v6 // 6, v4 // 4)
    if not (vD - 12*m == 0 and v6 - 6*m >= 6 and v4 - 4*m == 2): continue
    n += 1
    E1 = pari.ellinit([0, 0, 0, A, B]); E2 = pari.ellinit([0, 0, 0, A, -B])
    if int(pari.ellrootno(E1, 2)) != int(pari.ellrootno(E2, 2)): mism += 1
print('random curves with reduced triple (0, >=6, 2):', n, '| w2(E) != w2(E^-1):', mism)

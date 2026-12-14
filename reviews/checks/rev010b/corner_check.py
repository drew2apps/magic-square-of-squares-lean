# Written with Claude (an AI model). rev010_B: push_corner Finding 1 (one-condition form) and Lemma L1, own code.
import random, math, cypari2, itertools
pari = cypari2.Pari()
rng = random.Random(11)
def gmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def core(n):
    n = abs(n); c = 1
    if n == 0: return 0
    for p, e in zip(*[list(x) for x in pari.factor(n)]):
        if int(e) % 2: c *= int(p)
    return c
def oddcore(n):
    n = abs(n)
    while n % 2 == 0: n //= 2
    return core(n)
def reps(e2):
    out = []; m = math.isqrt(e2)
    for x in range(-m, m+1):
        y2 = e2 - x*x; y = math.isqrt(y2)
        if y*y == y2:
            out.append((x, y))
            if y: out.append((x, -y))
    return out
def vp(n, p):
    if n == 0: return 10**9
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
# (1) one-condition form, all sign choices of the four edge roots
tested = bad = signbad = 0
for trial in range(3000):
    e = rng.choice([5*13*17, 65*29, 1105, 5*13*37, 25*41, 17*29*5, 85*13*13, 13*17*41, 5*17*73])
    R = reps(e*e)
    a1 = rng.choice(R); b1 = rng.choice(R)
    al = gmul((1, 1), a1); be = gmul((1, 1), b1)
    z2, z8, z4, z6 = al[0], al[1], be[0], be[1]
    cls = set()
    for sg in itertools.product([1, -1], repeat=4):
        y2, y8, y4, y6 = sg[0]*z2, sg[1]*z8, sg[2]*z4, sg[3]*z6
        m, n = y2 + y4, y8 + y6
        if m == 0 or n == 0: continue
        prod = (2*e + y2 + y8)*(2*e + y4 + y6)
        if prod == 0: continue
        law = oddcore(m*m + n*n) == 1
        one = oddcore(prod) == 1
        tested += 1
        if law != one: bad += 1
        cls.add(oddcore(prod))
    if len(cls) > 1: signbad += 1
print('(1) corner law at (z2+z4):(z8+z6) <=> (2e+z2+z8)(2e+z4+z6) in {1,2}Q*^2: tested', tested, 'mismatches', bad,
      '; squares where the odd core of the product depends on the signs:', signbad)
# (2) Lemma L1 on exact Gaussian edge pairs: p = 1 mod 4 split, v(X) v(Y) != 0 => 2*corner is a nonzero p-adic square
def is_padic_sq(n, p):
    if n == 0: return False
    v = vp(n, p); u = n // p**v
    return v % 2 == 0 and pari.kronecker(u % p, p) == 1
cnt = {1: [0, 0], 5: [0, 0]}
for trial in range(4000):
    e = rng.choice([5*13, 5*5*13, 13*17, 17*41, 5*17, 13*13*5, 29*37, 41*73, 5*5*5*17, 89*13, 97*5])
    R = reps(e*e)
    a1 = rng.choice(R); b1 = rng.choice(R)
    al = gmul((1, 1), a1); be = gmul((1, 1), b1)
    z2, z8, z4, z6 = al[0], al[1], be[0], be[1]
    E = e*e
    corners = [2*E - (z2*z2 + z4*z4)//2, 2*E - (z2*z2 + z6*z6)//2, 2*E - (z4*z4 + z8*z8)//2, 2*E - (z6*z6 + z8*z8)//2]
    for p in [int(q) for q in pari.factor(e)[0]]:
        if p % 4 != 1: continue
        io = int(pari('lift(sqrt(-1+O(%d^30)))' % p)); M = p**30
        def vpi(z): 
            x = (z[0] + io*z[1]) % M
            return vp(x, p) if x else 99
        vX = vpi(a1) + vpi(b1) - 2*vp(e, p); vY = vpi(a1) - vpi(b1)
        if vX == 0 or vY == 0: continue
        ok = all(is_padic_sq(2*c, p) for c in corners)
        cnt[p % 8][0] += 1; cnt[p % 8][1] += (not ok)
print('(2) L1 (v(X)v(Y) != 0 => 2*corner a nonzero p-adic square): p=1 mod 8 cases %d failures %d; p=5 mod 8 cases %d failures %d'
      % (cnt[1][0], cnt[1][1], cnt[5][0], cnt[5][1]))

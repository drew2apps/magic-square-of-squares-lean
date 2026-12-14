# Written with Claude (an AI model). rev010_B: Finding 1 of push4_twist re-derived with own code.
# Random Gaussian alpha', beta' with N = e^2; T = gcd, S = alpha'/T; check beta' = u T conj(S), odd core N(T) = odd core
# N(S) = k, corners from the magic-square relations equal {N(Z_j(T,S))}, and T/pi in Q* Q(i)*^2 for pi of norm k.
import random, math, cypari2
pari = cypari2.Pari()
rng = random.Random(5)
def gmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def conj(a): return (a[0], -a[1])
def N(a): return a[0]*a[0] + a[1]*a[1]
def gdiv_exact(a, b):
    n = N(b); c = gmul(a, conj(b)); assert c[0] % n == 0 and c[1] % n == 0; return (c[0]//n, c[1]//n)
def ggcd(a, b):
    while b != (0, 0):
        n = N(b); c = gmul(a, conj(b))
        q = (round(c[0]/n), round(c[1]/n)) if n < 2**52 else ((2*c[0] + n)//(2*n), (2*c[1] + n)//(2*n))
        a, b = b, (a[0] - gmul(q, b)[0], a[1] - gmul(q, b)[1])
    return a
def core(n):
    c = 1
    for p, e in zip(*[list(x) for x in pari.factor(n)]):
        if int(e) % 2: c *= int(p)
    return c
def oddcore(n):
    while n % 2 == 0: n //= 2
    return core(n)
def reps(e2):
    out = []
    m = math.isqrt(e2)
    for x in range(-m, m+1):
        y2 = e2 - x*x; y = math.isqrt(y2)
        if y*y == y2:
            out.append((x, y))
            if y: out.append((x, -y))
    return out
fails = 0; tested = 0; ks = set()
for trial in range(3000):
    e = rng.choice([5*13*17, 5*5*13, 65*29, 1105, 5*13*37, 25*41, 17*29*5, 85*13*13, 4*65, 2*5*13*17])
    R = reps(e*e)
    a1 = rng.choice(R); b1 = rng.choice(R)
    T = ggcd(a1, b1); S = gdiv_exact(a1, T)
    if S == (0, 0) or T == (0, 0): continue
    units = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    u = None
    for uu in units:
        if gmul(gmul(uu, T), conj(S)) == b1: u = uu
    if u is None: fails += 1; print('beta != u T conj S', a1, b1); continue
    k = oddcore(N(T)); kS = oddcore(N(S)); ks.add(k)
    if k != kS: fails += 1; print('class mismatch'); continue
    # magic-square corners from edges: alpha = (1+i) alpha' = z2 + i z8, beta = (1+i) beta' = z4 + i z6, E = e^2
    al = gmul((1, 1), a1); be = gmul((1, 1), b1)
    z2, z8, z4, z6 = al[0], al[1], be[0], be[1]
    E = e*e
    c1 = 2*E - (z2*z2 + z4*z4) // 2; c3 = 2*E - (z2*z2 + z6*z6) // 2
    c7 = 2*E - (z4*z4 + z8*z8) // 2; c9 = 2*E - (z6*z6 + z8*z8) // 2
    corners = sorted([c1, c3, c7, c9])
    s1, s2 = T; t1, t2 = S
    Z = [(s1*t1 + s2*t1, s1*t2 - s2*t2), (s1*t1 - s2*t1, s1*t2 + s2*t2),
         (t1*s1 + t2*s1, t1*s2 - t2*s2), (t1*s1 - t2*s1, t1*s2 + t2*s2)]
    NZ = sorted(N(z) for z in Z)
    tested += 1
    if corners != NZ: fails += 1; print('corner mismatch', corners, NZ)
print('tested', tested, 'failures', fails, 'k values seen', sorted(ks))

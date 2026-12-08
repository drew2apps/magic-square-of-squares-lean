# Written with Claude (an AI model). rev010_B: Theorem 1(d) / Lemma 2 / Lemma 3 / Lemma 3^k checks (own code).
import cypari2, math, random, itertools
pari = cypari2.Pari(); pari.allocatemem(10**9)
K = pari.nfinit(pari('t^2+1'))
def core(n):
    n = abs(n); c = 1
    f = pari.factor(n)
    for p, e in zip(f[0], f[1]):
        if int(e) % 2: c *= int(p)
    return c
# (a) torsion of E_N over Q(i), N = n k^2, including n = 1, 2 and squares/twice squares
res = {}
for N in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 17, 18, 21, 25, 32, 34, 41, 50, 65, 73, 98, 130, 210, 1513, 5233]:
    E = pari.ellinit([0, 0, 0, -N*N, 0], K)
    res[N] = [int(x) for x in pari.elltors(E)[1]]
print('(a) E_N(Q(i))_tors structure:', res)
# quartic-twist claim: y^2 = x^3 + N^2 x (class i*d) is Q(i)-isomorphic to E_{2N}: (1+i)^4 = -4
print('(a2) (1+i)^4 =', pari('lift(Mod((1+t)^4, t^2+1))'), '(so x^3+N^2 x and x^3-4N^2 x differ by a 4th power over Q(i))')
for N in [3, 5, 15]:
    E1 = pari.ellinit([0, 0, 0, N*N, 0], K); E2 = pari.ellinit([0, 0, 0, -4*N*N, 0], K)
    print('    N=%d: j equal' % N, E1.j == E2.j)
# (b) point counts: #D_kappa(F_p) = p + 1 - a_p(E_core(kappa m)) at split p, kappa odd and even; wrong twist separated
random.seed(1)
agree = dis = sep = tested = 0
for trial in range(30):
    r = random.randint(2, 60); s = random.randint(1, r-1)
    if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    s1, s2 = r*r - s*s, 2*r*s; m = s1*s2
    for kap in [1, 2, 3, 6, 5, 10, 7, 14, 15, 30, 17, 34]:
        n_right = core(kap*m); n_wrong = core(2*kap*m)
        Er = pari.ellinit([0, 0, 0, -n_right**2, 0]); Ew = pari.ellinit([0, 0, 0, -n_wrong**2, 0])
        separated = False
        for p in pari.primes(80)[5:]:
            p = int(p)
            if p % 4 != 1 or (2*kap*m*(s1*s1 + s2*s2)) % p == 0: continue
            # count projective points of kap y^2 = s1^2 U^4 - s2^2 V^4 over F_p (weights 1,1,2)
            sqcount = [0]*p
            for y in range(p): sqcount[y*y % p] += 1
            inv = pow(kap, -1, p)
            cnt = 0
            for U in range(p):   # V = 1
                val = (s1*s1*pow(U, 4, p) - s2*s2) * inv % p
                cnt += sqcount[val]
            val = s1*s1*inv % p   # V = 0, U = 1
            cnt += sqcount[val]
            apr = int(pari.ellap(Er, p)); apw = int(pari.ellap(Ew, p))
            if cnt == p + 1 - apr: agree += 1
            else: dis += 1
            if apr != apw: separated = True
        tested += 1; sep += separated
print('(b) point counts: agree', agree, 'disagree', dis, '; wrong twist core(2 kappa m) separated on', sep, 'of', tested)
# (c) Lemma 3 and Lemma 3^k: |m| (resp. |m k|, T = pi tau^2) is never a square or twice a square
def issq(n): return n >= 0 and math.isqrt(n)**2 == n
viol = 0; cnt = 0
for r in range(2, 400):
    for s in range(1, r):
        if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        m = abs((r*r - s*s)*2*r*s); cnt += 1
        if issq(m) or (m % 2 == 0 and issq(m//2)): viol += 1
print('(c) Lemma 3: tau with r < 400:', cnt, 'violations', viol)
viol = 0; cnt = 0
for k in [5233, 1513, 2753, 3761, 12377, 65, 85, 17*41]:
    q = pari.qfbsolve(pari.Qfb(1, 0, 1), k, 1)
    sols = [(int(v[0]), int(v[1])) for v in q] if q else []
    for p0, q0 in sols[:4]:
        for r in range(1, 120):
            for s in range(-r+1, r):
                if math.gcd(r, abs(s)) != 1 or (r - s) % 2 == 0: continue
                tr, ti = r*r - s*s, 2*r*s
                s1, s2 = p0*tr - q0*ti, p0*ti + q0*tr
                mk = abs(s1*s2*k); cnt += 1
                if mk == 0 or issq(mk) or (mk % 2 == 0 and issq(mk//2)): viol += 1
print('(c) Lemma 3^k: (pi, tau) pairs', cnt, 'violations', viol)

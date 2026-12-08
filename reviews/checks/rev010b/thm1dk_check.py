# Written with Claude (an AI model). rev010_B: Theorem 1(d)^k bookkeeping (push4_twist): the curve
# d y^2 = s1^2 pi^2 U^4 - s2^2 conj(pi)^2 V^4 over Q(i) has Jacobian E_core(d m k) (m = s1 s2, T = pi tau^2 = s1 + i s2):
# own point counts at degree-1 primes p = 1 mod 4 (pi -> pi mod (p, i - iota)).
import math, random, cypari2
pari = cypari2.Pari()
rng = random.Random(17)
def core(n):
    n = abs(n); c = 1
    for p, e in zip(*[list(x) for x in pari.factor(n)]):
        if int(e) % 2: c *= int(p)
    return c
agree = dis = sep = cases = 0
for k, (p0, q0) in [(5233, (72, 7)), (1513, (-37, -12)), (2753, (52, 7)), (65, (8, 1)), (17, (4, 1))]:
    for trial in range(6):
        r = rng.randint(2, 30); s = rng.randint(1, r - 1)
        if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        tr, ti = r*r - s*s, 2*r*s
        s1, s2 = p0*tr - q0*ti, p0*ti + q0*tr
        for d in [1, 2, 3, 6, 7, 17]:
            n_right = core(d*s1*s2*k); n_wrong = core(2*d*s1*s2*k)
            Er = pari.ellinit([0, 0, 0, -n_right**2, 0]); Ew = pari.ellinit([0, 0, 0, -n_wrong**2, 0])
            cases += 1; separated = False
            for p in pari.primes(60)[3:]:
                p = int(p)
                if p % 4 != 1 or (2*d*s1*s2*k*(s1*s1 + s2*s2)) % p == 0: continue
                io = int(pari('lift(sqrt(Mod(-1,%d)))' % p))
                pim = (p0 + io*q0) % p; pbar = (p0 - io*q0) % p
                A = (s1*pim) ** 2 % p; Bc = (s2*pbar) ** 2 % p
                inv = pow(d, -1, p)
                sq = [0]*p
                for y in range(p): sq[y*y % p] += 1
                cnt = sum(sq[(A*pow(U, 4, p) - Bc) * inv % p] for U in range(p)) + sq[A*inv % p]
                apr = int(pari.ellap(Er, p))
                if cnt == p + 1 - apr: agree += 1
                else: dis += 1
                if int(pari.ellap(Ew, p)) != apr: separated = True
            sep += separated
print('Theorem 1(d)^k: point counts agree', agree, 'disagree', dis, '; wrong twist separated', sep, 'of', cases)

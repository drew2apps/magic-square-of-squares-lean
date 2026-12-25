# Written with Claude (an AI model). rev_lawq: local constancy of Cassels' factor at p | k for the pair (A, B) on
# E: y^2 = x(x-m)(x+m), m = d s1 s2 k (chain-shaped d), and agreement with C4_d's explicit value
# factor_p = (d/p)_4 (2/p)_4 (s2/p) (R0/p).  Local points of C_A over Q_p: x = z1^2, x - m = k z2^2, x + m = k z3^2,
# which forces x = (p u)^2; signs of z1, z2, z3 random. Q_1: k z2^2 - k z3^2 + 2m z0^2 = 0, H1 = z2 - z3;
# Q_2: z1^2 - k z3^2 + m z0^2 = 0, rational point R = (R0, R1, R3) by qfsolve, H2 = m R0 z0 + R1 z1 - k R3 z3.
# factor_p = (H1, k)_p (H2, k)_p (b = B = (k, k, 1)).
import sys, math, random
import cypari2
from sympy import factorint, primerange
sys.path.insert(0, '<workspace>/conductor/next/rev_lawq')
from rlib import gauss_pi, prim, quart, leg, gmul
pari = cypari2.Pari()
random.seed(int(sys.argv[1])); NT = int(sys.argv[2]); M = 30
KS = [17, 41, 97, 1241, 1513, 73, 89, 697]
nconst = nvals = nagree = ntests = 0
for it in range(NT):
    k = random.choice(KS); ps = sorted(factorint(k)); pi = gauss_pi(k)
    while True:
        r = random.randint(2, 30); s = random.randint(-r, r)
        if math.gcd(r, s) == 1 and (r - s) % 2: break
    s1, s2 = prim(gmul(pi, gmul((r, s), (r, s))))
    pool = [q for q in primerange(3, 300) if k % q and leg(k, q) == 1]
    for _ in range(100):
        d = math.prod(random.sample(pool, random.randint(0, 2)))
        if all(leg(d, p) == 1 for p in ps): break
    m = d*s1*s2*k
    Rv = pari.qfsolve(pari.matdiagonal([m, 1, -k]))     # (z0, z1, z3)
    R0, R1, R3 = [int(x) for x in Rv]
    g = math.gcd(math.gcd(R0, R1), R3); R0 //= g; R1 //= g; R3 //= g
    assert R1*R1 - k*R3*R3 + m*R0*R0 == 0
    for p in ps:
        vals = set()
        for _ in range(12):
            u = random.randrange(1, p**3)
            x = (p*u)**2
            z1 = random.choice([1, -1])*p*u
            z2 = random.choice([1, -1])*pari('sqrt(%d/%d + O(%d^%d))' % (x - m, k, p, M))
            z3 = random.choice([1, -1])*pari('sqrt(%d/%d + O(%d^%d))' % (x + m, k, p, M))
            H1 = z2 - z3; H2 = m*R0 + R1*z1 - k*R3*z3
            if H1 == 0 or H2 == 0: continue
            fac = int(pari.hilbert(H1, k, p)) * int(pari.hilbert(H2, k, p))
            vals.add(fac)
        pred = quart(d, p)*quart(2, p)*leg(s2, p)*leg(R0, p)
        ntests += 1
        nconst += len(vals) == 1
        nagree += vals == {pred}
print('places p | k tested', ntests, 'constant over 12 random local points', nconst, 'equal to C4_d formula', nagree)

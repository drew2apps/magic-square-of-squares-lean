# Written with Claude (an AI model). rev_lawq: own check of LAWQ identity 2.1 and of the algebraic core of Theorem R.
# (i) For odd q | s1 s2: prod_{p|k} [q/pi_p]_4 = (2/q)^{[q|s1]} (N(tau)/q), Gaussian quartic symbols computed as
#     q^{(p-1)/4} mod p read through i -> iota_p = -c/d mod p (pi_p = c + d i, iota_p = image of i mod pi_p), with
#     pi = prod pi_p exactly the pi of the fibre T = pi tau^2 / g.  Also with pi_p replaced by conj, -pi_p, i pi_p.
# (ii) Theorem R's core: for f odd squarefree supported on primes q | s1 s2 with (2/q) = 1 (when q | s1) and with
#     (f/p) = 1 for p | k: prod_{p|k} (f/p)_4 = (f/g)(f/N)  (Jacobi), N = N(tau)/g.
import sys, math, random, itertools
from sympy import factorint, jacobi_symbol
sys.path.insert(0, '<workspace>/conductor/next/rev_lawq')
from rlib import gprime, gmul, prim, quart, leg
random.seed(int(sys.argv[1])); NF = int(sys.argv[2])
KS = [17, 41, 97, 73, 89, 113, 977, 2753, 1241, 697, 1513, 67609]
def gq(q, pp):
    """[q / pi_p]_4 as exponent j mod 4 (value i^j), pi_p = (c, d), p = c^2 + d^2"""
    c, d = pp; p = c*c + d*d
    iota = (-c * pow(d, -1, p)) % p
    v = pow(q % p, (p-1)//4, p)
    for j in range(4):
        if pow(iota, j, p) == v: return j
    raise ValueError
bad1 = bad2 = n1 = n2 = 0
for it in range(NF):
    k = random.choice(KS); ps = sorted(factorint(k))
    # random choice of conjugates / signs / units for each pi_p (the fibre uses the SAME pi)
    pis = []
    for p in ps:
        c, d = gprime(p)
        ch = random.choice([(c, d), (c, -d), (-c, -d), (-c, d)])
        pis.append(ch)
    pi = (1, 0)
    for x in pis: pi = gmul(pi, x)
    while True:
        r = random.randint(1, 80); s = random.randint(-80, 80)
        if math.gcd(r, s) == 1 and (r - s) % 2: break
    T0 = gmul(pi, gmul((r, s), (r, s))); g = math.gcd(T0[0], T0[1]); s1, s2 = T0[0]//g, T0[1]//g
    Ntau = r*r + s*s; assert Ntau % g == 0; N = Ntau // g
    assert s1*s1 + s2*s2 == k*N*N
    Q = [q for q in factorint(abs(s1*s2)) if q > 2]
    for q in Q:
        j = sum(gq(q, pp) for pp in pis) % 4
        lhs = {0: 1, 2: -1}.get(j, None)
        rhs = (leg(2, q) if s1 % q == 0 else 1) * jacobi_symbol(Ntau, q)
        n1 += 1
        if lhs != rhs: bad1 += 1
    good = [q for q in Q if not (s1 % q == 0 and leg(2, q) != 1)]
    for rr in range(1, min(4, len(good)) + 1):
        for qs in itertools.combinations(good, rr):
            f = math.prod(qs)
            if any(leg(f, p) != 1 for p in ps): continue
            lhs = math.prod(quart(f, p) for p in ps)
            rhs = jacobi_symbol(f, g) * jacobi_symbol(f, N) if g > 1 else jacobi_symbol(f, N)
            n2 += 1
            if lhs != rhs: bad2 += 1
print('identity 2.1: tested', n1, 'mismatches', bad1, '; Theorem R core identity: tested', n2, 'mismatches', bad2)

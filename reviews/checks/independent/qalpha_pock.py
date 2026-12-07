# Written with Claude (an AI model), 6 December 2026 (UTC), as an independent check (release 0.9.1).
# Independent primality proof of q_alpha by the Pocklington-Lehmer N-1 test (no PARI), plus BPSW evidence.
# Usage: python3 -I -B qalpha_pock.py <path to modp_classes.txt>
import sys, math
table = {}
for line in open(sys.argv[1]):
    p, r = map(int, line.split()); table.setdefault(p, set()).add(r)
Qp = sorted(table)
paper = [7,17,23,31,41,47,73,79,89,103,113,127,137,151,167,191,193,199,223,233,239,257,263,271,281,311,313,337,353,439,457,521,599,607]
print('34 primes of the paper == table primes:', Qp == paper, len(Qp), 'classes', sum(len(v) for v in table.values()))
def is_small_prime(p):
    if p < 2: return False
    i = 2
    while i * i <= p:
        if p % i == 0: return False
        i += 1
    return True
assert all(is_small_prime(p) for p in paper)
M = math.prod(paper)
A = 1 + 187 * 8 * M; B = 8 * M
q = A * A + B * B
print('digits of q:', len(str(q)), ' q mod 16 =', q % 16, ' 0<B<A:', 0 < B < A)
print('q =', q)
# Factor q-1: known part 16*M*..., then trial-divide the cofactor by small primes.
n1 = q - 1
F = 1; fac = {}
def add(p):
    global n1, F
    while n1 % p == 0:
        n1 //= p; F *= p; fac[p] = fac.get(p, 0) + 1
add(2)
for p in paper: add(p)
# trial division of the rest up to 10^6
p = 3
while p < 10**6:
    if n1 % p == 0 and is_small_prime(p): add(p)
    p += 2
print('factored part F of q-1:', {k: v for k, v in sorted(fac.items())})
print('log10 F = %.3f, log10 sqrt(q) = %.3f, F^2 > q: %s' % (math.log10(F), math.log10(q) / 2, F * F > q))
assert (q - 1) % F == 0 and all(is_small_prime(p) for p in fac)
# Pocklington: for each prime p | F find a with a^(q-1) = 1 and gcd(a^((q-1)/p) - 1, q) = 1.
ok = True
for p in sorted(fac):
    found = False
    for a in range(2, 200):
        if pow(a, q - 1, q) != 1:
            print('Fermat fails for a =', a, '=> q composite'); ok = False; break
        if math.gcd(pow(a, (q - 1) // p, q) - 1, q) == 1:
            found = True; break
    if not found: ok = False; print('no witness for', p)
print('Pocklington-Lehmer (F^2 > q, witnesses for all primes of F):', ok and F * F > q)
# BPSW-style evidence by two libraries
try:
    import gmpy2
    print('gmpy2.is_prime (MR, 25 rounds):', gmpy2.is_prime(q, 25),
          ' gmpy2.is_strong_bpsw_prp:', gmpy2.is_strong_bpsw_prp(q))
except Exception as e:
    print('gmpy2 unavailable', e)
try:
    import sympy
    print('sympy.isprime (BPSW):', sympy.isprime(q))
except Exception as e:
    print('sympy unavailable', e)

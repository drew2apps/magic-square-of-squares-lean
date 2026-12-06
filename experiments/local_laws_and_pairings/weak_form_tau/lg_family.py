"""Written by an AI model, not read by a person.

lg_family.py: the arithmetic identities used in Theorem LG-H of LG.md (the family (m, n) = (4 + N k, 3), N = 2 M_P,
M_P = 2^3 5^3 7^2 prod_{p <= P, p not dividing 70} p with P = 67,583 as in Proposition N).  It checks, for k = 1..12
and for a random 200-digit k: the six quotients f1..f6 are integers, their residues modulo 8, 7 and 3, f_i(0) = 1, and
that the derivative used for "no fixed divisor at 457" is a unit modulo 457.  It does NOT find a k with six prime values
(the numbers have about 29,000 to 116,000 digits); the existence of such k is Schinzel's Hypothesis H.
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_family.py
Deterministic.  Last line: # matches / # DIFFERS.
"""
import random, sys
sys.set_int_max_str_digits(0)
P = 67583
sieve = bytearray([1])*(P + 1); sieve[0] = sieve[1] = 0
for i in range(2, int(P**.5) + 1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
primes = [p for p in range(P + 1) if sieve[p]]
M = 2**3 * 5**3 * 7**2
for p in primes:
    if 70 % p: M *= p
N = 2*M
R = 1
for p in primes:
    if p not in (2, 5, 7, 13, 61, 457): R *= p
def Q1(m, n): return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
def Q2(m, n): return m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
ok = Q1(4, 3) == 457 and Q2(4, 3) == 793 == 13*61 and sieve[457] and sieve[13] and sieve[61]
ok &= M % 457**2 != 0 and (4*4**3 - 6*16*3 + 4*4*9 + 2*27) % 457 != 0
print('P =', P, ' number of primes <= P:', len(primes), ' digits of M_P:', len(str(M)), ' Q1(4,3) =', Q1(4, 3), ' Q2(4,3) =', Q2(4, 3))
rng = random.Random(7); ks = list(range(1, 13)) + [rng.randrange(10**199, 10**200)]
cnt = 0
for k in ks:
    m, n = 4 + N*k, 3
    vals = [(m, 4), (m - n, 1), (m + n, 7), (m*m + n*n, 25), (Q1(m, n), 457), (Q2(m, n), 793)]
    for j, (x, c) in enumerate(vals):
        ok &= x % c == 0; f = x//c
        ok &= f % 7 == 1 and f % 3 == 1 and (f % 8 == 1 or (j == 0 and f % 4 == 1)) and f % 5 == 1 and (j == 5 or f % 13 == 1)
        ok &= (f - 1) % R == 0                       # f = 1 modulo every prime <= P outside {2, 5, 7, 13, 61, 457}
        cnt += 1
print('%d (k, quotient) checks: integrality, f = 1 mod 3, 5, 7, mod 13 (except f6) and mod 8 (f1: mod 4), and modulo every other prime <= P except 13, 61, 457' % cnt)
print('# matches' if ok else '# DIFFERS')

"""Written by an AI model, not read by a person.

lg_closed.py: tests the closed forms LG-1 .. LG-6 of LG.md for the tuples tau+ = (2,1,1,7), tau- = (2,1,14,2)
against the exact local test of local_law_2_5/ll_lib.py (exact_allowed), on random ratios with a prescribed bad prime.
Also checks the explicit witnesses used in the proofs and finds the points needed at q = 17.
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_closed.py
Deterministic (seed 20261128).  Last line: # matches / # DIFFERS.
"""
import sys, random
from math import gcd
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'local_law_2_5'))
from ll_lib import exact_allowed, tuple_label, TAU, sqrt_m1, forms, value, vp

def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1)//2, p) == 1 else -1)
def passes(p, m, n):
    al = exact_allowed(p, m, n)
    a = tuple_label(TAU['tau+'], p) in al; b = tuple_label(TAU['tau-'], p) in al
    assert a == b                                       # LL-S
    return a
def Q1(m, n): return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
def Q2(m, n): return m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
def isprime(p): return p > 1 and all(p % q for q in range(2, int(p**.5) + 1))

def rule(case, p, a):
    """The closed form: does tau+- pass at the odd prime p in the given case (a = valuation of the quantity)?"""
    if case in ('m', 'n'):
        if p == 7: return False
        return True if p % 4 == 3 else leg(7, p) == 1
    if case in ('m-n', 'm+n'):
        return True if p % 4 == 3 else p % 8 == 1
    if case == 'm2+n2':
        if p in (5, 13): return a >= 2
        return leg(14, p) == 1
    if case == 'Q1': return leg(2, p) == 1 and leg(7, p) == 1
    if case == 'Q2': return leg(2, p) == leg(7, p)

rng = random.Random(20261128)
ok = True; total = 0
PR = [p for p in range(3, 200) if isprime(p)]
print('A. bad primes of m n (m^2-n^2)(m^2+n^2): exact test against the rule, valuations 1, 2, 3')
for case in ('m', 'n', 'm-n', 'm+n', 'm2+n2'):
    cnt = bad = 0; seen = set()
    for p in PR:
        if case == 'm2+n2' and p % 4 != 1: continue
        for a in (1, 2, 3):
            for _ in range(6):
                w = rng.randrange(1, 10**6); x = rng.randrange(1, 10**6)
                if w % p == 0 or x % p == 0: continue
                if case == 'm': m, n = p**a*w, x
                elif case == 'n': m, n = x, p**a*w
                elif case == 'm-n': m, n = x + p**a*w, x
                elif case == 'm+n': m, n = p**a*w - x, x
                else: m, n = (sqrt_m1(p, 12)*x + p**a*w) % p**12, x
                g = gcd(m, n); m //= g; n //= g
                if m == 0 or n == 0 or m*m == n*n or (p, m, n) in seen: continue
                if case in ('m', 'n', 'm-n', 'm+n') and (m*m + n*n) % p == 0: continue
                seen.add((p, m, n)); cnt += 1
                if passes(p, m, n) != rule(case, p, a): bad += 1
    print('  case p | %-6s: %5d distinct (prime, ratio) cases, %d against the rule' % (case, cnt, bad))
    total += cnt; ok &= bad == 0

print('B. primes of the octic m^8 + 14 m^4 n^4 + n^8 = Q1 Q2 (p = 1 mod 12): exact test against the rule')
for name, Q in (('Q1', Q1), ('Q2', Q2)):
    for want in (1, 2):
        cnt = bad = 0; seen = set()
        for p in [p for p in range(13, 800) if isprime(p) and p % 12 == 1]:
            for mu in [x for x in range(p) if Q(x, 1) % p == 0]:
                if want == 2:                           # Hensel lift of the root modulo p^2
                    d = (Q(mu + 1, 1) - Q(mu - 1, 1))//2   # not the derivative; use the difference quotient below
                    lift = [mu + p*j for j in range(p) if Q(mu + p*j, 1) % (p*p) == 0]
                    if len(lift) != 1: continue
                    mu2, mod = lift[0], p*p
                else: mu2, mod = mu, p
                for _ in range(2 if want == 1 else 1):
                    n = rng.randrange(1, 10**5)
                    if n % p == 0: continue
                    m = (mu2*n) % mod + mod*rng.randrange(1, 10**4)
                    if gcd(m, n) != 1 or (p, m, n) in seen: continue
                    a = vp(Q(m, n), p)
                    if (want == 1 and a != 1) or (want == 2 and a < 2): continue
                    seen.add((p, m, n)); cnt += 1
                    if passes(p, m, n) != rule(name, p, a): bad += 1
        print('  case p | %s, valuation %s: %5d distinct cases, %d against the rule' % (name, '1' if want == 1 else '>= 2', cnt, bad))
        total += cnt
        if want == 1: ok &= bad == 0

print('C. explicit witnesses of the proofs (classes computed directly, primes q = 1 mod 4, q < 400)')
def classes(q, m, n, u, v, tau):
    """Is d_j gamma_j(u, v) a square in Z_q x Z_q, all components units?"""
    io = sqrt_m1(q, 3) % q
    for d, f in zip(tau, forms(m, n)):
        z = value(f, u, v)
        for s in (1, -1):
            w = (d*(z[0] + s*io*z[1])) % q
            if w == 0 or leg(w, q) != 1: return False
    return True
cntC = badC = 0
for q in [q for q in range(13, 400) if isprime(q) and q % 4 == 1]:
    io = sqrt_m1(q, 3) % q; r = next(x for x in range(2, q) if leg(x, q) == -1)
    for _ in range(8):
        x = rng.randrange(1, q); w = rng.randrange(1, q)
        cases = []
        if leg(7, q) == 1:
            cases.append(('m', q*w, x, [(1, 1)])); cases.append(('n', x, q*w, [(1, 1)] if q % 8 == 1 else [(-1, 1)]))
        if q % 8 == 1 and leg(7, q) == 1:
            cases.append(('m-n', x + q*w, x, [(1, 0)])); cases.append(('m+n', q*w - x, x, [(1, 0)]))
            cases.append(('m2+n2', io*x + q*w, x, [(io, 1)]))
        for name, m, n, pts in cases:
            if m % q == 0 and n % q == 0: continue
            cntC += 1
            if not any(classes(q, m, n, c*u, c*v, TAU['tau+']) for (u, v) in pts for c in (1, r)): badC += 1
print('  %d distinct (case, prime, residue) checks of the points t = 1, -1, infinity, iota: %d failures' % (cntC, badC))
ok &= badC == 0
# the genus one curves at small primes: unit points for q | m - n (q = 1 mod 8) and q | m^2 + n^2 ((14/q) = 1)
for q in (17, 41, 73, 89, 97):
    io = sqrt_m1(q, 3) % q
    pts = [(u, v) for u in range(q) for v in range(q) if (u, v) != (0, 0)
           and all(leg(x, q) == 1 for x in (u - io*v, u + io*v, u - v, 7*(u + v)))]
    print('  q = %d | m - n: %d unit witnesses (u, v) mod q for n = 1 (e.g. %s)' % (q, len(pts), pts[:1]))
    ok &= len(pts) > 0
for q in (5, 13, 61, 101):
    io = sqrt_m1(q, 3) % q
    pts = [(u, v) for u in range(q) for v in range(q) if all(leg(x, q) == 1 for x in (v + u, v - u, 2*(1 + io)*u, 2*(1 + io)*v))]
    print('  q = %d | m^2 + n^2: %d unit witnesses (u, v) mod q for n = 1' % (q, len(pts)))
    ok &= (len(pts) > 0) == (q not in (5, 13))

print('D. the Jacobi products forced by the rules agree with reciprocity (4 | m, 7 | m^2 - n^2, n odd)')
cntD = badD = 0
def jac(a, n):
    a %= n; t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: t = -t
        a %= n
    return t if n == 1 else 0
for _ in range(4000):
    m = 4*rng.randrange(1, 10**6); n = 2*rng.randrange(1, 10**6) + 1
    if gcd(m, n) != 1 or (m*m - n*n) % 7: continue
    cntD += 1
    c = m*m + n*n
    if not (c % 8 == 1 and Q1(m, n) % 8 == 1 and Q2(m, n) % 8 == 1 and jac(7, c) == 1 and jac(7, Q1(m, n)) == 1
            and jac(7, Q2(m, n)) == 1 and (m*m - n*n) % 8 == 7): badD += 1
print('  %d ratios: (2/N) = (7/N) = 1 for N = m^2+n^2, Q1, Q2 and m^2-n^2 = 7 mod 8; %d failures' % (cntD, badD))
ok &= badD == 0
print('total distinct exact-test cases in A and B: %d' % total)
print('# matches' if ok else '# DIFFERS')

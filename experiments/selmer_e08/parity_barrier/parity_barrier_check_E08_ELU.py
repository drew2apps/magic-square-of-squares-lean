# Written by an AI model (the conductor), not read by a person.
# Independent check (no PARI) of PARITY_NOTE.md Result 1 for w(E08) and w(ELU), using the repo's own Tate's algorithm
# and local root numbers (scripts/second_descent/lball_exact.py at d477b59).
import sys, math, random
import os  # I25
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), 'scripts', 'second_descent'))  # I25: was the conductor's clone, /home/claude/conductor/index/repo/scripts/second_descent
import lball_exact as L
def leg(a, p): return L.legendre(a, p)
def primes(n): return sorted(L.factor_certified(n)) if abs(n) > 1 else []
def v2(n): return (n & -n).bit_length() - 1
def w_E08(m, n):
    a, b = m*m - n*n, m*m + n*n
    w = (1 if v2(m*n) == 1 else -1) * -1
    for p in primes(m*n):
        if p != 2: w *= -1
    for p in primes(b): w *= -1
    for p in primes(a): w *= -leg(-1, p)
    return w
def w_ELU(m, n):
    a, b = m*m - n*n, m*m + n*n
    w = 1
    for p in primes(a): w *= -1
    for p in primes(b): w *= -1
    for p in primes(m*n):
        if p != 2: w *= -leg(-1, p)
    return w
def curve(e2, e3):  # y^2 = x(x-e2)(x-e3) -> [a1,a2,a3,a4,a6]
    return (0, -(e2 + e3), 0, e2*e3, 0)
def run(pairs):
    res = {'E08': [0, 0, 0], 'ELU': [0, 0, 0]}; bad = []
    for m, n in pairs:
        a, b = m*m - n*n, m*m + n*n
        for name, cv, f in (('E08', curve(a*a, b*b), w_E08), ('ELU', curve(4*m*m*n*n, b*b), w_ELU)):
            LD = L.local_data(cv); w = LD['w_local']
            if w is None: res[name][2] += 1; continue
            if w == f(m, n): res[name][0] += 1
            else: res[name][1] += 1; bad.append((name, m, n, w))
    return res, bad
if __name__ == '__main__':
    small = [(m, n) for m in range(2, 61) for n in range(1, m) if math.gcd(m, n) == 1 and (m - n) % 2]
    random.seed(20261204)
    big = []
    while len(big) < 300:
        m = random.randrange(2, 10**5); n = random.randrange(1, m)
        if math.gcd(m, n) == 1 and (m - n) % 2: big.append((m, n))
    for lab, P in (('all m<=60', small), ('300 random m<1e5', big)):
        r, bad = run(P)
        print(lab, len(P), 'pairs; [agree, disagree, w_2 not implemented]:', r, 'first disagreements:', bad[:5])

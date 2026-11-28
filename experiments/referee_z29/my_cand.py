# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person.
Cand(m, n) of THEOREM_E_LEAN_READY.md s1, implemented from the prose alone (before reading theorem_e.py), and a second,
independent implementation from the ORIGINAL definition (PAIRING_CONJECTURE.md C2, as restated by z23 s1:
(a) every odd prime of delta divides mn; (b) a prime = +-3 (8) of mn divides delta iff v_p(mn) odd; (c) mn even:
2 | delta iff v_2(mn) even; mn odd: delta = +-1 (8); (d) (delta/q) = 1 for q = 1 (4), q | (m^2-n^2)(m^2+n^2)),
by enumerating all squarefree divisors of 2*rad(mn) and testing (a)-(d) literally."""
import math
from itertools import combinations
from sympy import factorint

def H2(m, n):
    mn = m*n
    return mn % 4 == 0 or (mn % 2 == 1 and ((m - n) % 8 == 0 or (m + n) % 8 == 0))

def leg(a, q):
    return pow(a % q, (q - 1)//2, q) == 1

def cand_prose(m, n):
    """THEOREM_E_LEAN_READY.md s1, word for word."""
    if not H2(m, n): return set()
    mn = m*n; f = factorint(mn)
    P3 = [p for p, e in f.items() if p % 8 in (3, 5) and e % 2 == 1]
    P1 = [p for p in f if p % 8 in (1, 7)]
    eps = 2 if (mn % 2 == 0 and f.get(2, 0) % 2 == 0) else 1
    base = eps*math.prod(P3)
    Q = [q for q in factorint((m*m - n*n)*(m*m + n*n)) if q % 4 == 1]
    out = set()
    for k in range(len(P1) + 1):
        for T in combinations(P1, k):
            d = base*math.prod(T)
            if mn % 2 == 1 and d % 8 not in (1, 7): continue
            if all(leg(d, q) for q in Q): out.add(d)
    return out

def cand_orig(m, n):
    """PAIRING_CONJECTURE.md C2 (z23's restatement), by literal enumeration; H2 assumed by the definition."""
    if not H2(m, n): return set()
    mn = m*n; f = factorint(mn)
    rad2 = [2] + [p for p in f if p != 2]
    QQ = [q for q in factorint((m*m - n*n)*(m*m + n*n)) if q % 2 == 1]
    out = set()
    for k in range(len(rad2) + 1):
        for S in combinations(rad2, k):
            d = math.prod(S)
            # (a) automatic (S from primes of 2mn); (b)
            if any((p in S) != (f[p] % 2 == 1) for p in f if p % 8 in (3, 5)): continue
            # (c)
            if mn % 2 == 0:
                if (2 in S) != (f[2] % 2 == 0): continue
            else:
                if d % 8 not in (1, 7): continue
            # (d) original wording: delta is +- a square modulo every odd prime q | (m^2-n^2)(m^2+n^2)
            if not all(leg(d, q) or leg(-d, q) for q in QQ): continue
            out.add(d)
    return out

def partner(m, n):
    M, N = m + n, m - n
    if (m*n) % 2 == 1: M, N = M//2, N//2
    return M, N

if __name__ == '__main__':
    import sys
    H = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    tot = diff = 0
    for m in range(2, H + 1):
        for n in range(1, m):
            if math.gcd(m, n) != 1: continue
            tot += 1
            a, b = cand_prose(m, n), cand_orig(m, n)
            if a != b:
                diff += 1
                if diff <= 5: print('differs', m, n, a, b)
    print('ratios m <= %d: %d; Cand (prose of the Lean-ready note) != Cand (original definition C2): %d' % (H, tot, diff))
    print('# matches' if diff == 0 else '# DIFFERS')

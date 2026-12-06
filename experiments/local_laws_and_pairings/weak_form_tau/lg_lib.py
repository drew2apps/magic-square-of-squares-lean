"""Written by an AI model, not read by a person.

lg_lib.py: functions shared by lg_tables.py and lg_exact.py (no output of its own).  The same code as in lg_search.py:
closed forms at bad primes (Theorem LG-C), enumeration of P^1(F_p) at good primes, residue tables for tau+ = (2,1,1,7)
(tau- passes with it, LL-S).
"""
from math import isqrt
import numpy as np
TAUP = (2, 1, 1, 7)
WIN1, WIN3 = 67583, 1154
def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1)//2, p) == 1 else -1)
def Q1(m, n): return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
def Q2(m, n): return m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
def primes_upto(N):
    s = bytearray([1])*(N + 1); s[0] = s[1] = 0
    for i in range(2, isqrt(N) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [p for p in range(N + 1) if s[p]]
def chitab(p):
    c = -np.ones(p, dtype=np.int8); c[(np.arange(1, p, dtype=np.int64)**2) % p] = 1; c[0] = 0
    return c
def sqrtm1(p): return next(x for x in range(2, p) if (x*x + 1) % p == 0)
def good_rows(p, MU, NN):
    """For arrays MU, NN (ratios MU:NN modulo p, good residues): does tau+ pass at p?  Enumerates t in P^1(F_p)."""
    MU = np.asarray(MU, dtype=np.int64).reshape(-1, 1) % p; NN = np.asarray(NN, dtype=np.int64).reshape(-1, 1) % p
    c = chitab(p); u = np.concatenate([np.arange(p, dtype=np.int64), [1]]).reshape(1, -1)
    v = np.concatenate([np.ones(p, dtype=np.int64), [0]]).reshape(1, -1)
    re = [MU*v, NN*v, (MU + NN)*(u - v), (MU - NN)*(u - v)]; im = [NN*u, -MU*u, (MU - NN)*(u + v), (MU + NN)*(u + v)]
    if p % 4 == 1:
        io = sqrtm1(p); npos = np.zeros((MU.shape[0], p + 1), dtype=np.int8); nneg = npos.copy()
        for d, a, b in zip(TAUP, re, im):
            for s in (1, -1):
                x = c[(d*(a + s*io*b)) % p]; npos += x == 1; nneg += x == -1
        return (((npos == 0) | (nneg == 0)) & (npos + nneg >= 7)).any(axis=1)
    okk = np.ones((MU.shape[0], p + 1), dtype=bool)
    for a, b in zip(re, im): okk &= c[(a*a + b*b) % p] == 1
    return okk.any(axis=1)
def bad_rule(p, m, n):
    """Closed form at an odd prime p >= 11 dividing m n (m^4 - n^4) Q1 Q2; None if p is good for the ratio."""
    if (m*n) % p == 0: return p % 4 == 3 or leg(7, p) == 1
    if (m*m - n*n) % p == 0: return p % 4 == 3 or p % 8 == 1
    if (m*m + n*n) % p == 0: return leg(14, p) == 1 and (p != 13 or (m*m + n*n) % 169 == 0)
    if Q1(m, n) % p == 0: return leg(2, p) == 1 and leg(7, p) == 1
    if Q2(m, n) % p == 0: return leg(14, p) == 1
    return None
def table(p):
    """T[r], r = m/n mod p (index p: n = 0): tau+ passes at p (bad residues: closed forms, valuation 1; at 13 the two
    residues with 13 | m^2 + n^2 are False here).  G marks the good residues."""
    T = np.zeros(p + 1, dtype=bool); G = np.zeros(p + 1, dtype=bool)
    good = [r for r in range(p) if bad_rule(p, r, 1) is None]
    if good:
        T[good] = True if p % 8 == 3 else good_rows(p, good, [1]*len(good))
        G[good] = True
    for r in range(p):
        b = bad_rule(p, r, 1)
        if b is not None: T[r] = b and not (p == 13 and (r*r + 1) % 13 == 0)
    T[p] = bad_rule(p, 1, 0)
    return T, G

# Written by an AI model (Claude), 4 Dec 2026; not read by a person.
# The closed "matrix rule" for dim Sel_2(E_08) of PROOF.md (Theorem 1), implemented
# from that text: unknowns beta, gamma, x_q, z_p, y_s and one F_2-equation per prime.
# Also: the local images W_v predicted by Lemmas 2-7, in the coordinates of arith.sqclass,
# for comparison with the certified images of descent2.py.
# Independent of the repository's selm.py.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from math import gcd
from arith import factor, legendre, val


def lbit(a, p):
    """0 if a is a nonzero square mod the odd prime p, 1 otherwise (p must not divide a)."""
    s = legendre(a, p)
    assert s != 0
    return 0 if s == 1 else 1


def rank_f2(rows):
    piv = {}
    for v in rows:
        for q in sorted(piv, reverse=True):
            if v >> q & 1:
                v ^= piv[q]
        if v:
            piv[v.bit_length() - 1] = v
            # keep reduced only by top bit; fine for rank
    return len(piv)


def rule_dim(m, n):
    assert gcd(m, n) == 1 and (m - n) % 2 == 1 and m * n != 0
    a, b, mn = m * m - n * n, m * m + n * n, m * n
    P = [p for p in factor(mn) if p != 2]          # odd primes of mn
    Q = sorted(factor(b))                          # primes of b (all = 1 mod 4)
    Sa = sorted(factor(a))
    S1 = [s for s in Sa if s % 4 == 1]             # primes = 1 mod 4 of a
    assert all(q % 4 == 1 for q in Q)
    v2 = val(mn, 2)
    use_gamma = v2 >= 2
    # unknown indices
    idx = {}
    for name in (["beta"] + (["gamma"] if use_gamma else [])
                 + [("x", q) for q in Q] + [("z", p) for p in P] + [("y", s) for s in S1]):
        idx[name] = len(idx)
    rows = []
    # row for odd p | mn: (d1/p) = 1 with d1 = prod q^x * prod s^y
    for p in P:
        r = 0
        for q in Q:
            if lbit(q, p):
                r |= 1 << idx[("x", q)]
        for s in S1:
            if lbit(s, p):
                r |= 1 << idx[("y", s)]
        rows.append(r)
    # row for q | b: (d2/q) = 1 with d2 = (-1)^beta 2^gamma prod p^z prod s^y; (-1/q) = 1
    for q in Q:
        r = 0
        if use_gamma and lbit(2, q):
            r |= 1 << idx["gamma"]
        for p in P:
            if lbit(p, q):
                r |= 1 << idx[("z", p)]
        for s in S1:
            if lbit(s, q):
                r |= 1 << idx[("y", s)]
        rows.append(r)
    # row for s | a, s = 1 mod 4: (d1 d2 / s^(2 y_s) | s) = 1
    for s in S1:
        r = 0
        for q in Q:
            if lbit(q, s):
                r |= 1 << idx[("x", q)]
        if use_gamma and lbit(2, s):
            r |= 1 << idx["gamma"]
        for p in P:
            if lbit(p, s):
                r |= 1 << idx[("z", p)]
        rows.append(r)
    # row at 2 when v2(mn) >= 2: d1 = 1 mod 8
    if use_gamma:
        r = 0
        for q in Q:
            if q % 8 == 5:
                r |= 1 << idx[("x", q)]
        for s in S1:
            if s % 8 == 5:
                r |= 1 << idx[("y", s)]
        rows.append(r)
    return len(idx) - rank_f2(rows), len(idx)


def predicted_W(m, n, p):
    """Predicted local image (Lemmas 2-7 of PROOF.md) as a set of bit vectors in the
    coordinates of descent2.local_vec: bits of class(d1) then bits of class(d2)."""
    a, b, mn = m * m - n * n, m * m + n * n, m * n
    from descent2 import bits_to_int
    out = set()
    if p == 0:  # d1 > 0
        for s2 in (0, 1):
            out.add(bits_to_int((0, s2)))
        return out
    if p == 2:
        cls = [(v, s, t) for v in (0, 1) for s in (0, 1) for t in (0, 1)]
        if val(mn, 2) == 1:   # d1 in {1,5}, d2 of even valuation
            for c1 in cls:
                for c2 in cls:
                    if c1[0] == 0 and c1[1] == 0 and c2[0] == 0:
                        out.add(bits_to_int(c1 + c2))
        else:                 # d1 a 2-adic square
            for c2 in cls:
                out.add(bits_to_int((0, 0, 0) + c2))
        return out
    cls = [(v, u) for v in (0, 1) for u in (0, 1)]
    for c1 in cls:
        for c2 in cls:
            if mn % p == 0:
                ok = c1 == (0, 0)
            elif b % p == 0:
                ok = c2 == (0, 0)
            elif a % p == 0 and p % 4 == 1:
                ok = c1 == c2
            elif a % p == 0 and p % 4 == 3:
                ok = c1[0] == 0 and c2[0] == 0
            else:
                raise ValueError("good prime")
            if ok:
                out.add(bits_to_int(c1 + c2))
    return out

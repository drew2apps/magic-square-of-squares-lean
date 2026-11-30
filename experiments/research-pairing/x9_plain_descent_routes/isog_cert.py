#!/usr/bin/env python3
"""X9: per-class exclusion certificates for the 2-isogeny descent of isog.py, in a Lean-friendly form:
for each excluded d (of Sel^phi(E) or Sel^phihat(E')), either the real place, or a prime power M = p^k such that
  N^2 = d X^4 + a X^2 Z^2 + c Z^4   (c = b/d)
has no solution mod M with (X, Z) not both divisible by p (projective enumeration: Z = 1, X mod M; and p | Z, X = 1;
scaling (X, Z) by a unit multiplies the value by a fourth power, so this covers every primitive pair).
A rational point gives such a primitive pair (clear denominators), so such an M excludes d.

Written by an AI model (X9), not read by a person.

usage: python3 isog_cert.py a b      (curve y^2 = x(x^2 + a x + b))
"""
import sys, json
from isog import selmer, real_soluble, sqfree_divisors

def squares_mod(M):
    s = bytearray(M)
    for r in range(M):
        s[r * r % M] = 1
    return s

def excluded_mod(d, a, c, p, M, sq):
    for X in range(M):
        if sq[(d * X**4 + a * X * X + c) % M]:
            return False
    for Z in range(0, M, p):
        if sq[(d + a * Z * Z + c * Z**4) % M]:
            return False
    return True

def certify(a, b, maxexp={2: 8}, default_k=3, maxM=10**6):
    sel, excl = selmer(a, b)
    out = {}
    cache = {}
    for d, place in excl.items():
        c = b // d
        if place == 'inf':
            assert not real_soluble(d, a, c)
            out[d] = 'inf'; continue
        found = None
        from sympy import factorint
        places = sorted(set(factorint(abs(2 * b * (a * a - 4 * b)))))
        mods = sorted((p ** k, p) for p in places for k in range(1, maxexp.get(p, default_k) + 1) if p ** k <= maxM)
        for M, p in mods:
            if M not in cache: cache[M] = squares_mod(M)
            if excluded_mod(d, a, c, p, M, cache[M]):
                found = M; break
        out[d] = found if found else 'p-adic only at %d (no modulus <= %d)' % (place, maxM)
    return sel, out

if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2])
    for (A, B, name) in [(a, b, 'phi'), (-2 * a, a * a - 4 * b, 'phihat')]:
        sel, out = certify(A, B)
        mods = {}
        for d, v in out.items():
            mods[str(v)] = mods.get(str(v), 0) + 1
        print(json.dumps(dict(curve=[A, B], part=name, selmer=sel, excluded=len(out), by_modulus=mods,
                              detail={str(k): v for k, v in out.items()})))

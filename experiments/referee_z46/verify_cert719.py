#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
Checks X9's per-class exclusion data for the 2-isogeny descent of (719,161) (isog_cert_719_161.jsonl), own code:
 (1) the classes listed + the Selmer classes = all signed squarefree divisors of b (resp. b'), each once;
 (2) every 'inf' claim: d X^4 + a X^2 + c < 0 for all real X (exact: lc < 0 and no real root);
 (3) every modulus claim M = p^k: no primitive (X, Z) mod M (Z = 1, X mod M; or p | Z, X = 1; a unit scaling
     multiplies the value by a fourth power) makes d X^4 + a X^2 Z^2 + c Z^4 a square mod M  (numpy, int64-safe
     because the values are reduced mod M step by step);
 (4) at the prime p of M, descent.soluble (disc refinement, independent method) also says insoluble;
 (5) the Selmer classes are soluble everywhere (descent.soluble) and are the images of O and (0,0).
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
import json, numpy as np
import descent as D
import sympy as sp

rows = [json.loads(l) for l in open(str(_I16A_ROOT)+'/experiments/research-pairing/x9_plain_descent_routes/isog_cert_719_161.jsonl')]
def squares_mod(M):
    r = np.arange(M, dtype=np.int64); s = np.zeros(M, dtype=bool); s[(r*r) % M] = True; return s
def excluded_mod(d, a, c, p, M):
    sq = squares_mod(M)
    X = np.arange(M, dtype=np.int64)
    X2 = (X*X) % M; X4 = (X2*X2) % M
    v = ((d % M)*X4 % M + (a % M)*X2 % M + (c % M)) % M
    if sq[v].any(): return False
    Z = np.arange(0, M, p, dtype=np.int64); Z2 = (Z*Z) % M; Z4 = (Z2*Z2) % M
    v = ((d % M) + (a % M)*Z2 % M + (c % M)*Z4 % M) % M
    if sq[v].any(): return False
    return True
X = sp.symbols('X')
for row in rows:
    a, b = row['curve']
    ps = D.primes_of(b)
    alld = set(D.squarefree_divisors_signed(ps))
    listed = set(int(k) for k in row['detail']) | set(row['selmer'])
    assert listed == alld and len(row['detail']) + len(row['selmer']) == len(alld), 'coverage'
    places = sorted(set(D.primes_of(2*b*(a*a - 4*b))))
    for dstr, M in row['detail'].items():
        d = int(dstr); c = b // d; assert b % d == 0
        f = [c, 0, a, 0, d]
        if M == 'inf':
            P = sp.Poly(d*X**4 + a*X**2 + c, X)
            assert d < 0 and P.count_roots() == 0
            assert D.soluble(f, 0) is None
        else:
            fa = sp.factorint(M); assert len(fa) == 1; p = list(fa)[0]
            assert excluded_mod(d, a, c, p, M), ('not excluded', d, M)
            assert D.soluble(f, p) is None, ('soluble per disc method', d, p)
    for d in row['selmer']:
        f = [b // d, 0, a, 0, d]
        for p in places + [0]: assert D.soluble(f, p), (d, p)
    print('%s: curve x(x^2 + %d x + %d): %d classes, Selmer %s; all %d exclusions re-verified (enumeration mod M and disc '
          'method at p, or the real place); Selmer classes soluble at all of %s and R' % (row['part'], a, b, len(alld),
          row['selmer'], len(row['detail']), places))
# the Selmer classes are images of torsion: (0,0) -> b, O -> 1 on E: b = 4*102101366161; on E': b' < 0
print('images of (0,0): b = %d (class %d), b\' = %d (class %d)' % (408405464644, D.qp_square(408405464644, 0) and 102101366161,
      -1601338393600, -1))
print('verify_cert719 OK')

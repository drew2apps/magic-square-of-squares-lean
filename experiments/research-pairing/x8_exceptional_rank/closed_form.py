#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Closed forms (derived by hand, report R8) checked on the 291 curves of sha_data_420.jsonl (a, b, k prime, s odd, (b/k)=+1):
 (1) (b/a) = -(-1/s) sgn(b0);  (2) (k/a) = -(-1/s) (-2/(r-s));
 (3) (b/k)_4 = [sgn(b0)/pi]_4 * [(1+i)/pi]_4^(-1),  pi = r + i s,  computed with the supplementary law
     [(1+i)/pi]_4 = i^((A - B - B^2 - 1)/4) for the primary associate A + B i of pi;  [-1/pi]_4 = (-1)^((k-1)/4);
 (4) the 2-adic factor is 1;  and the resulting pairing value  (b/k)_4 * (k/a)^[(b/a) = -1]  against the exact result."""
import json, sys
from sympy import jacobi_symbol as J
def q4(x, p): return 1 if pow(x % p, (p - 1) // 4, p) == 1 else -1
def primary(A, B):
    # associates of A + Bi: (A,B), (-B,A), (-A,-B), (B,-A); primary: A odd, B even, A + B = 1 mod 4 (equivalently pi = 1 mod 2+2i)
    for (x, y) in ((A, B), (-B, A), (-A, -B), (B, -A)):
        if x % 2 == 1 and y % 2 == 0 and (x + y) % 4 == 1:
            return x, y
    raise ValueError
def ipow(e):  # i^e as complex-ish tuple
    return [(1, 0), (0, 1), (-1, 0), (0, -1)][e % 4]
exact = {}
for l in open("ct_check_420.txt"):
    if "dimSel" in l:
        f = l.split(); exact[(int(f[0]), int(f[1]))] = -1 if int(f[8]) == 0 else 1
n = bad = 0
for (r, s), ex in sorted(exact.items()):
    a, b0, k = r*r + 2*r*s - s*s, r*r - 2*r*s - s*s, r*r + s*s; b = abs(b0); sg = 1 if b0 > 0 else -1
    ok1 = J(b, a) == -J(-1, s) * sg
    ok2 = J(k, a) == -J(-1, s) * J(-2, r - s)
    A, B = primary(r, s)
    e = (A - B - B*B - 1)
    assert e % 4 == 0
    w = ipow(e // 4)              # [(1+i)/pi]_4
    assert w[1] == 0, "expected +-1"
    sym_1pi = w[0]
    m1 = (-1) ** ((k - 1) // 4)
    pred_q4 = (m1 if sg == -1 else 1) * sym_1pi
    ok3 = pred_q4 == q4(b, k)
    pairing = q4(b, k) * (J(k, a) if J(b, a) == -1 else 1)
    ok4 = pairing == ex
    n += 1
    if not (ok1 and ok2 and ok3 and ok4):
        bad += 1; print("FAIL", r, s, ok1, ok2, ok3, ok4)
print("curves", n, "all four checks hold on", n - bad)

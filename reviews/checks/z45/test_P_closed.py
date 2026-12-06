#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.
X8's intermediate formula of Theorem P on z45's fresh curves (test_P_420_3000.jsonl):
 E side: <xi, eta> = (b/k)_4 * (k/a)^[ (b/a) = -1 ];  twist: (a/k)_4 * (k/b)^[ (a/b) = -1 ].
Quartic symbol (x/k)_4 = x^((k-1)/4) mod k (k = 1 mod 4 prime, (x/k) = 1).  Compared with PARI's R (R = 0 <=> pairing -1)."""
import json
def leg(x, p): 
    t = pow(x % p, (p - 1) // 2, p); return 1 if t == 1 else -1
def quart(x, p):
    t = pow(x % p, (p - 1) // 4, p); assert t in (1, p - 1); return 1 if t == 1 else -1
n = ok = 0
for l in open("test_P_420_3000.jsonl"):
    d = json.loads(l); r, s = d["r"], d["s"]
    a = r*r + 2*r*s - s*s; b = abs(r*r - 2*r*s - s*s); k = r*r + s*s
    A, B = (a, b) if d["side"] == "E" else (b, a)
    val = quart(B, k) * (leg(k, A) if leg(B, A) == -1 else 1)
    n += 1; ok += (val == -1) == (d["R"] == 0)
print("curves", n, "closed formula agrees with PARI", ok)

#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.
For the analytic-rank-0 curves of test_P_an.txt: the analytic order of Sha, L(E,1)/ellbsd(E) (BSD predicts it equals
#Sha; numerical, tier D).  Prediction from Theorem P: non-exceptional class -> 2-part of #Sha is exactly 4 (Sha[2] =
(Z/2)^2 with non-degenerate pairing); exceptional class with rank 0 -> 2-part >= 16 (pairing trivial on Sha[2])."""
import json, cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10 ** 9)
for l in open("test_P_an.txt"):
    if not l.startswith("{"): continue
    d = json.loads(l)
    if d["anrank"] != 0: continue
    r, s = d["r"], d["s"]
    a = r*r + 2*r*s - s*s; b = abs(r*r - 2*r*s - s*s)
    A, B = (a, b) if d["side"] == "E" else (b, a)
    E = pari.ellinit([0, A*A - B*B, 0, -A*A*B*B, 0])
    L1 = pari.lfun(E, 1)
    sha = float(L1 / pari.ellbsd(E))
    S = round(sha); v2 = 0; t = S
    while t and t % 2 == 0: t //= 2; v2 += 1
    ok = (v2 == 2) if d["pred"] == 0 else (v2 >= 4)
    print(r, s, d["side"], "X16", d["X16"], "pred", d["pred"], "Sha_an %.6f" % sha, "2-part 2^%d" % v2, "consistent" if ok else "INCONSISTENT")

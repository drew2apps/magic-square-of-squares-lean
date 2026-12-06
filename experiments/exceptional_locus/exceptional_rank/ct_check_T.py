#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.
Second program for the pairing pattern: the repository's exact complete 2-descent with the Cassels-Tate pairing
(scripts/census/g1_full/rank_second.py: full_selmer2, DFull.pairing; used by rank0_ct.py, reviewed z7) on E^(-1) = E(b, a),
roots (0, -b^2, a^2), for the prime-case curves with b = 7 (mod 8) and (a/k) = +1 (sha_data_T_420.jsonl).  Compares the bound
dim Sel^2 - 2 - rank(pairing) with PARI's R and with the conjectured law
    rank 0  <=>  floor((X + 1)/8) odd, X = r - s (s odd), r + s (s even)   (given a, b, k prime, b = 7 mod 8, (a/k) = +1)."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, json, random, time
sys.path.insert(0, str(_I16A_ROOT)+"/scripts/census/g1_full")
import rank_second as RS
def bound(es, seed):
    bad, loc, sel, kum, enc, places = RS.full_selmer2(es, random.Random(seed))
    Ds = [RS.DFull(es, s_) for s_ in sel]
    Mx = [[Ds[i].pairing(b_)[0] for b_ in sel] for i in range(len(sel))]
    for i in range(len(sel)):
        assert Mx[i][i] == 1
        for j in range(len(sel)): assert Mx[i][j] == Mx[j][i]
    rho = len(RS.f2_span([sum((0 if v == 1 else 1) << j for j, v in enumerate(r)) for r in Mx]))
    return len(sel), rho
rows = [json.loads(l) for l in open(sys.argv[1])]
lim = int(sys.argv[2]); n = agreeP = agreeL = 0
for d in rows[:lim]:
    r, s = d["r"], d["s"]
    a, b = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s)
    es = sorted([0, -b*b, a*a])      # E^(-1) = E(b, a)
    t0 = time.time()
    try:
        res = {bound(es, sd) for sd in (1, 2)}
    except AssertionError as ex:
        print(r, s, "REFUSED by rank_second.py (its local-point sampler):", ex, flush=True); n += 1; continue
    assert len(res) == 1, res
    (dim, rho), = res
    bd = dim - 2 - rho
    X = r - s if s % 2 else r + s
    law = 0 if ((X + 1) // 8) % 2 == 1 else 2
    n += 1; agreeP += bd == d["R"]; agreeL += bd == law
    print(r, s, "dimSel", dim, "pairing rank", rho, "bound", bd, "PARI R", d["R"], "law", law, "%.1fs" % (time.time() - t0), flush=True)
print("curves", n, "(refusals counted in n)", "agree with PARI", agreeP, "agree with law", agreeL)

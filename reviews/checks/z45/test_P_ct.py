#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.

Second program for Theorem P on fresh curves: the repository's exact complete 2-descent + Cassels-Tate pairing
(scripts/census/g1_full/rank_second.py: full_selmer2, DFull.pairing; imported read-only, not modified) on the curves of
test_P_*.jsonl (z45's PARI run).  Bound = dim Sel^2 - 2 - rank(pairing matrix); compared with the law (pred) and
PARI's R.  Two random seeds per curve (local points differ); a curve the sampler refuses is counted as refused.
Usage: test_P_ct.py FILE LIMIT_PER_SIDE
"""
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
        for j in range(len(sel)):
            assert Mx[i][j] == Mx[j][i]
    rho = len(RS.f2_span([sum((0 if v == 1 else 1) << j for j, v in enumerate(r)) for r in Mx]))
    return len(sel), rho

rows = [json.loads(l) for l in open(sys.argv[1])]
lim = int(sys.argv[2])
cnt = {"E": 0, "T": 0}
st = dict(n=0, law=0, pari=0, refused=0)
for d in rows:
    if cnt[d["side"]] >= lim:
        continue
    r, s = d["r"], d["s"]
    a, b = r * r + 2 * r * s - s * s, abs(r * r - 2 * r * s - s * s)
    A, B = (a, b) if d["side"] == "E" else (b, a)
    es = sorted([0, -A * A, B * B])
    t0 = time.time()
    try:
        res = {bound(es, sd) for sd in (11, 12)}
    except Exception as ex:
        st["refused"] += 1
        print("refused", r, s, d["side"], repr(ex)[:80], flush=True)
        continue
    assert len(res) == 1, res
    (dim, rho), = res
    bd = dim - 2 - rho
    cnt[d["side"]] += 1
    st["n"] += 1; st["law"] += bd == d["pred"]; st["pari"] += bd == d["R"]
    print(r, s, d["side"], "X16", d["X16"], "dimSel", dim, "rho", rho, "bound", bd, "law", d["pred"], "PARI", d["R"],
          "%.1fs" % (time.time() - t0), flush=True)
print("SUMMARY", st, cnt)

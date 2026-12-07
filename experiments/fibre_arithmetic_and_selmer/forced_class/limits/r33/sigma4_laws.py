# Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (source `r33/sigma4_laws.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Test candidate symbols against sigma_4 data (round 33; AI-written, unreviewed).
Usage: python3 -I sigma4_laws.py FEATURES_DIR OUT.txt SIGMA4.jsonl [more.jsonl ...]"""
import sys, json, itertools
sys.path.insert(0, sys.argv[1])
from features import feats
out = open(sys.argv[2], "w")
pts = {}
for fn in sys.argv[3:]:
    for l in open(fn):
        d = json.loads(l)
        if d.get("sigma4") in (1, -1): pts[d["p"]] = (d["p"], d["r"], d["s"], d["sigma4"])
pts = sorted(pts.values())
def say(*a):
    print(*a); print(*a, file=out)
say(len(pts), "decided;", sum(x[3] == -1 for x in pts), "with sigma4 = -1")
for x in pts: say(x)
F = [(x, feats(*x[:3])) for x in pts]
names = sorted(F[0][1]); best = []
for k in (1, 2, 3):
    for combo in itertools.combinations(names, k):
        agree = tot = 0
        for x, f in F:
            vals = [f[c] for c in combo]
            if any(v is None or v == 0 for v in vals): continue
            pr = 1
            for v in vals: pr *= v
            tot += 1; agree += (pr == x[3])
        if tot >= max(5, len(pts)//2):
            best.append((round(max(agree, tot-agree)/tot, 3), tot, agree, combo))
best.sort(key=lambda b: (-b[0], -b[1], len(b[3])))
for b in best[:25]: say(b)

# Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (source `r33/level2.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person. INT31b (release 0.9.1, REF091 item 18): the sys.path entry "." is now
# this file's own folder, so that the sibling import works from any working folder; nothing else changed.
"""Level-2 targets from the data (round 33; AI-written, unreviewed). Usage: python3 -I level2.py DATA.jsonl
On a curve with full 2-torsion and Sel^2 of dimension 4 that contains the forced class, ellrank's bounds give:
hi = 0: the extra Selmer classes are killed at the level of 2-descent (isogeny descent or pairing) -> target -1;
lo = 2: they are points -> target +1; otherwise undecided."""
import sys, json, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from features import feats
rows = [json.loads(l) for l in open(sys.argv[1])]
def target(cur):
    if cur.get("sel2") != 4: return None
    if cur["hi"] == 0: return -1
    if cur["lo"] == 2: return 1
    return None
# 1. validation on E' (odd member, family F with N prime): Theorem B predicts -1 iff s = 4 mod 8
V = collections.Counter()
for d in rows:
    if d["p"] % 8 != 1: continue
    t = target(d["odd"]["Eprime"])
    V[(d["s"] % 8, t)] += 1
print("E' odd member, (s mod 8, level-2 target):", dict(V))
# 2. J on both members, p = 1 mod 8 and p = 5 mod 8 separately
for mem in ("odd", "op"):
    W = collections.Counter()
    for d in rows:
        J = d[mem]["J"]
        loc = "loc_ok" if not J["loc04"] else "loc_bad"
        W[(d["p"] % 8, d["s"] % 8, loc, J.get("sel2"), target(J))] += 1
    print(mem, "J:", sorted(W.items(), key=str))

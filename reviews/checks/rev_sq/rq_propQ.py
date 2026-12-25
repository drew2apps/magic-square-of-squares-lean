# Written with Claude (an AI model) for this project: program of the separate AI review REV_SQ, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_SQ: independent recomputation of Proposition Q on PATTERN's orbits; comparison with SQUEEZE's verdicts.
import json, sys, collections
sys.path.insert(0, "<workspace>/rev_sq")
from rq_core import *

R = int(sys.argv[1]) if len(sys.argv) > 1 else 3
orbs = load_orbits()
print("orbits read:", len(orbs), "open (pattern.md final):", sum(o["open"] for o in orbs))
# sanity on the inherited shape of K
for o in orbs:
    K = o["K"]
    assert len(K) == 3 and all(len(r) == 4 for r in K)
    assert all(x in (-1, 0, 1) for r in K for x in r)
    assert all(sum(1 for x in r if x == 0) <= 1 for r in K), K
print("all K are 3x4 with entries in {-1,0,1} and at most one zero per row: ok")

res = []
for o in orbs:
    K = o["K"]; rec = dict(mu=o["mu"], coset=o["coset"], K=K, open=o["open"])
    for level, name in ((1, "Z"), (2, "Zp")):
        ineqs, outright = system(K, level, R)
        if outright:
            rec[name] = "closed-outright"; rec[name + "_cert"] = None
        else:
            v, c = decide(ineqs)
            rec[name] = v; rec[name + "_cert"] = c
        rec[name + "_n"] = len(ineqs)
    rec["binomials"] = [row_binomials(K, j)[0] for j in range(3)]
    res.append(rec)
json.dump(res, open("<workspace>/rev_sq/rq_propQ_R%d.json" % R, "w"), default=str)

def tally(sel, name):
    c = collections.Counter(r[name] for r in res if sel(r)); return dict(c)
print("R =", R)
print("OPEN orbits (154): Lemma Z :", tally(lambda r: r["open"], "Z"))
print("OPEN orbits (154): Lemma Z':", tally(lambda r: r["open"], "Zp"))
print("PATTERN-closed (202): Lemma Z :", tally(lambda r: not r["open"], "Z"))
print("PATTERN-closed (202): Lemma Z':", tally(lambda r: not r["open"], "Zp"))
# monotonicity
bad = [r for r in res if r["Z"].startswith("closed") and not r["Zp"].startswith("closed")]
print("closed by Z but not by Z':", len(bad))
# per class table
cl = collections.OrderedDict()
for r in res:
    if not r["open"]: continue
    k = (r["mu"], r["coset"]); d = cl.setdefault(k, [0, 0, 0])
    d[0] += 1; d[1] += r["Z"].startswith("closed"); d[2] += r["Zp"].startswith("closed")
print("class (mu, coset): open, closed by Z, closed by Z', left")
for k, d in cl.items(): print("  ", k, d[0], d[1], d[2], d[0] - d[2])
print("classes entirely closed by Z:", sum(1 for d in cl.values() if d[1] == d[0]),
      " by Z':", sum(1 for d in cl.values() if d[2] == d[0]), " classes left:", sum(1 for d in cl.values() if d[2] < d[0]))

# ---- comparison with SQUEEZE (their json read as data) ----
SQ = "<workspace>/squeeze/"
def keyK(K): return tuple(tuple(r) for r in K)
s9 = json.load(open(SQ + "s9_union_OPEN.json")); s15 = json.load(open(SQ + "s15_square_OPEN.json"))
sqZ = {keyK(e["K"]): True for e in s9["closed"]}; sqZ.update({keyK(e["K"]): False for e in s9["remaining"]})
sqZp = {keyK(e["K"]): True for e in s15["closed"]}; sqZp.update({keyK(e["K"]): False for e in s15["remaining"]})
print("SQUEEZE: Z closed %d, remaining %d; Z' closed %d, remaining %d" %
      (len(s9["closed"]), len(s9["remaining"]), len(s15["closed"]), len(s15["remaining"])))
mine = {r["K"]: r for r in res if r["open"]}
print("same set of 154 matrices (Z):", set(mine) == set(sqZ), " (Z'):", set(mine) == set(sqZp))
dis = 0
for K, r in mine.items():
    for name, sq in (("Z", sqZ), ("Zp", sqZp)):
        if K in sq and (r[name].startswith("closed") != sq[K]):
            dis += 1; print("DISAGREE", name, K, "mine:", r[name], "SQUEEZE closed:", sq[K])
print("disagreements with SQUEEZE:", dis)
print("unverified (no exact certificate):", sum(1 for r in res for n in ("Z", "Zp") if r[n] == "unverified"))
mm = [r["Z_cert"]["info"]["margin"] for r in res if r["open"] and r["Z"] == "closed"]
mp = [r["Zp_cert"]["info"]["margin"] for r in res if r["open"] and r["Zp"] == "closed"]
print("smallest exact-certificate margins (normalised sum y = 1): Z %.4f, Z' %.4f" % (min(mm), min(mp)))

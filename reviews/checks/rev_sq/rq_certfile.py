# Written with Claude (an AI model) for this project: program of the separate AI review REV_SQ, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_SQ: write self-contained certificates for the 74 closures and re-verify them from the file alone
# (binomial membership in the row lattice recomputed from K; inequality recomputed; exact Farkas check).
import sys, json
from fractions import Fraction as Fr
sys.path.insert(0, "<workspace>/rev_sq")
from rq_core import *
orbs = load_orbits(); res = {tuple(map(tuple, r["K"])): r for r in json.load(open("rq_propQ_R3.json"))}
out = []
for o in orbs:
    if not o["open"]: continue
    r = res[o["K"]]
    if r["Zp"] != "closed": continue
    name, level = ("Z", 1) if r["Z"] == "closed" else ("Zp", 2)
    cert = r[name + "_cert"]; ws = [Fr(v) for v in cert["y"].values() if Fr(v) != 0]
    assert len(ws) == len(cert["used"])
    chain = []
    for (j, m, s), w in zip(cert["used"], ws):
        others = [i for i in range(3) if i != j]
        chain.append(dict(row=j + 1, exponents={"u%d" % (i + 1): x for i, x in zip(others, m)}, sign=s, weight=str(w)))
    out.append(dict(mu=o["mu"], coset=o["coset"], K=o["K"], lemma="Z (modulo p)" if level == 1 else "Z' (modulo p^2)", level=level, chain=chain))
json.dump(out, open("rq_closed_74_certificates.json", "w"), indent=1)
# ---- standalone verification from the file
data = json.load(open("rq_closed_74_certificates.json")); ok = 0; byl = {1: 0, 2: 0}
for e in data:
    K = tuple(tuple(r) for r in e["K"]); ineqs = []; y = {}
    good = True
    for t, c in enumerate(e["chain"]):
        j = c["row"] - 1; others = [i for i in range(3) if i != j]
        m = tuple(c["exponents"]["u%d" % (i + 1)] for i in others); s = c["sign"]
        b, contra = row_binomials(K, j)
        if norm_binomial(m, s) not in lattice(b, 4) or not any(m): good = False
        coef, a, strict = inequality(j, others, m, s, e["level"])
        ineqs.append(dict(coef=coef, a=a, strict=strict)); y[t] = Fr(c["weight"])
    v, info = verify_farkas(ineqs, y)
    if good and v: ok += 1; byl[e["level"]] += 1
    else: print("FAIL", K, info)
print("certificates in the file:", len(data), " verified from the file alone:", ok, " (lemma Z: %d, lemma Z' only: %d)" % (byl[1], byl[2]))

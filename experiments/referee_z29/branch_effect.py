# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person. Do points over the branch points change the allowed sets?
(GOOD_PRIME.md s1 says: locally soluble iff an F_p-point OFF the points over the branch points.)"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from klein_check import comps, good_res
def sets(r, p, with_branch):
    iota = next(x for x in range(2, p) if (x*x + 1) % p == 0); sq = set((x*x) % p for x in range(1, p))
    chi = lambda a: 0 if a in sq else 1; out = set()
    for u, v in [(t, 1) for t in range(p)] + [(1, 0)]:
        cs = comps(r, 1, u, v, iota, p); lab = []; ok = True
        for a, b in cs:
            if a == 0 or b == 0:
                if not with_branch: ok = False; break
                lab.append(chi(b if a == 0 else a))
            elif chi(a) == chi(b): lab.append(chi(a))
            else: ok = False; break
        if ok:
            e = sum(l << j for j, l in enumerate(lab)); out |= {e, e ^ 15}
    return out
res = {}
for p in (17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 137):
    diff = [(r, len(sets(r, p, True)) - len(sets(r, p, False))) for r in good_res(p)]
    nd = [d for d in diff if d[1]]; res[p] = (len(nd), sum(d[1] for d in nd))
    print('p = %d: residues whose allowed set grows when the branch-point fibres are counted: %d of %d (vectors added: %d)' % (p, len(nd), len(diff), sum(d[1] for d in nd)))
print('# matches' if res[53] == (16, 64) and res[137] == (32, 128) and res[17] == (0, 0) else '# DIFFERS')

"""Written by an AI model, not read by a person.

The 2b support (3, 3), (3, -2), (2, -3) (the last support full at neither prime with k + l = 6), all four sign
patterns (87 systems per pair of factors; the cap for k + l <= 6 is 100).
Run from the repository root:  python3 -I experiments/research-pairing/seven_cyclotomic/pinch_33.py   (about 4 min)
"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pinch
log = []; res = {}
# normal form of the support: L1 = (3, 3), L2 = (3, n2 = -2), L3 = (m3 = -2, 3); the signs of the residual file
# (e_a, e_b, e_c) correspond to (1, e_a e_b, -e_a e_c) here; all four patterns are run.
for e2 in (1, -1):
    for e3 in (1, -1):
        res[(1, e2, e3)] = pinch.analyse('2b', 3, 3, (-2, -2), (1, e2, e3), log)
for key in sorted(res): print(key, res[key])
for ln in log: print(ln)
ok = all(v != 'open' for v in res.values())
print("support (3,3),(3,-2),(2,-3): " + ("closed in all four sign patterns" if ok else "NOT closed"))
print("# matches" if ok else "# DIFFERS")

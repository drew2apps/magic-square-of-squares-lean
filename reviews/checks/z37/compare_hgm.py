# Written by an AI model (z37), not read by a person.
"""fc_mine.solve_unweighted against hgm.solve_M (the author's reference) for all eligible M in [5, B]:
solutions (both must be empty) and every shared counter, per M.  Usage: python3 -I compare_hgm.py B"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fc_mine import solve_unweighted, all_prime_1mod4
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'experiments', 'seven_squares', 'hourglass_fixed_cofactor'))   # integrator (run 15): was an absolute path
import hgm
B = int(sys.argv[1]); t0 = time.time()
keys = ('tau', 'pairs0', 'triples', 'fourth', 'pairs', 'cand', 'testsB', 'flagged', 'zero', 'vsum', 'pure')
tot = {k: 0 for k in keys}; tot.update(candN=0, candv=0, M=0); bad = 0; nsol = 0
for M in range(5, B + 1):
    if not all_prime_1mod4(M): continue
    s1, a = solve_unweighted(M)
    s2, b = hgm.solve_M(M)
    nsol += len(s1) + len(s2)
    tot['M'] += 1
    for k in keys:
        tot[k] += a[k]
        if a[k] != b.get(k, 0): bad += 1; print("DIFF", M, k, a[k], b.get(k, 0))
    tot['candN'] += a['candN']; tot['candv'] += a['candv']
print("B =", B, tot)
print("solutions (mine + hgm):", nsol, "per-M counter differences:", bad, f"{time.time()-t0:.0f}s")
print("# matches" if bad == 0 and nsol == 0 else "# DIFFERS")

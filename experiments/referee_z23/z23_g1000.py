"""Written by an AI model (z23), not read by a person. E or G (my code) on every coprime non-degenerate H2 ratio
with m <= MB; the note's numbers for MB = 1000: H2 151,846; E 103,113; E or G 130,356."""
import sys, os, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z23lib as Z, z23_g as G
MB = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
g = collections.Counter()
for m in range(2, MB + 1):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or Z.exceptional(m, n) or not Z.h2(m, n): continue
        s = G.crit(m, n); g['H2'] += 1; g['E'] += 'E' in s; g['E or G'] += s != (None, None)
print(dict(g))
if MB == 1000: print('# matches' if (g['H2'], g['E'], g['E or G']) == (151846, 103113, 130356) else '# DIFFERS')

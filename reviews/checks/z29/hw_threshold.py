# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person. Exact Hasse-Weil thresholds for GOOD_PRIME.md s1 (integers only)."""
from sympy import isprime, nextprime
def thr(G, B):
    # smallest integer p > B - 1 with p + 1 - 2 G sqrt(p) > B, i.e. (p + 1 - B)^2 > 4 G^2 p and p + 1 > B
    p = max(B, 2)
    while not ((p + 1 - B) > 0 and (p + 1 - B)**2 > 4*G*G*p): p += 1
    return p
for G, B, name in ((129, 512, 'four forms, points over branch excluded (8*64)'), (129, 0, 'four forms, any F_p point (smooth model + Hensel)'),
                   (769, 2560, 'five forms, 10*256 excluded'), (769, 0, 'five forms, any point'), (17, 0, 'C, genus 17, any point')):
    t = thr(G, B); q = t
    while not isprime(q): q += 1
    q1 = t
    while not (isprime(q1) and q1 % 4 == 1): q1 += 1
    print('%s: G = %d, 4G^2 = %d: holds for every integer p >= %d; smallest prime >= it: %d; smallest prime = 1 (4): %d' % (name, G, 4*G*G, t, q, q1))
# the statement "(p - 511)^2 > 66,564 p": the doc's form, equivalent to p + 1 - 258 sqrt p > 512 when p > 511
p = 512
while not (p - 511)**2 > 66564*p: p += 1
print('doc form (p - 511)^2 > 66564 p first holds at p = %d; at 67,583: %s; at 67,579: %s' % (p, (67583 - 511)**2 > 66564*67583, (67579-511)**2 > 66564*67579))
assert p == 67583 and thr(129, 512) == 67583 and thr(129, 0) == 66562 and thr(769, 2560) == 2370560 and thr(17, 0) == 1154
print('# matches')

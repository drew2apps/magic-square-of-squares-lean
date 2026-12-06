"""Written by an AI model (g2), not read by a person.
Genus 2: for each r and each plane degree d, the smallest S1 (sum of multiplicities of Gamma at the 8 triple points)
that survives the three Miyaoka inequalities (genus_bound.survives, exact, S2 = S1^2/8 worst case).  Shows how much
node passage a genus-2 curve of degree d needs.  Control: gam = 0 reproduces G1-B's D(0..2) = 4, 5, 6."""
from fractions import Fraction as Fr
from genus_bound import survives
assert [max(d for d in range(1, 40) if 3 * d >= s and survives(d, s, Fr(0))) for s in range(3)] == [4, 5, 6]
for r in (0, 1, 2):
    gam = Fr(1, 2 ** r)
    out = []
    for d in range(4, 300):
        ok = [s for s in range(0, 3 * d + 1) if survives(d, s, gam)]
        if ok: out.append((d, min(ok), max(ok)))
    print('g=2 r=%d: (d, min S1, max S1) for surviving d: first %s ... last %s' % (r, out[:14], out[-3:]))
    print('   d - minS1 at d = 10, 20, 40, 80, 160:', [(d, d - mn) for (d, mn, mx) in out if d in (10, 20, 40, 80, 160)])

"""Written by an AI model (g2), not read by a person.
For genus g and 2^r = deg(C -> Gamma~): the largest plane degree d surviving the three Miyaoka inequalities (exact
lattice scan, S2 = S1^2/8 worst case) for each fixed S1 = 0..12 (S1 = sum of the multiplicities of Gamma at the 8
triple points; S1 = 0 iff C misses the 256 exceptional curves).  Uses genus_bound.survives; scan d <= 400 (the
certificates of genus_cert.py exclude every d beyond the overall bounds, which are < 600 for these cases)."""
from fractions import Fraction as Fr
from genus_bound import survives
print('Written by an AI model (g2), not read by a person. Output of s1_table.py')
for g in (1, 2, 3, 4):
    for r in range(0, 4):
        if g == 1 and r > 0: continue
        gam = Fr(g - 1, 2 ** r)
        row = []
        for S1 in range(0, 13):
            last = max((d for d in range(1, 600) if 3 * d >= S1 and survives(d, S1, gam)), default=None)
            row.append(last)
        print('g=%d r=%d: D(S1), S1 = 0..12: %s' % (g, r, row))

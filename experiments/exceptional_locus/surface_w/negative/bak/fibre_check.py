# Written with Claude (an AI model). BAK_W: for every fibre F_tau with r <= R (0 < s < r, gcd 1, r - s odd; the
# repository's enumeration of the 737 fibres r <= 60), check (1) that none of the five forms w^2, C1..C4 vanishes over
# t1 t2 (t1^2 - t2^2) = 0, so F_tau -> P^1 is unramified there and D1/w^2, D2/w^2 have simple zeros on F_tau (hence
# their square classes are not constant on F_tau or on any unramified cover: Bak's curves are not fibre-fixed);
# (2) at the degenerate points t2 = 0 (sigma real) the Theorem 1(d) class of Z1 Z2 and the class of Bak's D1 differ:
# core(d m) != core(D1) (so the Theorem 1(d) curve is not Bak's curve even where both are defined).
import sys, math
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from swlib import core
R = int(sys.argv[1])
nf = bad_ram = same = 0
for r in range(2, R + 1):
    for s in range(1, r):
        if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        nf += 1
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; m = s1*s2
        forms = lambda t1, t2: (t1*t1 + t2*t2, a*a*t1*t1 + b*b*t2*t2, b*b*t1*t1 + a*a*t2*t2,
                                s1*s1*(t1+t2)**2 + s2*s2*(t1-t2)**2, s1*s1*(t1-t2)**2 + s2*s2*(t1+t2)**2)
        for (t1, t2) in ((1, 0), (0, 1), (1, 1), (1, -1)):
            if any(v == 0 for v in forms(t1, t2)): bad_ram += 1
        # degenerate point sigma = 1 (t1 = 1, t2 = 0): Z1 Z2 = s1^2 - s2^2 (rational), d = core(s1^2 - s2^2)
        d = core(s1*s1 - s2*s2); D1 = 2*m            # D1 = 2 s1 s2 (t1^2 - t2^2) at (1, 0)
        if core(d*m) == core(D1): same += 1
print(f'fibres r <= {R}: {nf}; ramified over t1 t2 (t1^2-t2^2) = 0: {bad_ram}; '
      f'degenerate point sigma=1 with core(d m) == core(D1): {same}')

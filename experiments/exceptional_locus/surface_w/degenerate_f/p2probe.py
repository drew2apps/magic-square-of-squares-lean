# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Remainder of the global identity at the f-degenerate points: 8 Psi^f_1(x = 1) = -4 h(G_f) (exact real-point formula),
# minus the transported archimedean value g'^{(i)}_oo, minus the predicted odd-p part -2 log(s1 s2)_odd:
# what is left is the p = 2 value g'_2 at that point (identified as a rational multiple of log 2 by lindep).
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
import sys, math
sys.path.insert(0, '.')
from transport_test import run, gp
gp.set_real_precision(38)
for arg in sys.argv[1:]:
    r, s = map(int, arg.split('+'))
    o = run(r, s)
    s1, s2 = o['s1'], o['s2']; m = s1*s2
    v2 = 0
    while m % 2 == 0: m //= 2; v2 += 1
    g1 = o['vals'][(0, 1)][1]; gi = o['vals'][(1, 1)][1]; g0 = o['vals'][(0, 1)][0]
    rem1 = -4*o['hf'] - g1 + 2*math.log(m)     # at x = 1 (beta^2 = i/2): 8 Psi_1 = -4h
    remi = 4*o['hf'] - gi - 2*math.log(m)      # at x = i (beta^2 = -i/2): 8 Psi_1 = +4h
    print(arg, 'v2(rs) =', v2 - 1, 'v2(4 s1 s2) =', v2 + 2, ' rem at x=1: %+.8f = %+.6f log2 ; at x=i: %+.8f = %+.6f log2 ; c\'=1 value %.1e'
          % (rem1, rem1/math.log(2), remi, remi/math.log(2), abs(g0)))

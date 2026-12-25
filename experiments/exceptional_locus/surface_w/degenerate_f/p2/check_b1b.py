# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# For B1's points where lindep failed: fix the log 2 coefficient at -+(predicted) and fit the odd part with small integer
# coefficients (|k_p| <= 2 v_p of the relevant NA-3 bound) on the printed 12-digit remainder. Written with Claude (an AI model). Tier D.
import sys, re, glob, math, itertools
sys.path.insert(0, ".")
from fractions import Fraction as Fr
import probe_qi as P
for fn in sorted(glob.glob('../p2probe3_*.log')):
    cur = None
    for line in open(fn):
        m = re.match(r'(\d+)\+(\d+)i m = (\S+): X = (\S+) ', line)
        if m: cur = (int(m.group(1)), int(m.group(2)), m.group(3), Fr(m.group(4))); continue
        m = re.match(r'\s+c = (\S+): remainder (\S+)\s+lindep\(rem, log p, p in \[([0-9, ]+)\]\) = \[([-0-9, ]+)\]', line)
        if not (m and cur): continue
        c = m.group(1); rem = float(m.group(2)); ps = [int(t) for t in m.group(3).split(',')]; L = [int(t) for t in m.group(4).split(',')]
        if L[0] in (1, -1): continue
        r, s, mm, X = cur
        pr = P.predict(r, s, P.GI(X)); want = float(Fr(pr['pred_abs_g2'])) if c == '1' else 0.0
        best = None
        odd = ps[1:]
        for sg in (1, -1):
            for ks in itertools.product(range(-8, 9), repeat=len(odd)):
                val = -sg*want*math.log(2) + sum(k*math.log(p) for k, p in zip(ks, odd))
                err = abs(val - rem)
                if best is None or err < best[0]: best = (err, -sg*want, ks)
        print(f'{r}+{s}i m={mm} X={X} c={c} rem={rem:+.12f} pred |g2|={want}: best fit log2 coeff {best[1]:+g}, odd {dict(zip(odd, best[2]))}, err {best[0]:.1e}')

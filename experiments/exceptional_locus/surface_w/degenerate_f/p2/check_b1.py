# Compare B1's measured p = 2 values (rational X, p2probe3_*.log) with Lemma P2-5's formula. Written with Claude (an AI model). Tier D.
import sys, re, glob
sys.path.insert(0, ".")
from fractions import Fraction as Fr
import probe_qi as P
n = ok = 0
for fn in sorted(glob.glob('../p2probe3_*.log')):
    cur = None
    for line in open(fn):
        m = re.match(r'(\d+)\+(\d+)i m = (\S+): X = (\S+) ', line)
        if m: cur = (int(m.group(1)), int(m.group(2)), m.group(3), Fr(m.group(4))); continue
        m = re.match(r'\s+c = (\S+): remainder (\S+)\s+lindep\(rem, log p, p in \[([0-9, ]+)\]\) = \[([-0-9, ]+)\]', line)
        if m and cur:
            c = m.group(1); L = [int(t) for t in m.group(4).split(',')]
            coeff2 = Fr(-L[1], L[0]) if L[0] else None
            r, s, mm, X = cur
            pr = P.predict(r, s, P.GI(X))
            want = Fr(pr['pred_abs_g2']) if c == '1' else Fr(0)
            good = coeff2 is not None and abs(coeff2) == want
            n += 1; ok += good
            print(f'{r}+{s}i m={mm} X={X} c={c} v2(X+1)={pr["v2Xp1"]} v2(X-b2)={pr["v2Xb2"]} pred={want} measured={coeff2} {"OK" if good else "MISMATCH"}')
print(f'{ok}/{n} agree')

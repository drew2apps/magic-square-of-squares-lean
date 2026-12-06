"""Written by an AI model, not read by a person.

A test of "the allowed set at p depends only on (m : n) modulo p^2" away from the six degenerate points, at
p = 13, 17, 29, 37 (LOCAL_LAW.md, section 6, Conjecture LL-U).  For every residue r = m/n modulo p with
p not dividing m n (m^4 - n^4): 3 lifts r2 modulo p^2 (all p lifts when p | m^8 + 14 m^4 n^4 + n^8 at r), and for each
lift 4 ratios m = r2 + p^2 x, n = 1 + p^2 y with random x, y (fixed seed).  Counted: classes modulo p^2 with more
than one allowed set among their 4 ratios; residues modulo p with more than one allowed set among their lifts.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_octic.py"""
import sys, math, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ll_lib as LL
print('# Written by an AI model, not read by a person. Output of ll_octic.py.')
rnd = random.Random(11); ok = True
for p in (13, 17, 29, 37):
    c2 = bad2 = res = bad1 = noct = bad1o = nrat = 0
    for r in range(2, p - 1):
        if (r**4 - 1) % p == 0: continue
        oct_ = (r**8 + 14*r**4 + 1) % p == 0; noct += oct_; res += 1
        lifts = [r + p*j for j in (range(p) if oct_ else rnd.sample(range(p), 3))]; sets = []
        for r2 in lifts:
            S = []
            for _ in range(4):
                while True:
                    m = r2 + p*p*rnd.randrange(1, 10**6); n = 1 + p*p*rnd.randrange(0, 10**6)
                    if math.gcd(m, n) == 1: break
                S.append(frozenset(LL.exact_allowed(p, m, n))); nrat += 1
            c2 += 1; bad2 += len(set(S)) > 1; sets.append(S[0])
        d = len(set(sets)) > 1; bad1 += d; bad1o += d and oct_
    print('p = %d: %d ratios; %d residues (m/n mod p) off the degenerate points, %d of them roots of the octic; classes modulo p^2 tested: %d, with two different allowed sets: %d; residues whose lifts modulo p^2 differ: %d (%d at roots of the octic)'
          % (p, nrat, res, noct, c2, bad2, bad1, bad1o))
    ok &= bad2 == 0
print('# matches' if ok else '# DIFFERS')

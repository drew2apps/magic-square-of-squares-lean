#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
For the 105 non-Selmer classes left by the Lean semantics (lean_sem991_out.json), the set of places where the class
is outside the exact local image W_p (own local images, descent.local_image)."""
import json, random
from collections import Counter
import descent as D
e2, e3 = 42978642333, -43697445792
rng = random.Random(5)
places = [0] + sorted(set(D.primes_of(2*e2*e3*(e2 - e3))))
W = {p: D.local_image((0, e2, e3), p, rng, 1 if p == 0 else (3 if p == 2 else 2))[0] for p in places}
surv = [tuple(x) for x in json.load(open('lean_sem991_out.json'))['survivors']]
sel = {(1, 1), (621357, 260633), (-521266, -621357), (-329802, -164901)}
cnt = Counter(); allin = set()
for d1, d2 in surv:
    if (d1, d2) in sel: continue
    bad = tuple(p for p in places if D.bits_to_int(D.loc_vec(d1, p) + D.loc_vec(d2, p)) not in W[p])
    assert bad, (d1, d2)
    cnt[bad] += 1; allin |= set(bad)
print('105 extra classes: excluding place sets', dict(cnt))
print('union of excluding places:', sorted(allin))

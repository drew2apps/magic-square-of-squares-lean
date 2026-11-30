#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.
Lean data sheet for the (991,263) route: the 2^17 classes (d1, d2), d1 a signed product of primes of
S1 = primes(e2 e3), d2 of S2 = primes(e2 (e2 - e3)) (the shape of RankZeroGen.Cert), and for each the first place
(in the order R, 2, 3, 5, 7, 11, 13, 19, 29, 263, 991, as X9 lists them) where (d1, d2) is not in the local image
W_p of y^2 = x(x - e2)(x - e3) (own local images from descent.py, independent of X9's code).  Prints the counts
and writes classes991.jsonl (one line per excluded class: d1, d2, place)."""
import json, random
from collections import Counter
import descent as D
e2, e3 = 42978642333, -43697445792
S1 = D.primes_of(e2*e3); S2 = D.primes_of(e2*(e2 - e3))
print('S1 =', S1, ' S2 =', S2)
rng = random.Random(263)
places = [0] + sorted(set(D.primes_of(2*e2*e3*(e2 - e3))))
W = {}
for p in places:
    tgt = 1 if p == 0 else (3 if p == 2 else 2)
    Wp, pts = D.local_image((0, e2, e3), p, rng, tgt); W[p] = Wp
def signed(ps):
    out = []
    for mask in range(1 << len(ps)):
        d = 1
        for i, p in enumerate(ps):
            if mask >> i & 1: d *= p
        out += [d, -d]
    return out
cnt = Counter(); sel = []
with open('classes991.jsonl', 'w') as fo:
    for d1 in signed(S1):
        lv1 = {p: D.loc_vec(d1, p) for p in places}
        for d2 in signed(S2):
            first = None
            for p in places:
                v = D.bits_to_int(lv1[p] + D.loc_vec(d2, p))
                if v not in W[p]: first = p; break
            if first is None: sel.append((d1, d2))
            else:
                cnt['inf' if first == 0 else first] += 1
                fo.write(json.dumps([d1, d2, 'inf' if first == 0 else first]) + '\n')
tot = sum(cnt.values()) + len(sel)
print('classes: %d; Selmer: %s' % (tot, sorted(sel)))
print('first excluding place:', dict(cnt))

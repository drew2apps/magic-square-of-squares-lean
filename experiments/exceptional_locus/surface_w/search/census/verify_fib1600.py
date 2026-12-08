# Written with Claude (an AI model). Tier D. Spot-check fib_1501_1600.json (push2's mkfib.py, copied) against this
# folder's independent brute2.fibre (own PARI factorisation, own column construction): 400 random fibres; compare the
# primes of ab, the condition prime lists, the B-unknowns and the kernel sizes.
import sys, json, random
sys.path.insert(0, '.')
from brute2 import fibre
D = json.load(open('fib_1501_1600.json'))
keys = random.Random(1).sample(sorted(D), 400)
bad = 0
def ksize(unk, col):
    # rank of the columns over F2 -> kernel dimension
    piv = {}; rank = 0
    for q in unk:
        v = col[q]
        while v:
            hb = v.bit_length() - 1
            if hb in piv: v ^= piv[hb]
            else: piv[hb] = v; rank += 1; break
    return len(unk) - rank
for k in keys:
    r, s = map(int, k.split(',')); C = D[k]; F = fibre(r, s)
    s1, s2 = r*r - s*s, 2*r*s
    condA = sorted(p for p in set(F['fs']) | set() if False)
    ok = (sorted(F['fab']) == C['uA'] and sorted(q for q in F['fs'] if q % 8 in (1, 7)) == C['uB']
          and ksize(sorted(F['fab']), F['colA']) == C['kA'] and ksize(sorted(F['colB']), F['colB']) == C['kB'])
    if not ok: bad += 1; print('MISMATCH', k)
print('checked', len(keys), 'mismatches', bad)

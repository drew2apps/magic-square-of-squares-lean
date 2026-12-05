# Written by an AI model (ms), not read by a person.
# Which atoms carry the extra copy of a class's Frobenius polynomial at a ratio? usage: atoms_debug.py m n CLASS
import sys
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], '240', sys.argv[3]]
cls = sys.argv.pop()
exec(open('atoms.py').read().split("P_cls_ok = ")[0])
rep = CLASSES[cls][0]
hits = {}
for p in [int(q) for q in pari.primes([3, 240])]:
    if not good(p): continue
    cp = {a: pari.hyperellcharpoly(pari.Mod(1, p) * g) for a, g in allatoms.items()}
    P0 = cp[rep]
    carriers = [a for a in allatoms if a not in CLASSES[cls] and pari.divrem(cp[a], P0)[1] == 0]
    hits[p] = carriers
from collections import Counter
cnt = Counter(a for v in hits.values() for a in v)
print("primes:", len(hits)); print("carriers (atom: number of primes):", cnt.most_common(8))

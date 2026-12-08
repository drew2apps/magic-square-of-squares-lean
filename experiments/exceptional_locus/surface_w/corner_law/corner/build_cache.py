# Written with Claude (an AI model). Cache of found local images (lower bounds; every tuple has an explicit point):
# split q: split-model sampler (localimg.split_image) + circle charts (verify_all.points) + exact odd-pattern tuples (L2);
# inert l = 7 mod 8: circle charts. Classes as strings: '' / 'p' (valuation) + 'e' (non-residue unit), '1' for trivial.
import sys, json
sys.path.insert(0, '.')
from localimg import split_image
from verify_all import points
from circimg import red_cls
def s_of(c):
    return ('p' if c[0] else '') + ('' if len(c) == 1 else ('e' if c[1] == -1 else '')) or '1'
out = {}
for l in [int(x) for x in sys.argv[1].split(',')]:
    S = set()
    if l % 4 == 1:
        for t in split_image(l, N=int(sys.argv[2])): S.add(','.join(s_of(c) for c in t))
    for (A, B, D, E), info in points(l, int(sys.argv[3]), seed=2, pv0=0.7):
        S.add(','.join(red_cls(c[2], l) for c in (A, B, D, E)))
    out[l] = sorted(S)
    print(l, len(S), flush=True)
json.dump(out, open(sys.argv[4], 'w'))

# Written with Claude (an AI model). Unit-class local images at inert l = 7 mod 8 (Lucas sampler).
import sys
sys.path.insert(0, '.')
from localimg import lucas_image
for l in [int(x) for x in sys.argv[1].split(',')]:
    img, hits = lucas_image(l, N=int(sys.argv[2]))
    tl = sorted(''.join('e' if c[1] == -1 else '1' for c in t) for t in img)
    ab_differ = [t for t in tl if t[0] != t[1]]
    print(l, 'hits', hits, 'tuples', len(tl), ' '.join(tl), '| t_a != t_b:', len(ab_differ), flush=True)

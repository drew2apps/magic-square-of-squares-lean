# Written with Claude (an AI model). Print split local images compactly.
import sys, json
sys.path.insert(0, '.')
from localimg import split_image
for l in [int(x) for x in sys.argv[1].split(',')]:
    img = split_image(l, N=int(sys.argv[2]))
    def s(c): return ('p' if c[0] else '') + ('' if len(c) == 1 else ('e' if c[1] == -1 else '')) or '1'
    tl = sorted(tuple(s(c) for c in t) for t in img)
    print(l, l % 8, len(tl), ' '.join(','.join(t) for t in tl), flush=True)

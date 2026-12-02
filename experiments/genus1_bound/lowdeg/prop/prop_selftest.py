"""Written by an AI model (g1f), not read by a person.
Self-test of the order propagation in gen_prop.py, point by point (local, exact over Q):
  soundness: for random local maps f(t) = P + t v + t^2 w + t^3 u + t^4 x (integer vectors) whose parity pattern at t = 0
             (which lines through P have odd order) equals the declared odd set, the actual order of every line through
             P is >= the derived order;
  tightness: for every odd point of every configuration some local map with the declared parity pattern has orders
             exactly equal to the derived ones (so the strengthened system excludes nothing locally that the plain
             one allows: the derived orders are forced, not extra hypotheses).
  negative control: a deliberately wrong rule (round odd orders up to 3 at every point) fails tightness.
usage: python3 prop_selftest.py JSON..."""
import json, sys, random, itertools
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from gen_prop import setup, CELLS, on_line
random.seed(20261202)
def order(coeffs):              # coeffs[n] = coefficient of t^n
    for n, c in enumerate(coeffs):
        if c != 0:
            return n
    return 99
def local_orders(P, vecs, lines):
    out = {}
    for c in lines:
        ser = [P[0] + c[0] * P[1] + c[1] * P[2]] + [v[0] + c[0] * v[1] + c[1] * v[2] for v in vecs]
        out[c] = order(ser)
    return out
def run(files, wrong=False):
    sound = tight = True; n_pts = 0; n_samples = 0
    for fn in files:
        for cfg in json.load(open(fn))['configs']:
            if any(lab == 'S' for lab, _, _ in cfg):
                continue
            _, imgs, odds, o = setup(cfg)
            for k in range(4):
                P = imgs[k]; L = [c for c in CELLS if on_line(c, P)]
                want = {c: (1 if c in odds[k] else 0) for c in L}
                der = {c: o[c][k] for c in L}
                if wrong:
                    der = {c: (3 if want[c] else der[c]) for c in L}
                n_pts += 1; hit = False
                for trial in range(4000):
                    # bias towards special directions: pick v, w, u, x as random small combos, sometimes on a line
                    vecs = []
                    for _ in range(4):
                        v = [random.randint(-3, 3) for _ in range(3)]
                        if random.random() < 0.5:
                            c = random.choice(L)          # force v onto line c (l_c(v) = 0)
                            v[0] = -(c[0] * v[1] + c[1] * v[2])
                        if random.random() < 0.25:
                            v = [0, 0, 0]
                        vecs.append(v)
                    lo = local_orders(P, vecs, L)
                    if any(x >= 5 for x in lo.values()):
                        continue
                    if all(lo[c] % 2 == want[c] for c in L):
                        n_samples += 1
                        if not wrong and any(lo[c] < der[c] for c in L):
                            sound = False
                        if all(lo[c] == der[c] for c in L):
                            hit = True
                tight &= hit
    return sound, tight, n_pts, n_samples
files = sys.argv[1:]
print('Written by an AI model (g1f), not read by a person. Output of prop_selftest.py.')
s, t, n, m = run(files)
print('soundness (actual >= derived on %d sampled local maps with the declared parities): %s' % (m, s))
print('tightness (derived orders attained at each of %d odd points): %s' % (n, t))
s2, t2, _, _ = run(files, wrong=True)
print('negative control (wrong rule: odd orders forced to 3): tightness %s (expected False)' % t2)
print('PASS' if (s and t and not t2) else 'FAIL')

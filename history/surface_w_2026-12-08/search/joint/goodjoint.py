# Written with Claude (an AI model). Tier D. Joint test plus GOOD-prime pair images (push_lawAB goodimg.py, used
# read-only): at a good prime p = 1 mod 4 of tau the pair (e/e0, f) = (h, g') of a Q_p-point is the residue class at an
# F_p-point of the smooth model, so (chi_p(h), chi_p(g')) must lie in good_pair_image(tau, p); same for sigma with
# (h', g). For each given survivor, report the first good prime (<= PMAX) that kills it on each side.
import sys, json, random
sys.path.insert(0, '../../fibre_laws')
from goodimg import good_pair_image, is_good, sqrt_tab, chi
PMAX = int(sys.argv[2])
PR = [p for p in range(5, PMAX, 4) if all(p % k for k in range(2, int(p**.5) + 1))]
TAB = {}
IMG = {}
def img(r, s, p):
    if (r, s, p) not in IMG:
        if p not in TAB: TAB[p] = sqrt_tab(p)
        IMG[(r, s, p)] = good_pair_image(r, s, p, TAB[p])
    return IMG[(r, s, p)]
def killer(r, s, x, y):   # first good p with (chi(x), chi(y)) not in the image; None if none <= PMAX
    for p in PR:
        if not is_good(r, s, p): continue
        if (chi(x, p), chi(y, p)) not in img(r, s, p): return p
    return None
E = json.load(open(sys.argv[1]))
mode = sys.argv[3]
if mode == 'viol': sel = [o for o in E if o['g'] != 1 and o['g2'] != 1]
else:
    random.seed(2); sel = random.sample(E, int(mode))
alive = 0
for o in sel:
    (r, s), (p, q) = o['tau'], o['sigma']
    kT = killer(r, s, o['h'], o['g2']); kS = killer(p, q, o['h2'], o['g'])
    if kT is None and kS is None: alive += 1
    if mode == 'viol': print(tuple(o['tau']), tuple(o['sigma']), 'g', o['g'], "g'", o['g2'], 'killed on F_tau by p =', kT, ', on F_sigma by p =', kS, flush=True)
print('checked', len(sel), 'survivors; alive after good primes <', PMAX, ':', alive)

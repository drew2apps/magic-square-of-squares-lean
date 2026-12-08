# Written with Claude (an AI model). Analogue of COMPLETE.md section 7 for the pair (e/e0, f): for each prime
# p = 1 mod 4 below a bound and each tau = (r:s) in P^1(F_p) of good reduction, the pair image at p (F_p points,
# goodimg.py). Records the residues (r:s) mod p where the image is not all of {0,1}^2 ("rows"), by missing set.
# Usage: goodrows.py PMIN PMAX out.json
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from goodimg import good_pair_image, sqrt_tab

def good_mod(r, s, p):
    s1, s2 = (r*r - s*s) % p, (2*r*s) % p; a, b = (s1 + s2) % p, (s1 - s2) % p; N = (r*r + s*s) % p
    W = (s1**8 + 14*s1**4*s2**4 + s2**8) % p
    return all(v % p for v in (s1, s2, a, b, N, W))

if __name__ == '__main__':
    P0, P1 = int(sys.argv[1]), int(sys.argv[2])
    out = {}
    FULL = {(0, 0), (0, 1), (1, 0), (1, 1)}
    for p in range(P0, P1):
        if p % 4 != 1 or any(p % k == 0 for k in range(2, int(p**.5) + 1)): continue
        T = sqrt_tab(p); rows = {}
        ngood = 0
        for (r, s) in [(x, 1) for x in range(p)] + [(1, 0)]:
            if not good_mod(r, s, p): continue
            ngood += 1
            img = good_pair_image(r, s, p, T)
            if img != FULL:
                rows[f'{r},{s}'] = sorted(FULL - img)
        out[p] = dict(ngood=ngood, rows=rows)
        nmissA = sum(1 for v in rows.values() if any(m[0] == 1 and m[1] == 0 for m in v))
        nmissB = sum(1 for v in rows.values() if any(m[0] == 0 and m[1] == 1 for m in v))
        print(p, 'good residues', ngood, 'restricted', len(rows), '| (1,0) missing (kills g_A alone):', nmissA,
              '| (0,1) missing (kills g_B alone):', nmissB, flush=True)
    json.dump(out, open(sys.argv[3], 'w'))

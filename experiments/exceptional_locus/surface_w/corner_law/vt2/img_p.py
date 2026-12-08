# Written with Claude (an AI model). Tier D. Level-2 local image at the prime p itself, on V^(T), T = (p,1,1,1).
# Points: split model at p (Lemma L1 of push_corner): alpha'/e -> (a1, 1/a1), beta'/e -> (b1, 1/b1); every (a1, b1)
# with v(X) v(Y) != 0 (X = a1 b1, Y = a1/b1) is a p-adic point. For T: a1 in p * (unit square) * p^(2k), b1 a square,
# |v(b1)| > |v(a1)| (Lemma L2). Each point is rebuilt as a p-adic magic square of squares (eight line sums checked).
import sys, random, json
sys.path.insert(0, '.')
sys.path.insert(0, '../corner')
import cypari2
from lev2 import level2, magic_ok, two_sqrt_pi, sqcls, cls
from odd_point import build, tuple_cls
pari = cypari2.Pari()

def run(p, N, seed=1, wide=False):
    random.seed(seed)
    XY = two_sqrt_pi(p)
    img = {}; npts = 0; bad = 0; notT = 0; rows = []
    for _ in range(N):
        va = random.choice([-3, -1, 1, 3])
        vb = random.choice([-6, -4, -2, 2, 4, 6])
        if wide:
            va = random.randint(-4, 4); vb = random.randint(-6, 6)
        if va % 2 == 0 or vb % 2 or (va - vb) % 2 == 0: continue
        s = random.randint(1, p**8); r = random.randint(1, p**8)
        if s % p == 0 or r % p == 0: continue
        O = pari(f"O({p}^60)")
        a1 = pari(p)**va * (s + O)**2 * (1 if not wide else random.choice([1, pari.znprimroot(p).lift()]))
        b1 = pari(p)**vb * (r + O)**2
        z = build(p, a1, b1)
        if z is None: bad += 1; continue
        if not magic_ok(z, p, 60): bad += 1; continue
        L = level2(z, p, p, XY)
        if L is None: bad += 1; continue
        if not L: notT += 1; continue
        npts += 1
        for t in L:
            img[t] = img.get(t, 0) + 1
        rows.append({'va': va, 'vb': vb, 'cls_sqrt_b1_unit': cls(pari.sqrt(b1 / pari(p)**vb), p), 'u': [list(t) for t in L]})
    return img, npts, bad, notT, rows

if __name__ == '__main__':
    p = int(sys.argv[1]); N = int(sys.argv[2])
    img, npts, bad, notT, rows = run(p, N)
    lam = 1 if pow(2, (p-1)//4, p) == 1 else -1
    oct2 = 1 if pow(2, (p-1)//8, p) == 1 else -1
    print(f'p = {p} (p mod 16 = {p % 16}), (2/p)_4 = {lam}, (2/p)_8 = {oct2 if lam == 1 else "n/a"}, pi = {two_sqrt_pi(p)}')
    print(f'  points in V^(T)(Q_p): {npts}; failures (no point / line sums / inconsistent): {bad}; not in V^(T): {notT}')
    print('  level-2 tuples (u_a, u_b, u_d, u_e) in Q_p*/squares (2 is a square at p):')
    for t in sorted(img): print('   ', t, img[t])
    # structure: u_d/u_b and u_e/u_b
    def mul(x, y):
        v = (('p' in x) + ('p' in y)) % 2; e = (('e' in x) + ('e' in y)) % 2
        return ('p' if v else '') + ('e' if e else '') or '1'
    print('  u_d*u_b:', sorted(set(mul(t[2], t[1]) for t in img)), ' u_e*u_b:', sorted(set(mul(t[3], t[1]) for t in img)),
          ' u_d*u_e:', sorted(set(mul(t[2], t[3]) for t in img)))
    json.dump({'p': p, 'img': {','.join(k): v for k, v in img.items()}, 'rows': rows[:200]}, open(f'img_p_{p}.json', 'w'))

# Written with Claude (an AI model). Tier D. Level-2 local image at a place l != p (l = 2 allowed) on V^(T),
# T = (p,1,1,1) exact, with valuations, by three l-adic samplers; every point is rebuilt as an l-adic magic square of
# squares (eight line sums checked) before its classes are recorded:
#  (S) split model (l = 1 mod 4): alpha'/e -> (a1, 1/a1), beta'/e -> (b1, 1/b1), a1, b1 random with valuations;
#  (C) the six circle charts of push_corner (verify_all.points), parameters with random valuations;
#  (L) Lucas coordinates: s_d, s_e random with valuations, all eight roots sqrt(1 +- s_k) when they exist.
# Output: dict tuple(u_a, u_b, u_d, u_e) (classes in Q_l*/<squares, 2>, see lev2.cls) -> (sampler, parameters).
import sys, random, json
sys.path.insert(0, '.')
sys.path.insert(0, '../corner')
import cypari2
from lev2 import level2, magic_ok, two_sqrt_pi, cls
from odd_point import build
from verify_all import points, zs
pari = cypari2.Pari()
PREC = 50

def rnd(l, vmin, vmax, p0=0.3):
    v = 0 if random.random() < p0 else random.randint(vmin, vmax)
    u = random.randint(1, l**12)
    while u % l == 0: u = random.randint(1, l**12)
    return pari(l)**v * (u + pari(f"O({l}^{PREC})")), v

def lucas_point(l, sd, se):
    sa, sb = sd + se, sd - se
    vals = [1+sd, 1-sa, 1+se, 1-sb, None, 1+sb, 1-se, 1+sa, 1-sd]
    z = []
    for v in vals:
        if v is None: z.append(1 + pari(f"O({l}^{PREC})")); continue
        if v == 0 or not pari.issquare(v): return None
        z.append(pari.sqrt(v))
    return tuple(z)

def full_image(l, p, N, seed=1, samplers='SCL', stop_at=None):
    random.seed(seed)
    XY = two_sqrt_pi(p)
    img = {}; stats = {'S': 0, 'C': 0, 'L': 0, 'bad': 0}
    def record(z, tag, info):
        if not magic_ok(z, l, PREC): stats['bad'] += 1; return False
        try:
            L = level2(z, l, p, XY)
        except Exception:
            return False
        if L is None: stats['bad'] += 1; return False
        if not L: return False
        stats[tag] += 1
        for t in L:
            if '?' in t: continue
            if t not in img: img[t] = (tag, info)
        return stop_at is not None and stop_at in img
    if 'S' in samplers and l % 4 == 1:
        for _ in range(N):
            a1, va = rnd(l, -4, 4, 0.2); b1, vb = rnd(l, -4, 4, 0.2)
            if (va + vb) == 0 or (va - vb) == 0: continue
            try:
                z = build(l, a1, b1)
            except Exception:
                continue
            if z is None: continue
            z = tuple(w + pari(f"O({l}^{PREC})") for w in z)
            if record(z, 'S', (va, vb, str(pari.truncate(a1 / pari(l)**va + pari(f"O({l}^4)"))), str(pari.truncate(b1 / pari(l)**vb + pari(f"O({l}^4)"))))): return img, stats
    if 'C' in samplers:
        for (A, B, D, E), info in points(l, N, seed=seed, pv0=0.4):
            z2, z8 = zs(A); z4, z6 = zs(B); z9, z1 = zs(D); z7, z3 = zs(E)
            z = (z1, z2, z3, z4, 1 + pari(f"O({l}^{PREC})"), z6, z7, z8, z9)
            if record(z, 'C', (info[0], str(pari.truncate(info[1] + pari(f"O({l}^4)"))), str(pari.truncate(info[2] + pari(f"O({l}^4)"))))): return img, stats
    if 'L' in samplers:
        VS = [-12, -8, -6, -4, -4, -4, -2, 0, 0, 0, 1, 2, 3]
        for it in range(3 * N):
            vd = random.choice(VS); ve = random.choice(VS)
            sd = pari(l)**vd * (random.randint(1, l**12) + pari(f"O({l}^{PREC})"))
            mode = it % 3
            if mode == 0:
                se = pari(l)**ve * (random.randint(1, l**12) + pari(f"O({l}^{PREC})"))
            elif mode == 1:   # near cancellation s_e = +-s_d + smaller
                se = random.choice([1, -1]) * sd + pari(l)**random.choice([-4, -2, 0, 1, 2]) * (random.randint(1, l**12) + pari(f"O({l}^{PREC})"))
            else:
                se = pari(l)**ve * (random.randint(1, l**12) + pari(f"O({l}^{PREC})")); sd, se = se, sd
            if sd == 0 or se == 0: continue
            z = lucas_point(l, sd, se)
            if z is None: continue
            if record(z, 'L', (vd, ve, mode)): return img, stats
    return img, stats

if __name__ == '__main__':
    p = int(sys.argv[1]); N = int(sys.argv[3])
    out = {}
    for l in [int(x) for x in sys.argv[2].split(',')]:
        img, st = full_image(l, p, N, seed=l)
        from sympy import legendre_symbol
        print(f'l={l} l%8={l%8} (p/l)={legendre_symbol(p % l, l) if l > 2 else "-"} points S/C/L={st["S"]}/{st["C"]}/{st["L"]} bad={st["bad"]} tuples={len(img)}', flush=True)
        print('   ', ' '.join(','.join(t) for t in sorted(img)), flush=True)
        out[l] = {','.join(t): v for t, v in img.items()}
    json.dump(out, open(f'img_l_{p}_{sys.argv[2].replace(",", "_")[:40]}.json', 'w'), default=str)

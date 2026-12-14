# Written with Claude (an AI model). rev010_B: independent l-adic sampler (PARI p-adic sqrt, class of 2(w+X)) to
# validate mydesc.local_image from below (sampled classes must be in the image) and to measure coverage.
import sys, random, json
sys.path.insert(0, '.')
import mydesc
pari = mydesc.pari
K = 40
def vl(n, l): return mydesc.vl(n, l)
def cls_sample(l, X, Y):
    N = X*X + Y*Y
    if N == 0: return None
    v = vl(N, l)
    if v > K - 10: return None
    if not int(pari.issquare(pari('%d + O(%d^%d)' % (N, l, v + 20)))): return 'ns'
    w = int(pari('lift(sqrt(%d + O(%d^%d)))' % (N, l, v + 20)))   # w as integer approx (sign ambiguity allowed)
    M = l**(v + 18)
    best = None
    for sg in (1, -1):
        z = (sg*w + X) % M
        vz = vl(z, l) if z else 10**9
        if best is None or vz < best[0]: best = (vz, z)
    vz, z = best
    if vz > v//2 + 8: return None
    z2 = 2*z; v2 = vl(z2, l); u = z2 // l**v2
    return (v2 % 2, mydesc.uclass(u, l))
def sample(l, forms, nsamp, rng):
    seen = set(); roots = []
    if l % 4 == 1:
        io = mydesc.iota(l); M = l**K
        for (ar, ai), (br, bi) in forms:
            for sg in (1, -1):
                a = (ar + sg*io*ai) % M; b = (br + sg*io*bi) % M
                if a % l: roots.append(('A', (-b * pow(a, -1, M)) % M))
                if b % l: roots.append(('B', (-a * pow(b, -1, M)) % M))
    for _ in range(nsamp):
        if roots and rng.random() < 0.6:
            ch, x = rng.choice(roots); m = rng.randint(1, 12)
            x = x + l**m * rng.randrange(1, l**3)
            if ch == 'B' and x % l: continue
        else:
            if rng.random() < 0.85: ch, x = 'A', rng.randrange(l**K)
            else: ch, x = 'B', l * rng.randrange(l**(K-1))
        t1, t2 = (x, 1) if ch == 'A' else (1, x)
        res = []
        for F in forms:
            X, Y = mydesc.form_val(F, t1, t2)
            c = cls_sample(l, X, Y)
            if c is None or c == 'ns': res = None; break
            res.append(c)
        if res: seen.add(tuple(res))
    if l == 2 or l % 4 == 1:
        seen |= {tuple((v, u ^ 1) for (v, u) in t) for t in seen}
    return seen
if __name__ == '__main__':
    rng = random.Random(8122026)
    cases = []
    for line in open('twist_rerun.jsonl'):
        x = json.loads(line)
        if x['theirs_insol'] == []: cases.append(x)
    cases = cases[:8]
    pis = {5233: None, 1513: (-27, 28)}
    tot_missing = 0; tot = 0
    for x in cases:
        k = x['k']; s1, s2 = x['s']
        # recover pi from s = pi*tau^2
        r, s = x['tau']; tr, ti = r*r - s*s, 2*r*s
        den = tr*tr + ti*ti
        p0 = (s1*tr + s2*ti) // den; q0 = (s2*tr - s1*ti) // den
        assert p0*p0 + q0*q0 == k
        forms = mydesc.fibre_forms(s1, s2, p0, q0)
        for l in [2, 3, 5, 7, 11, 13, 17, 29, 37, 41, 73, 89, 97, 113]:
            im, u = mydesc.local_image(l, forms)
            sm = sample(l, forms, 1500, rng)
            miss = sm - im
            tot += len(sm); tot_missing += len(miss)
            print(k, x['tau'], 'l', l, '|image|', len(im), '|sampled|', len(sm), 'missing', len(miss), 'undet', u, flush=True)
    print('TOTAL sampled classes', tot, 'missing from image', tot_missing)

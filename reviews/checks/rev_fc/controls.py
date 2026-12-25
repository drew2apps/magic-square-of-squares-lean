#!/usr/bin/env python3
# Written with Claude (an AI model)
# REV_FC controls (i), (iii), (iv), (v). Uses fc_rev.py (the reviewer's implementation).
import sys, math, random, time
import numpy as np
import fc_rev as F
from fc_rev import pari, LData, mask16, fibre_coeffs, legendre

random.seed(20261224)
PR = F.primes_1mod4(1000)
MUTS = [None, 'dropZ2', 'dropZ1Z2', 'i_d3', 'zero_fails', 'no_isotropic']


def rand_fibre(rmax):
    while True:
        r = random.randint(2, rmax)
        s = random.randint(1, r - 1)
        if math.gcd(r, s) == 1 and (r - s) % 2 == 1:
            return r, s


def core(n):
    return int(pari.core(abs(n)))


def bit_of(ds, l):
    idx = 0
    for j, d in enumerate(ds):
        ch = legendre(d, l)
        if ch == 0:
            return None
        if ch == -1:
            idx |= 1 << j
    return idx


# ---------- (i) trivial point sigma = 1, class (core|a|, core|b|, 1, 1) ----------
def control_i(nsmall, nlarge, primes, mutation=None):
    fails = 0
    tested = 0
    failed_fibres = 0
    examples = []
    fibs = [rand_fibre(300) for _ in range(nsmall)] + [rand_fibre(7500000) for _ in range(nlarge)]
    for (r, s) in fibs:
        c = fibre_coeffs(r, s)
        ds = (core(c[0]), core(c[1]), 1, 1)
        ff = False
        for l in primes:
            idx = bit_of(ds, l)
            if idx is None:
                continue
            tested += 1
            if not (mask16(l, c, mutation) >> idx) & 1:
                fails += 1
                ff = True
                if len(examples) < 3:
                    examples.append((r, s, l))
        failed_fibres += ff
    return dict(fibres=len(fibs), tested=tested, fails=fails, failed_fibres=failed_fibres, examples=examples)


# ---------- (v-a) arbitrary sigma on true fibres, Gaussian classes ----------
def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def gdiv_exact(z, w):
    n = w[0] * w[0] + w[1] * w[1]
    x = z[0] * w[0] + z[1] * w[1]
    y = z[1] * w[0] - z[0] * w[1]
    assert x % n == 0 and y % n == 0
    return (x // n, y // n)


def gauss_sqfree_part(z):
    """delta with z = delta * W^2 in Z[i], delta squarefree in Z[i] (unit included)."""
    f = pari(f"factor({z[0]} + ({z[1]})*I)")
    W = (1, 0)
    nrows = len(f[0])
    for t in range(nrows):
        p = f[0][t]
        e = int(f[1][t])
        pr, pi = int(pari.real(p)), int(pari.imag(p))
        if pr * pr + pi * pi == 1:
            continue  # unit row
        for _ in range(e // 2):
            W = gmul(W, (pr, pi))
    return gdiv_exact(z, gmul(W, W))


def local_ok_gauss(l, c, deltas, mutation=None):
    """exists sigma in P^1(F_l): each component of Z_j is 0 or has the character of the same component of delta_j.
    Returns None if l divides some N(delta_j) (prime skipped)."""
    L = LData.get(l)
    comps = F.components(L, c)
    w = np.ones(l + 1, dtype=bool)
    if mutation == 'no_isotropic':
        w &= L.nonisotropic
    for j in range(4):
        x, y = deltas[j]
        tp = legendre(x + L.iota * y, l)
        tm = legendre(x - L.iota * y, l)
        if tp == 0 or tm == 0:
            return None
        cp = L.chi[comps[j][0]]
        cm = L.chi[comps[j][1]]
        if mutation == 'zero_fails':
            w &= (cp == tp) & (cm == tm)
        else:
            w &= ((cp == 0) | (cp == tp)) & ((cm == 0) | (cm == tm))
    return bool(w.any())


def control_va(n, primes, mutation=None, rmax=60, umax=40):
    tested = fails = zero_cases = iso_cases = 0
    ex = []
    for _ in range(n):
        r, s = rand_fibre(rmax)
        while True:
            u = random.randint(-umax, umax)
            v = random.randint(-umax, umax)
            if math.gcd(u, v) == 1 and (u - v) % 2 == 1:
                break
        c = fibre_coeffs(r, s)
        a, b, _, _, s1, s2, _, _ = c
        t1, t2 = u * u - v * v, 2 * u * v
        A, B = t1 + t2, t1 - t2
        Z = [(a * t1, b * t2), (b * t1, a * t2), (A * s1, B * s2), (B * s1, A * s2)]
        deltas = [gauss_sqfree_part(z) for z in Z]
        for l in primes:
            ok = local_ok_gauss(l, c, deltas, mutation)
            if ok is None:
                continue
            tested += 1
            L = LData.get(l)
            if any((z[0] + L.iota * z[1]) % l == 0 or (z[0] - L.iota * z[1]) % l == 0 for z in Z):
                zero_cases += 1
            if (u * u + v * v) % l == 0:
                iso_cases += 1
            if not ok:
                fails += 1
                if len(ex) < 3:
                    ex.append((r, s, u, v, l))
    return dict(points=n, tested=tested, fails=fails, zero_cases=zero_cases, isotropic_cases=iso_cases, examples=ex)


# ---------- (v-b) planted point of prescribed integer class for the 8-coefficient system ----------
SMALLP = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]


def rand_sqfree():
    k = random.choice([0, 0, 1, 1, 2])
    return math.prod(random.sample(SMALLP, k))


def control_vb(n, primes, mutation=None, e1=True):
    tested = fails = 0
    ex = []
    for _ in range(n):
        while True:
            u = random.randint(-30, 30)
            v = random.randint(-30, 30)
            if math.gcd(u, v) == 1 and (u - v) % 2 == 1:
                break
        t1, t2 = u * u - v * v, 2 * u * v
        A, B = t1 + t2, t1 - t2
        ds = [1 if (e1 and j < 2) else rand_sqfree() for j in range(4)]
        ws = [(random.randint(-25, 25), random.randint(-25, 25)) for _ in range(4)]
        sq = [gmul(w, w) for w in ws]
        den = [(t1, t2), (t1, t2), (A, B), (B, A)]
        for l in primes:
            if any(x % l == 0 for x in (t1, t2, A, B)):
                continue
            idx = bit_of(ds, l)
            if idx is None:
                continue
            c = []
            for j in range(4):
                c.append(ds[j] * sq[j][0] * pow(den[j][0], -1, l) % l)
                c.append(ds[j] * sq[j][1] * pow(den[j][1], -1, l) % l)
            tested += 1
            if not (mask16(l, c, mutation) >> idx) & 1:
                fails += 1
                if len(ex) < 3:
                    ex.append((u, v, ds, ws, l))
    return dict(plants=n, tested=tested, fails=fails, examples=ex)


# ---------- (v-c) whole J3 pipeline on a synthetic system with a planted point of class (1, 1, d3, d4) ----------
PM8 = [7, 17, 23, 31, 41, 47, 71, 73, 79, 89, 97, 103, 113, 127, 137, 151]


def control_vc(n, primes):
    planted_alive = 0
    others = []
    for _ in range(n):
        while True:
            u = random.randint(-30, 30)
            v = random.randint(-30, 30)
            if math.gcd(u, v) == 1 and (u - v) % 2 == 1:
                break
        t1, t2 = u * u - v * v, 2 * u * v
        A, B = t1 + t2, t1 - t2
        k = random.randint(2, 6)
        P = sorted(random.sample(PM8, k))
        assign = [random.randint(0, 2) for _ in range(k)]
        d3 = math.prod(p for p, t in zip(P, assign) if t == 1)
        d4 = math.prod(p for p, t in zip(P, assign) if t == 2)
        ws = [(random.randint(-25, 25), random.randint(-25, 25)) for _ in range(4)]
        sq = [gmul(w, w) for w in ws]
        # integer coefficients: Z_j(sigma0) = d_j * (w_j * (scale))^2
        c = [sq[0][0] * t1 * t2 * t2, sq[0][1] * t1 * t1 * t2,
             sq[1][0] * t1 * t2 * t2, sq[1][1] * t1 * t1 * t2,
             d3 * sq[2][0] * A * B * B, d3 * sq[2][1] * A * A * B,
             d4 * sq[3][0] * B * A * A, d4 * sq[3][1] * B * B * A]
        # exact check of the plant
        Z3 = (c[4] * A, c[5] * B)
        assert Z3 == (d3 * sq[2][0] * (A * B) ** 2, d3 * sq[2][1] * (A * B) ** 2)
        res = F.j3_fibre(0, 0, primes, None, want_detail=False, P=P, c=c)
        idx = sum(t * 3 ** i for i, t in enumerate(assign))
        planted_alive += bool(res['alive'][idx])
        others.append(res['nsurv'] - int(res['alive'][idx]))
    return dict(plants=n, planted_pair_survives=planted_alive, mean_other_survivors=sum(others) / n,
                plants_with_no_other_survivor=sum(1 for x in others if x == 0))


# ---------- cross-check: Gaussian-class routine vs mask16 on integer classes ----------
def crosscheck(n):
    bad = tot = 0
    for _ in range(n):
        r, s = rand_fibre(random.choice([50, 5000000]))
        c = fibre_coeffs(r, s)
        l = random.choice(PR)
        L = LData.get(l)
        nres = next(x for x in range(2, l) if L.chi[x] == -1)
        m = mask16(l, c)
        for idx in range(16):
            deltas = [((nres if (idx >> j) & 1 else 1), 0) for j in range(4)]
            tot += 1
            if local_ok_gauss(l, c, deltas) != bool((m >> idx) & 1):
                bad += 1
    return tot, bad


# ---------- (iii) mutation on J3, (iv) monotonicity ----------
def j3_summary(primes, mutation=None):
    nf = tot = 0
    for (r, s) in F.load_fibres():
        res = F.j3_fibre(r, s, primes, mutation, want_detail=False)
        if res['nsurv']:
            nf += 1
            tot += res['nsurv']
    return nf, tot


def monotone():
    bounds = [30, 50, 75, 100, 150, 200, 500, 1000, 2000]
    ok = True
    rows = []
    for (r, s) in F.load_fibres():
        prev = None
        counts = []
        for bnd in bounds:
            res = F.j3_fibre(r, s, F.primes_1mod4(bnd), None, want_detail=False)
            alive = res['alive']
            counts.append(int(alive.sum()))
            if prev is not None and (alive & ~prev).any():
                ok = False
            prev = alive
        rows.append((r, s, counts))
    return ok, bounds, rows


if __name__ == '__main__':
    what = sys.argv[1]
    t0 = time.time()
    if what == 'i':
        print("(i) trivial point, class (core|a|, core|b|, 1, 1), 1000 small (r<=300) + 1000 large (r<=7.5e6) fibres, all l=1 mod 4 < 1000:")
        print("   ", control_i(1000, 1000, PR))
    elif what == 'mut':
        print("(iii) mutations. J3 = (fibres with survivors, total surviving pairs) over the 36 fibres, l < 1000;")
        print("      ctl_i on 150+150 fibres; ctl_va on 300 random (tau, sigma); ctl_vb on 300 plants (d1=d2=1).")
        for mu in MUTS:
            random.seed(7)
            j = j3_summary(PR, mu)
            ci = control_i(150, 150, PR, mu)
            va = control_va(300, PR, mu) if mu in (None, 'zero_fails', 'no_isotropic') else None
            vb = control_vb(300, PR, mu)
            print(f"  mutation={mu}: J3 survivors {j}; ctl_i fails {ci['fails']}/{ci['tested']} (fibres failing {ci['failed_fibres']}/{ci['fibres']});"
                  f" ctl_vb fails {vb['fails']}/{vb['tested']}" + (f"; ctl_va fails {va['fails']}/{va['tested']}" if va else ""))
            sys.stdout.flush()
    elif what == 'mono':
        ok, bounds, rows = monotone()
        print("(iv) monotonicity: survivors per bound", bounds)
        for r, s, cts in rows:
            print("   ", r, s, cts)
        print("    nested (no dead pair revived):", ok)
    elif what == 'va':
        print("(v-a) random sigma on random true fibres, Gaussian squarefree classes read off from the actual Z_j:")
        print("   ", control_va(1500, PR))
        print("    larger sizes:", control_va(300, PR, None, rmax=3000, umax=2000))
    elif what == 'vb':
        print("(v-b) planted point with prescribed integer classes for the 8-coefficient system:")
        print("    d1=d2=1 (the J3 code path):", control_vb(1500, PR, None, True))
        print("    general d1..d4:", control_vb(1500, PR, None, False))
    elif what == 'vc':
        print("(v-c) whole J3 pipeline (pair enumeration included) on synthetic systems with a planted class (1, 1, d3, d4):")
        print("   ", control_vc(400, PR))
    elif what == 'units':
        for mu in ('i_d3', 'i_d4', 'i_d34'):
            print(f"  unit variant {mu}: J3 (fibres with survivors, surviving pairs) =", j3_summary(PR, mu))
    elif what == 'cross':
        print("cross-check Gaussian-class routine vs mask16 on integer classes (cases, mismatches):", crosscheck(400))
    print(f"# time {time.time()-t0:.1f}s")

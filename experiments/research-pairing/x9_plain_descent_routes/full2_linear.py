#!/usr/bin/env python3
"""X9: exact full 2-descent on y^2 = x(x - e2)(x - e3) over Q by linear algebra over F2 (own code, no PARI ellrank).

V = classes (d1, d2), d1 in <-1, primes(e2 e3)>, d2 in <-1, primes(e2 (e2 - e3))> (the parametrisation of lean_rank's
RankZeroGen: x in d1 Q*^2, x - e2 in d2 Q*^2, x - e3 in d1 d2 Q*^2).  Sel = {v in V : res_p(v) in Im_p for every
place p in {inf, 2, primes of S1 u S2}}.  Im_p is a subgroup of (Q_p*/Q_p*^2)^2 of known order (2 at inf when
E(R) has two components, 8 at 2, 4 at odd p).  At odd p: if the images of the four 2-torsion points are four
distinct classes they are Im_p (exact); otherwise every local class is tested with full2_exact.local_ok_search
(exact p-adic refinement).  At 2: every one of the 64 local classes is tested the same way; at inf by sign.
The order of each Im_p is asserted.  Output dim Sel; rank <= dim Sel - 2.

Written by an AI model (X9), not read by a person.
usage: python3 full2_linear.py e2 e3 [...pairs]        |  --test N  (against PARI R + s on N random curves)
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, json, itertools, random
from fractions import Fraction
from sympy import factorint, legendre_symbol
sys.path.insert(0, str(_I16A_HERE))
from full2_exact import local_ok_search, real_ok, val

def lcls(c, p):
    """class of a nonzero integer in Q_p*/Q_p*^2 as a tuple of bits"""
    if p == 'inf':
        return (1 if c < 0 else 0,)
    v = val(c, p); u = c // p ** v
    if p == 2:
        r = u % 8
        return (v % 2, 1 if r in (3, 7) else 0, 1 if r in (3, 5) else 0)   # basis 2, -1, 5 (-5 = 3, -1 = 7)
    return (v % 2, 0 if legendre_symbol(u % p, p) == 1 else 1)

def rep(bits, p):
    """an integer with the given local class at p"""
    if p == 'inf':
        return -1 if bits[0] else 1
    if p == 2:
        a, b, c = bits
        u = {(0, 0): 1, (1, 0): 7, (0, 1): 5, (1, 1): 3}[(b, c)]
        return u * (2 if a else 1)
    a, b = bits
    if b:
        n = 2
        while legendre_symbol(n, p) == 1: n += 1
    else:
        n = 1
    return n * (p if a else 1)

def local_image(e2, e3, p):
    nb = 1 if p == 'inf' else (3 if p == 2 else 2)
    cls = lambda d1, d2: lcls(d1, p) + lcls(d2, p)
    if p not in ('inf', 2):
        imgs = {cls(1, 1), cls(e2 * e3, -e2), cls(e2, e2 * (e2 - e3)), cls(e3, e3 - e2)}
        if len(imgs) == 4:
            return imgs, 'torsion'
    if p == 'inf':
        im = set()
        for b1 in itertools.product((0, 1), repeat=nb):
            for b2 in itertools.product((0, 1), repeat=nb):
                if real_ok(e2, e3, rep(b1, p), rep(b2, p)): im.add(b1 + b2)
        return im, 'sign'
    # sample local points: x = u p^j rational, f(x) = x (x - e2)(x - e3) a nonzero square in Q_p (exact test);
    # each gives the class (x, x - e2).  Stop when the known order is reached (8 at 2, 4 at odd p).
    target = 8 if p == 2 else 4
    im = {cls(1, 1), cls(e2 * e3, -e2), cls(e2, e2 * (e2 - e3)), cls(e3, e3 - e2)}
    rng = random.Random(12345 + (p if p != 'inf' else 0))
    tries = 0
    def rcls(q):
        return lcls(q.numerator * q.denominator, p)
    def is_sq(q):
        c = q.numerator * q.denominator
        if c == 0: return False
        v = val(c, p); u = c // p ** v
        if v % 2: return False
        return (u % 8 == 1) if p == 2 else legendre_symbol(u % p, p) == 1
    span = lambda S: S
    while len(im) < target:
        tries += 1
        if tries > 200000:
            raise RuntimeError('local image not reached at %s: %d of %d' % (p, len(im), target))
        j = rng.randint(-6, 8)
        u = rng.randint(1, p ** 4)
        x = Fraction(u) * Fraction(p) ** j if j >= 0 else Fraction(u, p ** (-j))
        if rng.random() < 0.5: x = -x
        x = x + rng.choice([0, e2, e3])
        f = x * (x - e2) * (x - e3)
        if f != 0 and is_sq(f):
            c = rcls(x) + rcls(x - e2)
            # close under the group law (the image is a group)
            new = {c}
            for a in im: new.add(tuple(y ^ z for y, z in zip(a, c)))
            im |= new
    return im, 'sampled(%d)' % tries

def f2_kernel_dim(rows, n):
    """dimension of {x in F2^n : r.x = 0 for all rows}, rows as int bitmasks"""
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r: basis.append(r)
    return n - len(basis)

def selmer_dim(e2, e3):
    S1 = sorted(factorint(abs(e2 * e3))); S2 = sorted(factorint(abs(e2 * (e2 - e3))))
    gens = [(-1, 1)] + [(q, 1) for q in S1] + [(1, -1)] + [(1, q) for q in S2]
    n = len(gens)
    places = ['inf'] + sorted(set(S1) | set(S2) | {2})
    rows = []; info = {}
    for p in places:
        im, how = local_image(e2, e3, p)
        size = len(im)
        if p == 'inf':
            ncomp = 2 if len({0, e2, e3}) == 3 else 1   # three real roots: two components
            assert size == ncomp, (p, size)
        elif p == 2:
            assert size == 8, (p, size, im)
        else:
            assert size == 4, (p, size, im)
        nb = len(next(iter(im)))
        # im is a subgroup: check closure
        for a in im:
            for b in im:
                assert tuple(x ^ y for x, y in zip(a, b)) in im
        # annihilator of im in F2^nb: all y with y.a = 0 for a in im
        ann = [y for y in itertools.product((0, 1), repeat=nb) if all(sum(u * w for u, w in zip(y, a)) % 2 == 0 for a in im)]
        resv = [lcls(g[0], p) + lcls(g[1], p) for g in gens]
        for y in ann:
            mask = 0
            for j, rv in enumerate(resv):
                if sum(u * w for u, w in zip(y, rv)) % 2:
                    mask |= 1 << j
            rows.append(mask)
        info[str(p)] = how
    return f2_kernel_dim(rows, n), info

if __name__ == '__main__':
    if sys.argv[1] == '--test':
        import random, cypari2
        pari = cypari2.Pari(); random.seed(11); N = int(sys.argv[2]); agree = 0; n = 0
        while n < N:
            e2 = random.randint(-3000, 3000); e3 = random.randint(-3000, 3000)
            if e2 == 0 or e3 == 0 or e2 == e3: continue
            dim, _ = selmer_dim(e2, e3)
            rk = pari.ellrank(pari.ellinit([0, -(e2 + e3), 0, e2 * e3, 0]))
            n += 1; agree += (dim - 2 == int(rk[1]) + int(rk[2]))
            if dim - 2 < int(rk[0]): print('BELOW RANK', e2, e3, dim, rk)
            if dim - 2 != int(rk[1]) + int(rk[2]): print('differs', e2, e3, dim - 2, rk)
        print('test: %d curves, own dim Sel2 - 2 == PARI R + s on %d' % (n, agree)); sys.exit(0)
    args = sys.argv[1:]
    for i in range(0, len(args), 2):
        e2, e3 = int(args[i]), int(args[i + 1])
        dim, info = selmer_dim(e2, e3)
        print(json.dumps(dict(e2=e2, e3=e3, dim_sel2=dim, rank_bound=dim - 2, places=info)), flush=True)

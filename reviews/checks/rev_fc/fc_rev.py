#!/usr/bin/env python3
# Written with Claude (an AI model)
# REV_FC reviewer's own implementation of the fine-class local test (J2) and the J3 computation.
# Written from the prose of the claim only.
#
# Core object: for a prime l = 1 mod 4 and a coefficient vector c = (c1..c8) the four forms
#   Z1 = c1 t1 + i c2 t2, Z2 = c3 t1 + i c4 t2, Z3 = c5 A + i c6 B, Z4 = c7 B + i c8 A
# (fibre tau: c = (a, b, b, a, s1, s2, s1, s2)), evaluated at every sigma = (u : v) in P^1(F_l),
# t1 = u^2 - v^2, t2 = 2uv, A = t1 + t2, B = t1 - t2, and split into the two components
# Z^+ = Re + iota Im, Z^- = Re - iota Im with iota^2 = -1 mod l.
# mask16(l, c) has bit idx set (idx = sum_j 2^j [eps_j = -1]) iff some sigma has, for every j,
# both components of Z_j in {0} u {x : chi(x) = eps_j}.
import sys, math, random, itertools, time
import numpy as np
from cypari2 import Pari
pari = Pari()
pari.allocatemem(256 * 10**6)


def primes_1mod4(hi, lo=5):
    return [int(p) for p in pari.primes([lo, hi]) if int(p) % 4 == 1]


class LData:
    cache = {}

    def __init__(self, l):
        self.l = l
        io = None
        for g in range(2, l):
            x = pow(g, (l - 1) // 4, l)
            if (x * x) % l == l - 1:
                io = x
                break
        assert io is not None and (io * io + 1) % l == 0
        self.iota = io
        chi = np.full(l, -1, dtype=np.int8)
        chi[0] = 0
        x = np.arange(1, l, dtype=np.int64)
        chi[(x * x) % l] = 1
        self.chi = chi
        u = np.concatenate([np.ones(l, dtype=np.int64), np.zeros(1, dtype=np.int64)])
        v = np.concatenate([np.arange(l, dtype=np.int64), np.ones(1, dtype=np.int64)])
        self.u, self.v = u, v
        self.t1 = (u * u - v * v) % l
        self.t2 = (2 * u * v) % l
        self.A = (self.t1 + self.t2) % l
        self.B = (self.t1 - self.t2) % l
        self.nonisotropic = ((u * u + v * v) % l) != 0

    @classmethod
    def get(cls, l):
        if l not in cls.cache:
            cls.cache[l] = cls(l)
        return cls.cache[l]


def components(L, c):
    """list over j of (Z_j^+, Z_j^-) arrays over P^1(F_l)."""
    l, io = L.l, L.iota
    c = [int(x) % l for x in c]
    re = [c[0] * L.t1, c[2] * L.t1, c[4] * L.A, c[6] * L.B]
    im = [c[1] * L.t2, c[3] * L.t2, c[5] * L.B, c[7] * L.A]
    out = []
    for j in range(4):
        zp = (re[j] + io * im[j]) % l
        zm = (re[j] - io * im[j]) % l
        out.append((zp, zm))
    return out


def mask16(l, c, mutation=None):
    """16-bit mask of achievable integer class sign patterns (eps1..eps4) at l.
    mutation: None | 'dropZ2' | 'i_d3' | 'zero_fails' | 'no_isotropic' | 'dropZ1Z2'"""
    L = LData.get(l)
    comps = components(L, c)
    if mutation in ('i_d3', 'i_d4', 'i_d34'):
        # class of Z3 (resp. Z4, both) taken as i*d: divide the components by (iota, -iota)
        inv = pow(L.iota, -1, l)
        for j in ([2] if mutation == 'i_d3' else [3] if mutation == 'i_d4' else [2, 3]):
            zp, zm = comps[j]
            comps[j] = ((zp * inv) % l, (zm * (l - inv)) % l)
    ok = []
    for j in range(4):
        cp = L.chi[comps[j][0]]
        cm = L.chi[comps[j][1]]
        if mutation == 'zero_fails':
            okp = (cp == 1) & (cm == 1)
            okm = (cp == -1) & (cm == -1)
        else:
            okp = (cp >= 0) & (cm >= 0)
            okm = (cp <= 0) & (cm <= 0)
        ok.append((okp, okm))
    if mutation == 'dropZ2':
        ok[1] = (np.ones(l + 1, dtype=bool), np.ones(l + 1, dtype=bool))
    if mutation == 'dropZ1Z2':
        ok[0] = (np.ones(l + 1, dtype=bool), np.ones(l + 1, dtype=bool))
        ok[1] = (np.ones(l + 1, dtype=bool), np.ones(l + 1, dtype=bool))
    base = L.nonisotropic if mutation == 'no_isotropic' else None
    m = 0
    for idx in range(16):
        w = ok[0][idx & 1] & ok[1][(idx >> 1) & 1] & ok[2][(idx >> 2) & 1] & ok[3][(idx >> 3) & 1]
        if base is not None:
            w = w & base
        if w.any():
            m |= 1 << idx
    return m


def fibre_coeffs(r, s):
    s1 = r * r - s * s
    s2 = 2 * r * s
    a = s1 + s2
    b = s1 - s2
    return (a, b, b, a, s1, s2, s1, s2)


def admissible_primes(r, s):
    n = [r, s, r - s, r + s]
    ps = set()
    for x in n:
        f = pari.factor(x)
        for p in f[0]:
            p = int(p)
            if p % 8 in (1, 7):
                ps.add(p)
    return sorted(ps)


def legendre(x, l):
    x %= l
    if x == 0:
        return 0
    return 1 if pow(x, (l - 1) // 2, l) == 1 else -1


def j3_fibre(r, s, primes, mutation=None, want_detail=True, P=None, c=None):
    """Return dict with admissible primes, number of pairs, survivors, first-kill statistics.
    P: optional override of the admissible prime list (used only by the robustness run)."""
    if P is None:
        P = admissible_primes(r, s)
    k = len(P)
    if c is None:
        c = fibre_coeffs(r, s)   # c override: synthetic 8-coefficient systems of control (v-c)
    npairs = 3 ** k
    # assignment matrix: column i in {0 (neither), 1 (d3), 2 (d4)}
    idx = np.arange(npairs, dtype=np.int64)
    assign = np.empty((npairs, k), dtype=np.int8)
    for i in range(k):
        assign[:, i] = (idx // (3 ** i)) % 3
    in3 = (assign == 1)
    in4 = (assign == 2)
    alive = np.ones(npairs, dtype=bool)
    firstkill = np.zeros(npairs, dtype=np.int64)  # prime at which the pair first fails (0 = never)
    killsets = {}
    masks = {}
    for l in primes:
        m = mask16(l, c, mutation)
        masks[l] = m
        chis = [legendre(p, l) for p in P]
        e3 = np.zeros(npairs, dtype=np.int64)
        e4 = np.zeros(npairs, dtype=np.int64)
        skip = np.zeros(npairs, dtype=bool)
        for i in range(k):
            if chis[i] == -1:
                e3 ^= in3[:, i]
                e4 ^= in4[:, i]
            elif chis[i] == 0:
                skip |= (assign[:, i] != 0)   # l | d3 d4: prime skipped for this pair
        bit = 4 * e3 + 8 * e4               # eps1 = eps2 = +1
        passes = ((m >> bit) & 1).astype(bool) | skip
        fails = ~passes
        newly = alive & fails
        firstkill[newly] = l
        killsets[l] = fails
        alive &= passes
    res = dict(r=r, s=s, P=P, k=k, npairs=npairs, nsurv=int(alive.sum()), masks=masks)
    surv = []
    for t in np.nonzero(alive)[0][:50]:
        d3 = math.prod(P[i] for i in range(k) if assign[t, i] == 1)
        d4 = math.prod(P[i] for i in range(k) if assign[t, i] == 2)
        surv.append((d3, d4))
    res['survivors'] = surv
    res['alive'] = alive
    if want_detail:
        res['Lmin'] = int(firstkill.max()) if alive.sum() == 0 else None
        res['firstkillers'] = sorted(set(int(x) for x in firstkill if x))
        # greedy small killing set
        remaining = np.ones(npairs, dtype=bool)
        chosen = []
        while remaining.any():
            best, bestn = None, 0
            for l in primes:
                n = int((remaining & killsets[l]).sum())
                if n > bestn:
                    best, bestn = l, n
            if best is None:
                break
            chosen.append(best)
            remaining &= ~killsets[best]
        res['greedy'] = chosen
        res['greedy_complete'] = not remaining.any()
        # the pair (1,1): first prime killing it
        res['kill_11'] = int(firstkill[0])
    return res


def load_fibres(path='<workspace>/wall_r3/e1_good_all36.txt'):
    out = []
    for line in open(path):
        w = line.split()
        if len(w) >= 2:
            out.append((int(w[0]), int(w[1])))
    return out


if __name__ == '__main__':
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    mutation = sys.argv[2] if len(sys.argv) > 2 else None
    primes = primes_1mod4(bound)
    fibres = load_fibres()
    t0 = time.time()
    print(f"# J3 run, primes l = 1 mod 4, l < {bound}: {len(primes)} primes; mutation = {mutation}")
    print("# r s | admissible primes | #pairs | #survivors | Lmin (smallest bound killing all) | first prime killing (1,1) | greedy killing set")
    tot_surv = 0
    for (r, s) in fibres:
        assert r > s > 0 and math.gcd(r, s) == 1 and (r - s) % 2 == 1
        res = j3_fibre(r, s, primes, mutation)
        tot_surv += res['nsurv']
        print(f"{r} {s} | {res['P']} | {res['npairs']} | {res['nsurv']} | {res['Lmin']} | {res['kill_11']} | {res['greedy']}"
              + (f" | SURVIVORS (d3,d4): {res['survivors']}" if res['nsurv'] else ""))
        sys.stdout.flush()
    print(f"# total surviving pairs over {len(fibres)} fibres: {tot_surv}; time {time.time()-t0:.1f}s")

"""Written by an AI model, not read by a person.

GOOD_PRIME.md, items 1 and 2: the local image of the four-class cover at good primes, by an enumeration of P^1(F_p)
that shares no code with experiments/census_extended/stress_test_and_degenerate_types/g1/exact_local.py, and three models for the kill frequency.

For a prime p = 1 (mod 4) and a residue r = m/n (mod p) that is good (r not 0, +-1, r^2 != -1, r^8 + 14 r^4 + 1 != 0),
the four Gaussian forms split into 8 linear forms over F_p.  A point t of P^1(F_p) carries the label vector
e = (e0, e8, eL, eU) in F_2^4 (e_j = 0 if the components of gamma_j(t) are squares, 1 if both are non-squares; if one
component vanishes, the class of the other) when the two components of each gamma_j have the same class; the set
allowed at p is the set of e and e + 1111 over such t (the common unit of Z_p).  A tuple (d0, d8, dL, dU) of p-adic
units is locally soluble at p exactly when its vector of Legendre symbols is allowed (Hensel, quoted).
For p = 3 (mod 4): all or nothing; everything iff some t has F0, F8, L, U all non-zero squares.

Printed: per prime the mean fraction of the 16 vectors allowed (s_p), the loss by symmetry type, the three models
  A: loss = exp(-(p+1)/256)   (the coordinator's),   B: exp(-(p+1)/128)   (8 conditions modulo the common unit),
  C: exp(-(p+1)/512) for the 4 vectors fixed by the Klein group of the fibre, exp(-(p+1)/256) for the other 12;
totals compared with the repository's h3 counts; the product of s_p (the model's probability that a fixed tuple
survives every good prime = 1 mod 4).
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/good_model.py"""
import sys, math, random
from pathlib import Path
import numpy as np
from sympy import primerange

FULL = 1300          # every good residue for p < FULL
SAMP = 6100          # 120 random residues for FULL < p < SAMP
HW = 67583           # review z8: (p - 511)^2 > 66564 p from here on

def forms(m, n):     # (alpha, beta) with gamma = alpha u + beta v; as scripts/census/cover_descent/tuple_descent.magic
    return [((0*m, n), (m, 0*n)), ((0*m, -m), (n, 0*m)), ((m + n, m - n), (-n - m, m - n)), ((m - n, m + n), (n - m, n + m))]

def chi_table(p):
    t = np.ones(p, dtype=np.int8); x = np.arange(1, p, dtype=np.int64); t[(x*x) % p] = 0; t[0] = 2
    return t                                      # 0 square, 1 non-square, 2 zero

def good_residues(p):
    r = np.arange(p, dtype=np.int64); r4 = pow(r, 4, p) if False else (r*r % p)**2 % p
    ok = (r != 0) & (r != 1) & (r != p - 1) & ((r*r + 1) % p != 0) & ((r4*r4 + 14*r4 + 1) % p != 0)
    return r[ok]

def allowed_masks(p, res):
    """For p = 1 (4): array of 16-bit masks of allowed vectors, one per residue in res (m = r, n = 1)."""
    iota = next(x for x in range(2, p) if (x*x + 1) % p == 0); chi = chi_table(p)
    m = np.asarray(res, dtype=np.int64)[:, None]; n = np.ones_like(m)
    u = np.concatenate([np.arange(p, dtype=np.int64), [1]])[None, :]; v = np.concatenate([np.ones(p, dtype=np.int64), [0]])[None, :]
    ok = np.ones((len(res), p + 1), dtype=bool); code = np.zeros((len(res), p + 1), dtype=np.int64)
    for j, (al, be) in enumerate(forms(m, n)):
        c = []
        for s in (1, -1):
            a = (al[0] + s*iota*al[1]) % p; b = (be[0] + s*iota*be[1]) % p
            c.append(chi[(a*u + b*v) % p])
        z0, z1 = c[0] == 2, c[1] == 2
        ok &= (c[0] == c[1]) | (z0 ^ z1)
        code |= np.where(z0, c[1], c[0]).astype(np.int64) << j
    bits = np.where(ok, (1 << code) | (1 << (code ^ 15)), 0)
    return np.bitwise_or.reduce(bits, axis=1)

def all_or_nothing(p, res):
    """For p = 3 (4): True where some t has the four norms non-zero squares."""
    chi = chi_table(p); m = np.asarray(res, dtype=np.int64)[:, None]; n = np.ones_like(m)
    u = np.concatenate([np.arange(p, dtype=np.int64), [1]])[None, :]; v = np.concatenate([np.ones(p, dtype=np.int64), [0]])[None, :]
    ok = np.ones((len(res), p + 1), dtype=bool)
    for al, be in forms(m, n):
        x = (al[0]*u + be[0]*v) % p; y = (al[1]*u + be[1]*v) % p
        ok &= chi[(x*x + y*y) % p] == 0
    return ok.any(axis=1)

def vtype(e, eps):   # (e0 + e8 + eps, eL + eU + eps)
    return (((e >> 0) + (e >> 1) + eps) & 1, ((e >> 2) + (e >> 3) + eps) & 1)

def main():
    rnd = random.Random(20261127); good = True
    print('p = 1 (mod 4): s_p = mean fraction of the 16 label vectors allowed; loss = 1 - s_p; by type: 00 (fixed by the')
    print('Klein group), 11, 01, 10 (stabiliser of order 2); models A, B, C as in the docstring')
    print('    p  residues  s_p     loss    loss00  loss11  loss01  loss10  modelA  modelB  modelC  empty')
    tot_res = tot_lose = tot_empty = 0; last_empty = 0; logprod = {k: 0.0 for k in 'eABCgh'}; rows = {}
    sym = [0, 0]
    pop = np.array([bin(x).count('1') for x in range(1 << 16)], dtype=np.int64)
    show = set([17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 137, 193, 197, 313, 401, 509, 617, 809, 1069, 1153, 1297, 2017, 3001, 4001, 5003, 6089])
    for p in primerange(17, SAMP):
        if p % 4 != 1: continue
        res = good_residues(p); full = p < FULL
        if not full: res = np.array(sorted(rnd.sample(list(res), 120)))
        masks = np.concatenate([allowed_masks(p, res[i:i + 200]) for i in range(0, len(res), 200)])
        eps = 1 if p % 8 == 5 else 0
        def img(mask, f): return sum(1 << f(e) for e in range(16) if mask >> e & 1)
        s1 = lambda e: ((e >> 1 & 1) ^ eps) | (((e & 1) ^ eps) << 1) | (e & 12)
        s2 = lambda e: (e & 3) | (((e >> 3 & 1) ^ eps) << 2) | (((e >> 2 & 1) ^ eps) << 3)
        for mk in set(int(x) for x in masks): sym[0] += 1; sym[1] += img(mk, s1) == mk and img(mk, s2) == mk
        byt = {}
        for e in range(16): byt.setdefault(vtype(e, eps), []).append(e)
        loss_t = {t: float(np.mean([1 - ((masks >> e) & 1).mean() for e in es])) for t, es in byt.items()}
        s = float(pop[masks].mean())/16; lam = p + 1
        mA = math.exp(-lam/256); mB = math.exp(-lam/128); mC = 0.25*math.exp(-lam/512) + 0.75*math.exp(-lam/256)
        if full:
            tot_res += len(res); tot_lose += int((masks != 65535).sum()); ne = int((masks == 0).sum()); tot_empty += ne
            if ne: last_empty = p
            if p <= 1153: chk = (tot_res, tot_lose, tot_empty, last_empty)
        logprod['e'] += math.log(s); logprod['A'] += math.log(1 - mA); logprod['B'] += math.log(1 - mB); logprod['C'] += math.log(1 - mC)
        rows[p] = (s, loss_t); logprod['g'] += math.log(1 - (len(good_residues(p))/(p + 1))*(1 - s)); logprod['h'] += math.log(1 - 0.79*(len(good_residues(p))/(p + 1))*(1 - s))
        if p in show:
            print('%5d  %6d%s  %.4f  %.4f  %.4f  %.4f  %.4f  %.4f  %.4f  %.4f  %.4f  %d' % (p, len(res), ' ' if full else 's', s, 1 - s,
                  loss_t[(0, 0)], loss_t[(1, 1)], loss_t[(0, 1)], loss_t[(1, 0)], mA, mB, mC, int((masks == 0).sum())))
    print('(s after the number of residues: 120 random good residues, seed fixed; otherwise every good residue)')
    print('check against experiments/census_extended/phantoms_and_survivor_hunt/h3 (17 <= p <= 1153): good residues %d (h3: 49764), residues that lose a vector %d (h3: 17224), empty sets %d (h3: 36), largest prime with an empty set %d (h3: 137)' % chk)
    good &= chk == (49764, 17224, 36, 137)
    print('Klein group: distinct allowed sets (per prime) invariant under (e0,e8,eL,eU) -> (e8+c, e0+c, eL, eU) and -> (e0, e8, eU+c, eL+c), c = 1 iff p = 5 (mod 8): %d of %d' % (sym[1], sym[0]))
    good &= sym[0] == sym[1]
    # which type loses most, pooled over 400 < p < FULL (full tables)
    pool = {t: np.mean([rows[p][1][t] for p in rows if 400 < p < FULL]) for t in [(0, 0), (1, 1), (0, 1), (1, 0)]}
    print('mean loss for 400 < p < %d by type: 00: %.4f  11: %.4f  01: %.4f  10: %.4f' % (FULL, pool[(0, 0)], pool[(1, 1)], pool[(0, 1)], pool[(1, 0)]))
    good &= pool[(0, 0)] > 3*max(pool[(1, 1)], pool[(0, 1)], pool[(1, 0)])
    # tail SAMP..HW by model C scaled by the empirical/model ratio of the last 40 sampled primes
    ps = [p for p in rows if p >= FULL][-40:]
    emp = sum(1 - rows[p][0] for p in ps); mod = sum(0.25*math.exp(-(p + 1)/512) + 0.75*math.exp(-(p + 1)/256) for p in ps)
    tailC = sum(math.log(1 - (0.25*math.exp(-(p + 1)/512) + 0.75*math.exp(-(p + 1)/256))) for p in primerange(SAMP, HW) if p % 4 == 1)
    print('sum of losses at the last 40 sampled primes: computed %.4f, model C %.4f' % (emp, mod))
    print('log10 of the product of s_p over p = 1 (4), 17 <= p < %d: computed %.2f; model A %.2f; model B %.2f; model C %.2f' % (
        SAMP, logprod['e']/math.log(10), logprod['A']/math.log(10), logprod['B']/math.log(10), logprod['C']/math.log(10)))
    print('log10 of the model-C product over %d <= p < %d: %.4f (times the ratio above: %.4f)' % (SAMP, HW, tailC/math.log(10), tailC/math.log(10)*emp/max(mod, 1e-12)))
    print('the same with each prime counted only when it is good for the ratio (weight = good residues/(p+1)): log10 of the product of 1 - g_p (1 - s_p): %.2f' % (logprod['g']/math.log(10)))
    print('  and with every kill rate multiplied by 0.79 (the ratio killed/expected on residual tuples in good_direct.txt): %.2f' % (logprod['h']/math.log(10)))
    # item 4: expected number of (ratio, tuple) pairs locally soluble everywhere with m <= H, non-degenerate ratios
    rho = 2807/205172879*6306/836        # ratios with a residual tuple (LEDGER, 15000 < m <= 30000) times tuples per such ratio (G2, 836 ratios)
    print('item 4: residual tuples per ratio: %.3g; expected number of everywhere locally soluble (ratio, tuple) pairs with m <= H = (3/pi^2) H^2 rho Pi' % rho)
    for key, name in (('g', 'uncalibrated'), ('h', 'calibrated 0.79')):
        Pi = math.exp(logprod[key]); c = 3/math.pi**2*rho*Pi
        print('  %s: Pi = %.2e; expected number for m <= 30000: %.1e; H with expectation 1: %.1e' % (name, Pi, c*30000**2, (1/c)**0.5))
    for cut in (100, 200, 400, 1000):
        print('  log10 of the computed product over %d < p < %d: %.2f' % (cut, SAMP, sum(math.log(rows[p][0]) for p in rows if p > cut)/math.log(10)))
    # p = 3 (mod 4)
    print('p = 3 (mod 4): good residues with no point t (the prime kills every tuple of the ratio); model (15/16)^(p+1)')
    out = []; last = 0
    for p in primerange(7, 1200):
        if p % 4 != 3: continue
        res = good_residues(p); has = np.concatenate([all_or_nothing(p, res[i:i + 400]) for i in range(0, len(res), 400)])
        k = int((~has).sum())
        if k: out.append('%d: %d of %d (model %.1f)' % (p, k, len(res), len(res)*(15/16)**(p + 1))); last = p
        if p % 8 == 3: good &= k == 0
    print('  ' + '; '.join(out)); print('  none at p = 3 (mod 8); largest p < 1200 with an empty residue: %d (review z8: 151)' % last)
    good &= last == 151
    print('# matches' if good else '# DIFFERS')
if __name__ == '__main__': main()

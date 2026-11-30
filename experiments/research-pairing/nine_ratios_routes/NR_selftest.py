#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

NR_selftest.py: this folder's descents against PARI on curves that have nothing to do with the routes.
(A) 2-isogeny bound of NR_lib.two_isogeny >= PARI's ellrank lower..upper consistency: never below PARI's upper
    bound minus what the Cassels pairing removes; precisely: own bound >= PARI upper bound, on 24 curves
    y^2 = x(x^2 + a x + b) (fixed list from a fixed seed).
(B) dim Sel^2 of NR_lib.full_Q3 == T + upper + s of PARI (its 2-Selmer rank), on 16 curves with full 2-torsion.
(C) dim Sel^2 of NR_lib.full_Qsqrt2 == PARI's 2-Selmer rank, on 12 curves y^2 = x(x^2 + a x + b), a^2 - 4b = 2 w^2.
(D) the brute force tree_quartic_soluble against the local images of two_isogeny, every class at every bad
    place, on 10 small curves.
Deterministic (random.Random(14)).  Needs cypari2.
usage (from the repository root):  python3 -I experiments/research-pairing/nine_ratios_routes/NR_selftest.py
"""
import sys, pathlib, random, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cypari2
from NR_lib import *
print("Written by an AI model, not read by a person.")
pari = cypari2.Pari(); pari.allocatemem(10 ** 9, silent=True)
rng = random.Random(14); ok = True

def pari_sel(ai):
    E = pari.ellinit(ai); rk = pari.ellrank(E); T = 0; t = int(pari.elltors(E)[0])
    f = pari('x^3') + ai[1] * pari('x^2') + ai[3] * pari('x') + ai[4]
    T = {0: 0, 1: 1, 3: 2}[len(pari.nfroots(None, f))]          # dim of E(Q)[2] from the number of rational roots
    return int(rk[1]), int(rk[2]), T

na = nb = nc = nd = 0; bada = badb = badc = badd = 0
while na < 24:
    a = rng.randint(-40, 40); b = rng.randint(-60, 60)
    if b == 0 or a * a - 4 * b == 0: continue
    up, s, T = pari_sel([0, a, 0, b, 0]); own = two_isogeny(a, b)['bound']; na += 1
    if own < up: bada += 1
print('(A) 2-isogeny bound >= PARI upper bound: %d of %d curves' % (na - bada, na))
while nb < 16:
    e2 = rng.randint(-60, 60); e3 = rng.randint(-60, 60)
    if 0 in (e2, e3) or e2 == e3: continue
    up, s, T = pari_sel([0, -(e2 + e3), 0, e2 * e3, 0]); own = full_Q3(0, e2, e3)['dim']; nb += 1
    if own != T + up + s: badb += 1
print('(B) complete 2-descent over Q^3: dim Sel^2 equal to PARI (T + upper + s): %d of %d curves' % (nb - badb, nb))
while nc < 12:
    w = rng.randint(1, 12); a = 2 * rng.randint(-15, 15); b4 = a * a - 2 * w * w
    if b4 % 4 or b4 == 0: continue
    b = b4 // 4
    up, s, T = pari_sel([0, a, 0, b, 0]); own = full_Qsqrt2(0, a, b)['dim']; nc += 1
    if own != T + up + s: badc += 1
print('(C) complete 2-descent over Q x Q(sqrt 2): dim Sel^2 equal to PARI: %d of %d curves' % (nc - badc, nc))
for (a, b) in [(0, -25), (0, -1), (0, 1), (0, -36), (3, 5), (-5, 4), (7, -30), (11, 22), (0, -1681), (4, -77)]:
    r = two_isogeny(a, b)
    for idx, (aa, bb) in enumerate(((a, b), (-2 * a, a * a - 4 * b))):
        ps = [-1] + sorted(factor(bb))
        for c in itertools.product((0, 1), repeat=len(ps)):
            d = 1
            for ci, g in zip(c, ps):
                if ci: d *= g
            for p in [-1] + r['primes']:
                nd += 1
                if (qp_class(d, p) in r['images'][p][idx]) != tree_quartic_soluble(d, aa, bb // d, p): badd += 1
print('(D) brute force against local images: %d of %d (class, place) pairs agree' % (nd - badd, nd))
ok = not (bada or badb or badc or badd)
print('# matches' if ok else '# DIFFERS')

"""Written by an AI model, not read by a person.

check_K.py (reviewer g2check): G2-K and G2-6 recomputed with own code at many ratios of both types, r <= 300,
including extreme shapes.  For each curve:
  (a) numerator  B + U + 2 log c  <= 37 log k + 7.896 (sq), + 20.72 (tw);
  (b) hhat(G) >= log k - (2.640 + log(j)/4)/16 >= (31/32) log k - 0.295   (sq);  the same with 2 log k, 31/16 (tw);
  (c) K < 48 (sq), < 24 (tw);
  (d) 2 sigma' and 4 sigma' reduce to non-singular points at every bad prime of the reduced minimal model;
  (e) x'(4 sigma') in lowest terms has numerator >= k^16 (sq), k^32 (tw);
  (f) (CS1)+(CS2) on Q = 4 sigma':  h(x'(Q)) - 16 hhat(sigma') <= Binf  (and the same for Q = 2 sigma');
  (g) PARI's ellheight normalisation: 4^-n h(x(2^n P)) close to ellheight (first 6 curves only, n = 7).
Run from anywhere: python3 -I check_K.py   (needs cypari2).  Prints counts and extreme values; last line # matches / # DIFFERS.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log, gcd, isqrt
from fractions import Fraction as Fr
from check_common import *


def issq(n):
    return n >= 0 and isqrt(n) ** 2 == n


def ratio_list():
    L = set()
    for r in range(2, 41):                       # everything small
        for s in range(1, r):
            if is_pair(r, s): L.add((r, s))
    for r in range(41, 301):                     # extreme shapes
        for s in (1, 2, r - 1, r - 3):
            if is_pair(r, s): L.add((r, s))
    for r in (210, 240, 252, 270, 280, 288, 294, 297, 300, 256, 243, 289, 275):   # composite / prime-power r
        for s in range(1, r):
            if is_pair(r, s) and (s <= 12 or r - s <= 12 or s in (64, 81, 121, 125, 128, 169, 243)): L.add((r, s))
    # ratios where m or n is a square or twice a square, or r, s, r+s, r-s have large prime-power parts
    for r in range(2, 301):
        for s in range(1, r):
            if not is_pair(r, s): continue
            for typ in ('sq', 'tw'):
                m, n = mn(r, s, typ)
                if any(issq(abs(v)) or (v % 2 == 0 and issq(abs(v) // 2)) for v in (m, n)):
                    L.add((r, s))
    import random
    rnd = random.Random(17)
    while len(L) < 1500:
        r = rnd.randint(41, 300); s = rnd.randint(1, r - 1)
        if is_pair(r, s): L.add((r, s))
    return sorted(L)


def main():
    ok = True
    pairs = ratio_list()
    print('pairs:', len(pairs), ' (each: both types)')
    for typ, thr, cst, mult in (('sq', 48, 7.896, 1), ('tw', 24, 20.72, 2)):
        st = dict(n=0, Kmin=9e9, Kmax=0, slack_num=9e9, slack_h1=9e9, slack_h2=9e9, e0_fail=0, low_fail=0,
                  cs_max4=-9e9, cs_max2=-9e9, cs_fail=0, u2=0, norm=0.0)
        worstK = None
        for (r, s) in pairs:
            d = setup(r, s, typ)
            k, c = d['k'], d['c']
            B, U, j = silverman_BU(d['ainv'])
            E, Em, (Gm,), ch = minimal(d['ainv'], [d['Gp']])
            hh = float(pari.ellheight(E, pari(list(d['Gp']))))
            num = B + U + 2 * log(c)
            K = num / hh
            L = log(k)
            st['n'] += 1
            st['slack_num'] = min(st['slack_num'], 37 * L + cst - num)
            b1 = mult * L - (2.640 + biglog(j) / 4) / 16
            b2_ = (31 * mult / 32) * L - 0.295
            st['slack_h1'] = min(st['slack_h1'], hh - b1)
            st['slack_h2'] = min(st['slack_h2'], b1 - b2_)
            if K < st['Kmin']: st['Kmin'] = K
            if K > st['Kmax']: st['Kmax'] = K; worstK = (r, s)
            if not K < thr: ok = False; print('VIOLATION K', typ, r, s, K)
            if 37 * L + cst < num or hh < b1 or (b1 < b2_):
                ok = False; print('VIOLATION bound', typ, r, s, 37 * L + cst - num, hh - b1, b1 - b2_)
            u = int(ch[0]) if pari.type(ch[0]) == 't_INT' else None
            if abs(Fr(int(pari.numerator(ch[0])), int(pari.denominator(ch[0])))) not in (Fr(1), Fr(2), Fr(1, 2)):
                pass
            # (d), (e), (f)
            Q2 = pari.ellmul(Em, Gm, 2); Q4 = pari.ellmul(Em, Gm, 4)
            for p in bad_primes(Em):
                if not (in_E0(Em, Q2, p) and in_E0(Em, Q4, p)):
                    st['e0_fail'] += 1; ok = False; print('NOT IN E0', typ, r, s, p)
            x4 = to_fr(Q4[0]); x2 = to_fr(Q2[0])
            if abs(x4.numerator) < k ** (16 * mult): st['low_fail'] += 1; ok = False; print('NUMERATOR SMALL', typ, r, s)
            Bi = Binf(Em)
            d4 = naive_h(x4) - 16 * hh - Bi
            d2 = naive_h(x2) - 4 * hh - Bi
            st['cs_max4'] = max(st['cs_max4'], d4); st['cs_max2'] = max(st['cs_max2'], d2)
            if d4 > 0 or d2 > 0: st['cs_fail'] += 1; ok = False; print('CS VIOLATION', typ, r, s, d4, d2)
            if st['n'] <= 6:
                P = pari(list(d['Gp']))
                for _ in range(7): P = pari.ellmul(E, P, 2)
                st['norm'] = max(st['norm'], abs(naive_h(to_fr(P[0])) / 4 ** 7 - hh))
        print(typ, 'curves', st['n'], ' K in [%.3f, %.3f] (max at %s), threshold %d' % (st['Kmin'], st['Kmax'], worstK, thr))
        print('   least slack of the numerator bound: %.3f' % st['slack_num'])
        print('   least slack of hhat >= mult*log k - (2.640 + log(j)/4)/16: %.3f ; of the second inequality: %.4f'
              % (st['slack_h1'], st['slack_h2']))
        print('   2sigma\', 4sigma\' outside E0 at some bad prime: %d ; numerator of x\'(4sigma\') below k^%d: %d'
              % (st['e0_fail'], 16 * mult, st['low_fail']))
        print('   max of h(x\'(Q)) - hhat(Q) - Binf: Q = 4sigma\': %.3f ; Q = 2sigma\': %.3f ; violations %d'
              % (st['cs_max4'], st['cs_max2'], st['cs_fail']))
        print('   |4^-7 h(x(2^7 P)) - ellheight| on 6 curves: %.2e (bounded by (B+U)/4^7, about 0.01)' % st['norm'])
    print('# matches' if ok else '# DIFFERS')


main()

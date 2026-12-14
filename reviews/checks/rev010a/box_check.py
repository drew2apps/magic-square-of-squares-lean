# Written with Claude (an AI model). Reviewer A. Own re-run of the Lemma C box on a sample of index-1 classes:
# all Q = gamma P0 + T (gamma in Z[i] \ 0, N(gamma) hhat(P0) <= R_tested, T in E[2]) on E_{n0}: y^2 = x^3 - n0^2 x over
# Q(i); circle test N(X0(Q)) = (n0 s1/s2)^2; degenerate iff X0 s2/(n0 s1) = +-1.
import sys, json, math, random
import cypari2
pari = cypari2.Pari(); pari.allocatemem(800*10**6)
pari('K = nfinit(a^2+1); ii = Mod(a, a^2+1);')
rows = [json.loads(l) for l in open('../../../experiments/exceptional_locus/surface_w/degenerate_dm/allclass/box_known.jsonl') if '"tau"' in l]
rnd = random.Random(11)
sample = [o for o in rows if o['index_QI'] == 1 and o['n0'] < 10**9]
sample = sorted(sample, key=lambda o: o['n0'])[:3] + rnd.sample(sample, 9)
for o in sample:
    r, s = o['tau']; s1, s2 = r*r - s*s, 2*r*s; n0 = o['n0']; R = max(o['bounds'].values())
    try:
        pari(f'E = ellinit([0,0,0,-{n0}^2,0]); Rk = ellrank(E); P0 = ellsaturation(E, Rk[4], 200)[1]; h = ellheight(E, P0);')
    except Exception as e:
        print(o['tau'], o['d'], 'no generator found by ellrank (default effort)', flush=True); continue
    h = float(pari('h'))
    if abs(h - o['hhat_P0']) > 1e-6: print(o['tau'], o['d'], 'generator mismatch', h, o['hhat_P0']); continue
    pari(f'EK = ellinit([0,0,0,-{n0}^2,0], K); target = ({n0}*{s1}/{s2})^2;')
    pari('mi(P) = if(P == [0], P, [-P[1], ii*P[2]])')
    pari('''gm(g1, g2) = elladd(EK, ellmul(EK, P0, g1), ellmul(EK, mi(P0), g2))''')
    A = int(math.isqrt(int(R/h)) + 1)
    hits = []; ntest = 0
    for g1 in range(-A, A + 1):
        for g2 in range(-A, A + 1):
            if (g1, g2) == (0, 0) or (g1*g1 + g2*g2)*h > R: continue
            for T in ('[0]', '[0,0]', f'[{n0},0]', f'[-{n0},0]'):
                ntest += 1
                Q = pari(f'elladd(EK, gm({g1},{g2}), {T})')
                if str(Q) == '[0]': continue
                x = pari(f'{Q}[1]')
                if pari(f'norm({x}) == target'):
                    deg = bool(pari(f'{x}*{s2}/({n0}*{s1}) == 1 || {x}*{s2}/({n0}*{s1}) == -1'))
                    hits.append(((g1, g2), T, deg))
    nd = [x for x in hits if not x[2]]
    print(o['tau'], 'd', o['d'], 'n0', n0, 'R', round(R, 3), 'tested', ntest, '(theirs', o['n_tested'], ') circle hits', len(hits),
          '(theirs', len(o['circle_hits']), ') non-degenerate', len(nd), flush=True)

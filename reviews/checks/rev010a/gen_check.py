# Written with Claude (an AI model). Reviewer A. Sample re-check of push4_allclass generator / saturation data with my own
# PARI calls: rank [1,1] (ellrank), generator height after ellsaturation(200), BST/Chan index bound, and the (1+i)-index
# over Q(i) by MY criterion: P in (1+i)E(Q(i)) iff x(P) is a square in Q(i) (E: y^2 = x^3 - n0^2 x, P != O, (0,0)).
import sys, json, math, random
import cypari2
pari = cypari2.Pari(); pari.allocatemem(800*10**6); pari.set_real_precision(30)
pari('K = bnfinit(a^2+1)')
rows = [json.loads(l) for l in open('../../../experiments/exceptional_locus/surface_w/degenerate_dm/allclass/box_known.jsonl') if '"tau"' in l]
rnd = random.Random(3)
idx2 = [o for o in rows if o['index_QI'] != 1]
sample = sorted(rows, key=lambda o: o['n0'])[:6] + rnd.sample(rows, 6) + rnd.sample(idx2, min(4, len(idx2)))
def issq(xv):
    # x in Q(i)? here x rational or Gaussian: test square in Q(i)
    return int(pari(f'#nfroots(K, x^2 - ({xv}))')) > 0
for o in sample:
    n0 = o['n0']
    pari(f'E = ellinit([0,0,0,-{n0}^2,0]);')
    try:
        pari('alarm(60, R = ellrank(E));')
    except Exception as e:
        print(o['tau'], o['d'], n0, 'ellrank timeout/err', str(e)[:60], flush=True); continue
    rk = pari('[R[1], R[2]]')
    pts = pari('R[4]')
    if int(pari('#R[4]')) == 0:
        print(o['tau'], o['d'], n0, 'rank', rk, 'no point found', flush=True); continue
    pari('S = ellsaturation(E, R[4], 200); P0 = S[1]; h = ellheight(E, P0);')
    h = float(pari('h'))
    kb = h/(0.25*math.log(n0) - 0.5*math.log(2))
    T = ['[0]', '[0,0]', f'[{n0},0]', f'[-{n0},0]']
    div = []
    for t in T:
        Q = pari(f'elladd(E, P0, {t})')
        if str(Q) == '[0]': div.append(True); continue
        div.append(issq(str(pari(f'{Q}[1]'))))
    idx = 2 if any(div) else 1
    print(o['tau'], 'd', o['d'], 'n0', n0, 'rank', rk, 'hhat(P0) mine %.6f theirs %.6f' % (h, o['hhat_P0']),
          'k^2 <= %.2f' % kb, '(1+i)-index mine', idx, 'theirs', o['index_QI'], 'OK' if (abs(h - o['hhat_P0']) < 1e-6 and idx == o['index_QI']) else 'MISMATCH', flush=True)

# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# job1: per fibre (1) falsifier (i): index of G+ (resp. G-) in M4a^{ab}(Q) (resp. M4a^{-ab}(Q)) mod torsion where
# that twist has proved rank 1 (ellsaturation to 100); (2) K-saturation: is M(K) = Z G+ + Z G-' + M(K)_tors
# (2-divisibility of e1 G+ + e2 G-' + T, the only possible defect); (3) the exact box: R = m G+ + n G-' + T,
# |m|, |n| <= KB, T in M(K)_tors, mapped to the piece C_A: y^2 = g_A(X)/g_A(1); real-point test N(X) = 1, then the
# eight square conditions L_k(X)/L_k(1) in K^2 and X in K^2 (the degenerate class) and the pieces B, C (real points of Z).
# Usage: python3 -I job1.py SRC KB TLIM OUT   (SRC = r40 | rand | k1 | list:R+S,R+S | new41_60)
# Written with Claude (an AI model), agent B3BOX, 23 Dec 2026. Tier D.
import sys, json, time, signal, random
sys.path.insert(0, '.')
from b3lib import *
class TO(Exception): pass
def _h(a, b): raise TO()
signal.signal(signal.SIGALRM, _h)
def ranks_from(src):
    out = []
    if src == 'r40': fs = ['../parity/inputs/sel_r40.jsonl']
    elif src == 'rand': fs = ['../parity/inputs/sel_rand.jsonl']
    elif src == 'k1': fs = ['../parity/k1_quad.jsonl']
    else: fs = []
    for f in fs:
        for l in open(f):
            d = json.loads(l)
            if d.get('st') != 'ok': continue
            o = d['o']; out.append((d['r'], d['s'], (o['M4a+']['lo'], o['M4a+']['hi']), (o['M4a-']['lo'], o['M4a-']['hi'])))
    return out
def fibre(R, S, rp, rm, KB, do_rank=False):
    res = dict(r=R, s=S)
    setup(R, S)
    for n in 'ABCD': piece(n); assert iso_to_M(n), 'piece not K-isomorphic to M'
    gens()
    if do_rank:
        for tag, E in (('rp', 'MQ'), ('rm', 'MQm')):
            rk = gp(f'iferr(alarm(60, ellrank({E}, 1)), e, 0)')
            v = (int(rk[0]), int(rk[1])) if str(gp.type(rk)) == 't_VEC' else None
            if tag == 'rp': rp = v
            else: rm = v
    res['rank+'] = rp; res['rank-'] = rm
    # (1) index of G+- where rank is proved 1
    for tag, E, G, rk in (('+', 'MQ', 'Gpq', rp), ('-', 'MQm', 'Gmq', rm)):
        if rk is None or tuple(rk) != (1, 1): res['idx' + tag] = None; continue
        gp(f'SAT = iferr(alarm(120, ellsaturation({E}, [{G}], 100)), e, 0)')
        if gp('type(SAT) != "t_VEC"'): res['idx' + tag] = 'timeout'; continue
        res['idx' + tag] = round(float(gp(f'sqrt(ellheight({E}, {G})/ellheight({E}, SAT[1]))')), 6)
        res['hG' + tag] = round(float(gp(f'ellheight({E}, {G})')), 4)
    res['logN'] = round(float(gp('log(r^2+s^2)')), 4)
    # torsion over K, and P_M in terms of G+, G-', T
    res['torsK'] = torsK(); nT = int(gp('#TT'))
    # (2) K-saturation. P_M = toM_A(P_A) (degenerate image); H with 2H = P_M (if it exists) is the candidate extra generator.
    gp('PM = toM_A(P_A)')
    hasH = bool(gp('ellisdivisible(MK, lift(PM), 2, &Hh)'))
    res['P_half_in_K'] = hasH
    if hasH: gp('Hh = Hh*Mod(1, w^2+1)'); basis = ('Gp', 'Hh')
    else: basis = ('Gp', 'Gm')
    # express P_M and check that (G+, H) is 2-saturated in M(K) mod torsion
    defect = []
    for e1 in (0, 1):
        for e2 in (0, 1):
            for k in range(nT):
                if e1 == e2 == 0: continue
                Q = gp(f'elladd(MK, elladd(MK, ellmul(MK, lift({basis[0]}), {e1}), ellmul(MK, lift({basis[1]}), {e2})), lift(TT[{k+1}]))')
                if gp.ellisdivisible(gp('MK'), Q, 2): defect.append((e1, e2, k))
    res['Ksat_defect'] = defect
    if hasH:  # H + conj(H) - G+ and 2H - G+ - G-' are torsion (checks)
        res['Hchk'] = [int(gp('ellorder(MK, lift(ellsub(MKg, elladd(MKg, Hh, %s), Gp)))' % conjK('Hh'))),
                       int(gp('ellorder(MK, lift(ellsub(MKg, ellsub(MKg, ellmul(MKg, Hh, 2), Gp), Gm)))'))]
    # (3) the box in the coordinates psi_A = 2 R_A - P_M = alpha G+ + beta G-' (mod torsion):
    #     with basis (G+, H): R_A = a G+ + b H + T, alpha = 2a + b - 1, beta = b - 1; |alpha|, |beta| <= KB, alpha = beta mod 2
    #     (without H: R_A = a G+ + b G-' + T, |a|, |b| <= KB).
    real = []; ncase = 0
    if hasH:
        pairs = [((al - be) // 2, be + 1, al, be) for al in range(-KB, KB + 1) for be in range(-KB, KB + 1) if (al - be) % 2 == 0]
    else:
        pairs = [(a_, b_, None, None) for a_ in range(-KB, KB + 1) for b_ in range(-KB, KB + 1)]
    cacheA = {}; cacheB = {}
    for (a_, b_, al, be) in pairs:
        if a_ not in cacheA: cacheA[a_] = gp(f'ellmul(MKg, {basis[0]}, {a_})')
        if b_ not in cacheB: cacheB[b_] = gp(f'ellmul(MKg, {basis[1]}, {b_})')
        Bmn = gp.elladd(gp('MKg'), cacheA[a_], cacheB[b_])
        for k in range(nT):
            Rm = gp.elladd(gp('MKg'), Bmn, gp(f'TT[{k+1}]'))
            ncase += 1
            RA = gp('fromM_A')(Rm)
            X = gp('Xof_A')(RA)
            if str(gp.type(X)) == 't_INFINITY': continue
            X = X * gp('Mod(1, w^2+1)')
            if gp.norm(X) != 1: continue
            Xl = gp.lift(X)
            sq = {k2: issq(gp(f'Lv({k2}, {Xl})/Lv({k2}, 1)')) for k2 in range(1, 9)}
            sqX = issq(Xl)
            pieceB = issq(gp(f'prod(j=1,4, Lv({[1,2,7,8]}[j], {Xl})/Lv({[1,2,7,8]}[j], 1))'))
            pieceC = issq(gp(f'prod(j=1,4, Lv({[3,4,5,6]}[j], {Xl})/Lv({[3,4,5,6]}[j], 1))'))
            real.append(dict(a=a_, b=b_, al=al, be=be, T=k, X=str(Xl), deg=bool(sqX and all(sq.values())), B=pieceB, C=pieceC,
                             L=''.join('1' if sq[k2] else '0' for k2 in range(1, 9)), sqX=sqX))
    res['ncase'] = ncase; res['real'] = real
    res['nondeg'] = [x for x in real if x['X'] not in ('1', '-1')]
    return res
if __name__ == '__main__':
    src, KB, TLIM, OUT = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    t0 = time.time()
    if src.startswith('list:'):
        rows = [(int(a), int(b), None, None) for a, b in (x.split('+') for x in src[5:].split(','))]; do_rank = True
    elif src == 'new41_60':
        from math import gcd
        rows = [(R, S, None, None) for R in range(41, 61) for S in range(1, R) if gcd(R, S) == 1 and (R - S) % 2 == 1]
        do_rank = True
    else:
        rows = ranks_from(src); do_rank = False
    if len(sys.argv) > 5: random.seed(int(sys.argv[5])); random.shuffle(rows)
    done = set()
    try:
        for l in open(OUT): d = json.loads(l); done.add((d['r'], d['s']))
    except FileNotFoundError: pass
    with open(OUT, 'a') as fo:
        for (R, S, rp, rm) in rows:
            if time.time() - t0 > TLIM: break
            if (R, S) in done: continue
            t1 = time.time()
            try: res = fibre(R, S, rp, rm, KB, do_rank)
            except Exception as e: res = dict(r=R, s=S, err=str(e)[:200])
            res['t'] = round(time.time() - t1, 1)
            fo.write(json.dumps(res) + '\n'); fo.flush()

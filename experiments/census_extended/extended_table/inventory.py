#!/usr/bin/env python3
"""Written by an AI model (x9k, run 18), not read by a person.

Inventory of the curves that the extended census tables rest on: for every row of
  experiments/census_extended/census_3000_11000/table/CENSUS_TABLE_1000_11000.tsv (1000 < m <= 11000) and
  experiments/census_extended/stress_test_and_degenerate_types/g3/CENSUS_TABLE_G3.tsv (degenerate types, 11000 < m <= 14000)
the curve(s) of its closing step and the claim made about each (rank 0; rank 1 with a generator; the route's E1),
rebuilt from (m, n) with the programs that made the records (sd_pari.family / weierstrass / rational_class,
global.py's curves and torsion_w model, dm_pari.all_curves, route_pari's E1 and G).  PARI is used only to rebuild
(the class d, the generator of a rank-1 curve), never for a rank.

output: curves.jsonl, one line per distinct (run pair, curve, twist): id, pair, curve, ainv (integers), claim,
rows (the table rows that use it), range ('le9000', '9000_11000', 'g3').  The ids, the 61 retired entries and the
generators found by fixgen.py come from curves_v1.jsonl (the first inventory, kept); the Demjanenko-Manin generators
are pinned by gens_pinned.json (PARI's ellrank is randomised); with both files present a run without the cache
reproduces curves.jsonl byte for byte (checked in run 18).
usage: MSS_REPO=<repository root> python3 -B inventory.py   (needs cypari2; about 2 min without inventory_cache.json)
"""
import os, sys, json, re, glob
from fractions import Fraction as Fr
from math import gcd, isqrt
R = os.environ.get('MSS_REPO', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
EXP = R + '/experiments'
sys.path.insert(0, EXP + '/census_extended/census_3000_11000')
sys.path.insert(0, EXP + '/census_extended/census_3000_11000/table')
import sd_pari as sd                      # family, weierstrass, rational_class (PARI only for the class d)
pari = sd.pari
import census_table as ct
sys.path.insert(0, EXP + '/census_extended/census_1000_3000')
import importlib.util
spec = importlib.util.spec_from_file_location('dm_pari', EXP + '/census_extended/census_1000_3000/dm_pari.py')
dmp = importlib.util.module_from_spec(spec); spec.loader.exec_module(dmp)

# global.py's curves(), from its source (as h18's closing_curves_192.py does)
import ast, math
def _global():
    tree = ast.parse(open(R + '/scripts/census/g1_full/global.py').read()); ns = {'Fr': Fr, 'math': math, 'json': json, 'sys': sys}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in ('pmul', 'issq_int', 'issq', 'sqrt_fr', 'curves'):
            exec(compile(ast.Module([node], []), 'global.py', 'exec'), ns)
    return ns
G = _global()
def global_model(m, n, name):
    P = G['curves'](m, n)[name]
    c = [P[4], P[3], P[2], P[1]] if len(P) == 5 else P
    if len(P) == 5: assert P[0] == 0
    c0, c1, c2, c3 = c
    return [0, c2, 0, c1 * c3, c0 * c3 * c3]

def partner(m, n):
    a, b = m + n, abs(m - n); g = gcd(a, b); a //= g; b //= g
    return (max(a, b), min(a, b))

def integral(ain):
    """[0, B, 0, C, D] rational -> integral model [0, u^2 B, 0, u^4 C, u^6 D], u the least integer that clears them"""
    ain = [Fr(x) for x in ain]; assert ain[0] == 0 and ain[2] == 0
    u = 1
    for k, e in ((1, 2), (3, 4), (4, 6)):
        q = ain[k].denominator
        # least u with q | u^e: product of p^ceil(v/e)
        f = pari.factor(q) if q > 1 else None
        if f is not None:
            for p, v in zip(f[0], f[1]):
                p, v = int(p), int(v); need = -(-v // e)
                vu = 0; uu = u
                while uu % p == 0: uu //= p; vu += 1
                if vu < need: u *= p ** (need - vu)
    out = [0, ain[1] * u ** 2, 0, ain[3] * u ** 4, ain[4] * u ** 6]
    assert all(x.denominator == 1 for x in out)
    return [int(x) for x in out]

D_CACHE = {}
def sd_curve(m, n, name, sign):
    """the second-descent curve of class `name` at (m, n), twist sign*d (sd_pari.try_curve)"""
    fam = sd.family(m, n); Q, r = fam[name]
    key = (m, n, name)
    if key not in D_CACHE:
        Ssq = isqrt(m * m + n * n) ** 2 == m * m + n * n
        vals = (pari.subst(Q, 's', -sd.I), pari.subst(Q, 's', sd.I)) if Ssq else (pari.subst(Q, 's', 0), pari.pollead(Q))
        cls = [sd.rational_class(v, m, n) for v in vals]
        assert cls[0] is not None and cls[0] == cls[1], (m, n, name, cls)
        D_CACHE[key] = cls[0]
    d = D_CACHE[key]
    ain, A = sd.weierstrass(sign * d * Q, r)
    return d, ain

CLAIMS = {}
def add(pair, curve, ainv, claim, row, rng, **extra):
    k = (tuple(pair), curve)
    c = CLAIMS.get(k)
    if c is None:
        c = dict(pair=list(pair), curve=curve, ainv=ainv, claim=claim, rows=[], range=rng, **extra); CLAIMS[k] = c
    else:
        assert c['ainv'] == ainv and c['claim'] == claim, (k, c['claim'], claim)
        if rng == 'le9000': c['range'] = 'le9000'
        elif rng == '9000_11000' and c['range'] == 'g3': c['range'] = rng
    if list(row) not in c['rows']: c['rows'].append(list(row))

def sd_claim(rec, row, rng):
    """rec: a second-descent record with status 'closed' (sd_pari / wide.py format)"""
    m, n = rec['pair']; name = rec['by']; rb = rec['rank_bounds']
    sign = 1 if rb[0] == 0 else -1
    assert rb[0 if sign == 1 else 1] == 0
    d, ain = sd_curve(m, n, name, sign)
    add((m, n), 'sd:%s:%+d' % (name, sign * d), integral(ain), 'rank0', row, rng, pari_bound=0, d=sign * d,
        src='second descent (PARI ellrank effort 1, least upper bound over the isogeny class)')

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inventory_cache.json')
def main():
    if os.path.exists(CACHE):
        cc = json.load(open(CACHE))
        for k, v in cc['d'].items(): D_CACHE[tuple(json.loads(k))] = v
        for k, v in cc['dm'].items(): DMC[tuple(json.loads(k))] = tuple(v)
    try:
        main2()
    finally:
        json.dump({'d': {json.dumps(list(k)): v for k, v in D_CACHE.items()}, 'dm': {json.dumps(list(k)): list(v) for k, v in DMC.items()}}, open(CACHE, 'w'))
def main2():
    D = ct.load()
    rows = ct.build(D)
    special_route = {}
    for k, (det, lab) in ct.SPECIAL.items():
        mt = re.search(r'd = (-?\d+)', det)
        if mt: special_route[k] = int(mt.group(1))
    # route d's from the write-ups (CENSUS5000/7000/9000.md, SPECIAL) and the route logs
    ROUTE_D = {(3321, 2440): 10150882, (5073, 2336): 40556866, (6588, 805): -85507438, (7811, 3060): 103296242,
               (8364, 4123): -105914734, (8687, 4416): 111925826, (3540, 2581): -11740078, (4440, 2231): -13342,
               (6480, 4961): 709342, (8249, 3720): -108415202, (10512, 145): 220962238,
               (1064, 423): 1906334, (2331, 1300): 7487122, (2405, 1428): -7489682, (12416, 5313): 251858174}
    for f in ('route_wide.txt', 'route_twist.txt'):
        for l in open(R + '/scripts/census/second_descent/' + f):
            mt = re.match(r'\((\d+),(\d+)\), d = (-?\d+): generator: True', l)
            if mt and 'leaves 1 pair' in l:
                kq = (int(mt.group(1)), int(mt.group(2))); assert ROUTE_D.get(kq, int(mt.group(3))) == int(mt.group(3)); ROUTE_D[kq] = int(mt.group(3))
    for (m, n), t, step, det, lab in rows:
        rng = 'le9000' if m <= 9000 else '9000_11000'
        k = (m, n); p = partner(m, n)
        if step == 'class': continue
        if step == 'second descent':
            for kk in (k, p):
                r = D['sd'].get(kk)
                if r and r[0]['status'] == 'closed' and (det.startswith('closed by') if kk == k else det.startswith('partner')):
                    sd_claim(r[0], k, rng); break
            else:
                r = D['sd'][k][0]; assert r['status'] == 'closed by partner', (k, det)
                sd_claim(r['partner'], k, rng)
        elif step == 'L-value':
            kk = k if k in D['lv'] else p
            rec = D['lv'][kk]
            for c in rec['closing']:
                d, ain = sd_curve(kk[0], kk[1], c['curve'], c['twist'])
                add(kk, 'lv:%s:%+d' % (c['curve'], c['twist'] * d), integral(ain), 'rank0', k, rng, pari_bound=c['pari_bound'],
                    d=c['twist'] * d, src='repository L-value (numerical, tail bound); PARI bound %d' % c['pari_bound'])
        elif step == 'rank 0':
            kk = k if k in D['r0'] else p
            name = D['r0'][kk]
            add(kk, 'r0:' + name, global_model(kk[0], kk[1], name), 'rank0', k, rng, pari_bound=0,
                src='global.py (PARI ellrank, isogeny class when [0,2])')
        elif step == 'Demjanenko-Manin':
            mt = re.match(r'(\S+) of \((\d+), (\d+)\)', det); name, pm, pn = mt.group(1), int(mt.group(2)), int(mt.group(3))
            dm_claim(pm, pn, name, k, rng)
        elif step in ('special', 'repository route'):
            if lab in (ct.L_ROUTE, ct.L_COND, ct.L_RROUTE):
                kk = k if k in ROUTE_D else p if p in ROUTE_D else None
                if kk is None:
                    for q in ((2331, 1300), (2405, 1428), (1064, 423)):
                        if partner(*q) == k: kk = q
                if kk is None and k == (10871, 4751): kk = (7811, 3060)
                assert kk is not None, (k, det)
                route_claim(kk, ROUTE_D[kk], k, rng, cond=(lab == ct.L_COND))
            elif lab == ct.L_COND_DM:
                dm_claim(12007, 1799, 'D1', k, rng, assume=True)
            elif lab == ct.L_NUM:
                add((6557, 324), 'r0:w*f0*f8', global_model(6557, 324, 'w*f0*f8'), 'rank0', k, rng, pari_bound=2,
                    src='numerical L(E,1) (hard7k); PARI bounds [0,2] over the isogeny class')
                add((6881, 6233), 'r0:w*K', global_model(6881, 6233, 'w*K'), 'rank0', k, rng, pari_bound=2,
                    src='numerical L(E,1) (hard7k); PARI bounds [0,2] over the isogeny class')
            elif lab == ct.L_OPEN:
                pass
            else:
                raise ValueError((k, lab))
        else:
            raise ValueError((k, step))
    # G3
    g3 = R + '/experiments/census_extended/stress_test_and_degenerate_types/g3'
    sys.path.insert(0, g3)
    spec = importlib.util.spec_from_file_location('g3_table', g3 + '/g3_table.py')
    g3t = importlib.util.module_from_spec(spec); spec.loader.exec_module(g3t)
    sdr, r0, dm, rt, f0 = g3t.records()
    blocks, g3rows = g3t.table()
    for m, n, t, step, det, lab in g3rows:
        k = (m, n); p = g3t.partner(m, n); rng = 'g3'
        if '1000 < m <= 11000 table' in det:
            for c in CLAIMS.values():
                if list(p) in c['rows'] and list(k) not in c['rows']: c['rows'].append(list(k))
            continue
        if step == 'second descent':
            kk = k if not det.startswith('partner') else p
            sd_claim(sdr[kk], k, rng)
        elif step == 'rank 0':
            kk = k if not det.startswith('partner') else p
            add(kk, 'r0:' + r0[kk], global_model(kk[0], kk[1], r0[kk]), 'rank0', k, rng, pari_bound=0, src='global.py')
        elif step == 'Demjanenko-Manin':
            kk = k if not det.startswith('partner') else p
            dm_claim(kk[0], kk[1], dm[kk], k, rng)
        elif step == 'special':
            kk = k if not det.startswith('partner') else p
            route_claim(kk, ROUTE_D[kk], k, rng, cond=False)
        elif step == 'open':
            pass
        else:
            # closed through the 1000-11000 table's row of the partner: the claims are those of that row (already in)
            assert det.startswith('partner') and '1000 < m <= 11000 table' in det, (k, step, det)
            q = p
            for c in CLAIMS.values():
                if list(q) in c['rows'] and list(k) not in c['rows']: c['rows'].append(list(k))
            if lab == ct.L_COND_DM or lab == ct.L_COND:
                pass
    out = sorted(CLAIMS.values(), key=lambda c: ({'le9000': 0, 'g3': 1, '9000_11000': 2}[c['range']], c['pair'], c['curve']))
    here = os.path.dirname(os.path.abspath(__file__))
    old = {}
    if os.path.exists(os.path.join(here, 'curves_v1.jsonl')):
        for l in open(os.path.join(here, 'curves_v1.jsonl')):
            c = json.loads(l); old[(tuple(c['pair']), c['curve'])] = c
    nxt = max([c['id'] for c in old.values()] + [-1]) + 1
    used = set()
    for c in out:
        k = (tuple(c['pair']), c['curve'])
        if k in old and old[k]['ainv'] == c['ainv']:
            c['id'] = old[k]['id']
            for f in ('gen', 'hG', 'gen_note'):
                if f in old[k]: c[f] = old[k][f]
        else:
            c['id'] = nxt; nxt += 1
        used.add(c['id'])
    retired = [dict(o, rows=[], retired='run 18 inventory error: built the curve of the partner of its pair for a DM record named *-partner; not used by any row') for o in old.values() if o['id'] not in used]
    with open(os.path.join(here, 'curves.jsonl'), 'w') as f:
        for c in sorted(out + retired, key=lambda c: c['id']):
            f.write(json.dumps(c) + '\n')
    print('retired', len(retired), 'new', sum(1 for c in out if c['id'] >= max([o['id'] for o in old.values()] + [-1]) + 1))
    from collections import Counter
    print(len(out), Counter((c['range'], c['claim']) for c in out))

DMC = {}
_PINF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gens_pinned.json')
PIN = json.load(open(_PINF)) if os.path.exists(_PINF) else {}
def dm_claim(pm, pn, name, row, rng, assume=False):
    # the record's pair is the pair of the curve itself; '-partner' only says that it was run as a partner
    # (run 18 fix: the first inventory swapped to the partner here and built the curve of the wrong pair)
    base = name.replace('-partner', '')
    key = (pm, pn, base)
    pk = '%d,%d,dm:%s' % (pm, pn, base)
    if key not in DMC and pk in PIN:
        # the generator committed in curves.jsonl (gens_pinned.json; PARI's ellrank is randomised), checked on the curve
        ainv = [int(x) for x in {c[4]: c for c in dmp.all_curves(pm, pn)}[base][0]]
        x, y, h = PIN[pk]; X, Y = Fr(x), Fr(y)
        assert Y * Y == X ** 3 + ainv[1] * X * X + ainv[3] * X + ainv[4], pk
        DMC[key] = (ainv, [x, y], h)
    if key not in DMC:
        cs = {c[4]: c for c in dmp.all_curves(pm, pn)}
        ainv = [int(x) for x in cs[base][0]]
        E = pari.ellinit(ainv)
        pts = pari.ellrank(E, 2)[3]
        if len(pts) != 1: pts = pari.ellrank(E, 4)[3]
        if len(pts) != 1: pts = pari.ellrank(E, 6)[3]
        Gp = pari.ellsaturation(E, pts, 1000)[0] if len(pts) == 1 else None
        g = [str(Gp[0]), str(Gp[1])] if Gp is not None else None
        hG = float(pari.ellheight(E, Gp)) if Gp is not None else None
        DMC[key] = (ainv, g, hG)
    ainv, g, hG = DMC[key]
    add((pm, pn), 'dm:' + base, ainv, 'rank1gen', row, rng, gen=g, hG=hG, assume_rank1=assume,
        src='dm_pari.py: PARI rank [1,1] over the isogeny class, generator saturated at primes <= 1000' if not assume else
        'dm_assume1.py: rank 1 ASSUMED (PARI [1,3]), generator from PARI')

def route_claim(kk, d, row, rng, cond):
    m, n = kk
    fam = sd.family(m, n); Q1, r1 = fam['+13']
    ain1, A1 = sd.weierstrass(d * Q1, r1)
    # G = P + conj(P) at t = 1 (s = -i), as route_pari.Setup
    I = sd.I; X = sd.X
    val = pari.lift(d * pari.subst(Q1, 's', -I)); rts = pari.nfroots(sd.nf, X ** 2 - val); assert len(rts) > 0
    rr = pari(r1.numerator) / r1.denominator; Ap = pari(A1.numerator) / A1.denominator
    w = 1 / (-I - rr); Pd = [pari.lift(Ap * w), pari.lift(Ap * rts[0] * w * w)]
    cPd = [pari.subst(c, 'y', -pari('y')) for c in Pd]
    E1K = pari.ellinit([pari(Fr(x).numerator) / Fr(x).denominator for x in ain1], sd.nf)
    Gk = pari.elladd(E1K, Pd, cPd); g = [pari.simplify(pari.lift(c)) for c in Gk]
    Gq = [Fr(int(pari.numerator(c)), int(pari.denominator(c))) for c in g]
    # integral model and the point on it
    ainv = integral(ain1)
    u2 = Fr(ainv[1]) / Fr(ain1[1]) if ain1[1] else None
    # u from a2 if possible, else from a4
    import math as _m
    if u2 is None: u4 = Fr(ainv[3]) / Fr(ain1[3]); u2 = Fr(_m.isqrt(u4.numerator), _m.isqrt(u4.denominator))
    uu = Fr(_m.isqrt(u2.numerator), _m.isqrt(u2.denominator)); assert uu * uu == u2
    Gi = [Gq[0] * u2, Gq[1] * u2 * uu]
    a2, a4, a6 = ainv[1], ainv[3], ainv[4]
    assert Gi[1] ** 2 == Gi[0] ** 3 + a2 * Gi[0] ** 2 + a4 * Gi[0] + a6
    E = pari.ellinit(ainv)
    hG = float(pari.ellheight(E, [pari(Gi[0].numerator) / Gi[0].denominator, pari(Gi[1].numerator) / Gi[1].denominator]))
    add(kk, 'route:E1:%+d' % d, ainv, 'rank1gen', row, rng, gen=[str(Gi[0]), str(Gi[1])], hG=hG, d=d,
        assume_rank1=cond, src='route_pari.py E1 (rank 1 by PARI over the isogeny class%s), G saturated at primes <= 2000' %
        ('; ASSUMED: PARI bounds [1,3]' if cond else ''))

if __name__ == '__main__':
    main()

"""Written by an AI model (g1e), not read by a person.

line_cert.py -- characteristic-0 certificate (P3) for ONE rational line L: y = c1*x + c0 (c1, c0 integers).

Certified statement (Lemma LC of G1E.md): every point (x0, u0), x0 in Qbar, u0 in P^1(Qbar), of the rank locus
    Z = { rank (N; a; b) <= 2 }   (9 exact (+,+) tensors of new24_exact.json, a = N_x + u N_y, b = N_u)
over the affine part of L has x0 equal to one of the 12 affine special points of L (L meets the 9 cell lines,
alpha = 0, alpha = beta, alpha = -beta there; the 13th special point, on beta = 0, is at infinity).

Method (every step exact over Z except (4), which only gives an UPPER bound and so needs no lifting):
 (1) exact minors M_j = det((N; a; b) . C_j), j = 0, 1, 2, C_j fixed integer 9x3 matrices (seeded); formal
     degrees 233 in x, 71 in u.  R_0j = Res_u^(71,71)(M_0, M_j) in Z[x]; R_0j^h its homogenisation of degree 33086.
     Every point of Z over the affine part of L is a common zero of M_0, M_1, M_2 (u = infinity through the formal
     degree, G1Z-1), so its x0 is a root of R_01 and R_02.
 (2) exact LOWER bounds for ord_s R_0j at each special point s (incl. infinity):
        ord_s R_0j = 71 (c_0 + c_j) + sum_{P over s} I_P(Mhat_0, Mhat_j)          (resultant = sum of local lengths)
        I_P(Mhat_0, Mhat_j) >= e(J_P)  (J_P the monomial ideal of supp Mhat_0 u supp Mhat_j in local coordinates
                                         at P; e = 2 * covolume of its Newton polygon; Lech / Rees)
     c_j = the exact power of (x - s) dividing M_j; supports computed exactly over Z.
 (3) G := gcd over Q of R_01^h, R_02^h  has  deg G >= sum_s min(lambda_01(s), lambda_02(s)).
 (4) modulo p: deg G <= D_p := deg gcd(R_01^h mod p, R_02^h mod p)  (G primitive divides R_0j^h in Z[x, z];
     R_0j^h mod p != 0, so G mod p is a non-zero form of the same degree dividing both).
 (5) If sum_s min(lambda_01, lambda_02) == D_p, then G = const * prod_s (x - s z)^(...) exactly: R_01 and R_02
     have no common root off the special points, hence the statement.  Verdict CERTIFIED; otherwise FAIL.

usage:  python3 line_cert.py C1 C0 [--p P] [--seed S] [--which pp] [--drop NAME ...] [--perturb]
                                   [--force] [--json FILE]
  --drop NAME  treat special point NAME as non-special (control: the certificate must FAIL and the mod-p gcd
               must show a root there).
  --perturb    add 1 to one coefficient of one tensor (control: must FAIL).
  --force      skip the general-position check (control lines: cell lines, lines through triple points).
"""
import argparse
import hashlib
import json
import os
import random
import sys
import time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g1e_lib as L  # noqa: E402
import flint  # noqa: E402

P_DEFAULT = 67108763
SEED_DEFAULT = 20261202
DTOT = 2 * L.DEGU * L.DEGX          # 33086, formal degree of R_0j


def make_Cs(nt, seed):
    rnd = random.Random(seed)
    return [[[rnd.randrange(-9, 10) for _ in range(3)] for _ in range(nt)] for _ in range(3)]


def special_layout(c1, c0):
    """[(name, point, [centres])]: the 12 affine special points with the centres (fibre points) at which a lower
    bound is taken, and the point at infinity."""
    sp = L.special_points(c1, c0)
    out = []
    for nm, s in sp.items():
        if nm.startswith('x='):
            cs = [('uinf',)]                                      # direction of the cell line x = c
        elif nm.startswith('y='):
            cs = [('u', F(0))]                                    # direction of y = c
        elif nm == 'x+y=0':
            cs = [('u', F(-1)), ('u', F(1))]                      # cell direction; K of sigma*nu (centre dir (1,1))
        elif nm.startswith('x+y='):
            cs = [('u', F(-1))]
        elif nm == 'alpha=0':
            cs = [('u', F(1)), ('u', F(-1))]                      # tangent lift (base locus); K_sigma
        else:
            xs = s
            ys = c1 * s + c0
            cen = (F(1), F(-1)) if nm == 'alpha=beta' else (F(-1), F(1))   # centre of tau resp. tau'
            if cen[0] == xs:
                cs = [('u', F(1)), ('uinf',)]
            else:
                k = (cen[1] - ys) / (cen[0] - xs)
                cs = [('u', F(1)), ('u', k)]                      # tangent lift of alpha = +-beta; K_tau, K_tau'
        out.append((nm, ('aff', s), cs))
    out.append(('inf', ('inf',), [('curve', c1, c0)]))           # tau = u - c1 - c0*xi (directions through (0,0))
    return out


def general_position(c1, c0):
    problems = []
    if c1 in (0, 1, -1):
        problems.append('slope %d is the slope of special lines' % c1)
    sp = L.special_points(c1, c0)
    if len(sp) != 12:
        problems.append('L is parallel to (or is) a special line')
    vals = list(sp.values())
    if len(set(vals)) != len(vals):
        problems.append('two special points coincide (L passes through a point of two special lines)')
    for nm, pt, cs in special_layout(c1, c0):
        keys = [c[1] if c[0] == 'u' else c[0] for c in cs]
        if len(set(keys)) != len(keys):
            problems.append('centres coincide at %s' % nm)
    return problems


def exact_bounds(Ms, layout, drop=()):
    """Exact lower bounds lambda_0j(s) for j = 1, 2 (dict name -> (l01, l02, detail))."""
    mis = [L.ucoeff_polys(M) for M in Ms]
    res = {}
    for nm, pt, centres in layout:
        if nm in drop:
            res[nm] = (0, 0, 'dropped')
            continue
        qxs = [L.shift_x(mi, pt) for mi in mis]
        conts = []
        for qx in qxs:
            c = min((a for row in qx for a, v in enumerate(row) if v), default=None)
            conts.append(c)
        sups = []
        for j in range(3):
            sj = []
            for ce in centres:
                if ce[0] == 'curve':
                    S = L.local_support(Ms[j], pt, ce)
                else:
                    S = L.support_at(qxs[j], ce)
                sj.append({(a - conts[j], b) for a, b in S})
            sups.append(sj)
        det = {'content': conts, 'centres': []}
        lam = []
        for j in (1, 2):
            tot = L.DEGU * (conts[0] + conts[j])
            for ci, ce in enumerate(centres):
                e, chain = L.newton_e(sups[0][ci] | sups[j][ci])
                tot += int(e or 0)
                if j == 1:
                    det['centres'].append({'centre': str(ce if ce[0] != 'u' else ('u', str(ce[1]))),
                                           'e01': e, 'chain01': chain})
                else:
                    det['centres'][ci]['e02'] = e
            lam.append(tot)
        res[nm] = (lam[0], lam[1], det)
    return res


def modp_part(Ms, p, layout):
    t0 = time.time()
    R = L.resultants_modp(Ms, p)
    r01, r02 = R[(0, 1)], R[(0, 2)]
    out = {'deg_R01': r01.degree(), 'deg_R02': r02.degree(), 'time_resultants': round(time.time() - t0, 1)}
    if r01.is_zero() or r02.is_zero():
        out['D_p'] = None
        return out
    g = r01.gcd(r02)
    out['deg_gcd_affine'] = g.degree()
    out['ord_inf'] = min(DTOT - r01.degree(), DTOT - r02.degree())
    out['D_p'] = g.degree() + out['ord_inf']
    # orders of the mod-p gcd at the special points (reporting only) and the non-special remainder
    rest = g
    ords = {}
    for nm, pt, cs in layout:
        if pt[0] != 'aff':
            continue
        s = pt[1]
        if s.denominator % p == 0:
            ords[nm] = 'denominator divisible by p'
            continue
        sm = s.numerator % p * pow(s.denominator, -1, p) % p
        lin = flint.nmod_poly([(-sm) % p, 1], p)
        k = 0
        while not rest.is_zero() and rest.degree() > 0 and int(rest(sm)) == 0:
            rest = rest // lin
            k += 1
        ords[nm] = k
    out['ord_gcd_modp'] = ords
    out['nonspecial_degree_modp'] = rest.degree()
    if rest.degree() > 0:
        c, fac = rest.factor()
        out['nonspecial_factors_modp'] = sorted([(h.degree(), m) for h, m in fac])
        out['nonspecial_roots_modp'] = sorted(int(r) for r, m in rest.roots())[:20]
    return out


def certify_rows(rows_raw, c1, c0, p, Cs, drop=(), force=False):
    """rows_raw = (N, a, b) as returned by g1e_lib.rows_on_line."""
    t0 = time.time()
    out = {'line': [c1, c0], 'p': p}
    gp = general_position(c1, c0)
    out['general_position_problems'] = gp
    if gp and not force:
        out['verdict'] = 'NOT RUN (not in general position)'
        return out
    rows = [[L.to_mpoly(d) for d in R] for R in rows_raw]
    Ms = L.minors_combos(rows, Cs)
    out['minor_degrees'] = [list(M.degrees()) if not M.is_zero() else None for M in Ms]
    if any(M.is_zero() for M in Ms):
        out['verdict'] = 'FAIL (a minor combination vanishes identically on the slice: Z contains the slice)'
        out['time_total'] = round(time.time() - t0, 1)
        return out
    for M in Ms:
        dx, du = M.degrees()
        assert dx <= L.DEGX and du <= L.DEGU, (dx, du)
    layout = special_layout(c1, c0)
    t1 = time.time()
    bounds = exact_bounds(Ms, layout, drop)
    out['time_exact'] = round(time.time() - t1, 1)
    out['lower_bounds'] = {nm: [int(b[0]), int(b[1])] for nm, b in bounds.items()}
    out['bound_details'] = {nm: b[2] for nm, b in bounds.items()}
    # distinct points only (in general position every special point is distinct; for forced runs coinciding
    # special points are merged and the best single bound is used, which is still a valid lower bound)
    pos = {nm: (pt[1] if pt[0] == 'aff' else 'inf') for nm, pt, cs in layout}
    best = {}
    for nm, b in bounds.items():
        best[pos[nm]] = max(best.get(pos[nm], 0), min(b[0], b[1]))
    lam = int(sum(best.values()))
    out['sum_lower_bounds'] = lam
    mp = modp_part(Ms, p, layout)
    out['modp'] = mp
    if mp.get('D_p') is None:
        out['verdict'] = 'FAIL (a resultant vanishes identically mod p)'
    elif lam == mp['D_p']:
        out['verdict'] = 'CERTIFIED'
    elif lam > mp['D_p']:
        out['verdict'] = 'ERROR (lower bound exceeds the mod-p upper bound: a bug)'
    else:
        out['verdict'] = 'FAIL (lower bounds %d < mod-p gcd degree %d)' % (lam, mp['D_p'])
    out['time_total'] = round(time.time() - t0, 1)
    return out


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        h.update(fh.read())
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('c1', type=int)
    ap.add_argument('c0', type=int)
    ap.add_argument('--p', type=int, default=P_DEFAULT)
    ap.add_argument('--seed', type=int, default=SEED_DEFAULT)
    ap.add_argument('--which', default='pp')
    ap.add_argument('--drop', nargs='*', default=[])
    ap.add_argument('--perturb', action='store_true')
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--json', default=None)
    args = ap.parse_args()
    T = L.Tensors(args.which)
    if args.perturb:
        key = sorted(T.Q[1][12])[0]
        T.Q[1][12][key] += 1
    rows = L.rows_on_line(T, args.c1, args.c0)
    Cs = make_Cs(T.nt, args.seed)
    out = certify_rows(rows, args.c1, args.c0, args.p, Cs, drop=set(args.drop), force=args.force)
    out['tensors'] = T.names
    out['seed'] = args.seed
    out['perturbed'] = args.perturb
    out['dropped'] = args.drop
    out['sha256_tensors'] = sha256(L.TENSORS)
    out['sha256_line_cert'] = sha256(os.path.abspath(__file__))
    out['sha256_g1e_lib'] = sha256(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g1e_lib.py'))
    print('line y = %d x + %d, p = %d, tensors %s%s%s' % (args.c1, args.c0, args.p, args.which,
          ', PERTURBED' if args.perturb else '', (', dropped ' + ','.join(args.drop)) if args.drop else ''))
    if 'lower_bounds' in out:
        for nm, (l1, l2) in out['lower_bounds'].items():
            o = out['modp'].get('ord_gcd_modp', {}).get(nm, out['modp'].get('ord_inf') if nm == 'inf' else None)
            print('  %-12s exact lower bounds (R01, R02): %6d %6d   mod-p gcd order: %s' % (nm, l1, l2, o))
        print('  sum of lower bounds %d; mod-p homogeneous gcd degree D_p = %s; non-special part of the mod-p gcd: '
              'degree %s %s' % (out['sum_lower_bounds'], out['modp'].get('D_p'),
                                out['modp'].get('nonspecial_degree_modp'),
                                out['modp'].get('nonspecial_factors_modp', '')))
        print('  times: exact %s s, mod-p resultants %s s, total %s s' % (out['time_exact'],
              out['modp'].get('time_resultants'), out['time_total']))
    if out['general_position_problems']:
        print('  general position problems: %s' % out['general_position_problems'])
    print('VERDICT: %s' % out['verdict'])
    if args.json:
        with open(args.json, 'w') as fh:
            json.dump({'note': 'Written by an AI model (g1e), not read by a person.', **out}, fh, indent=1,
                      default=str)


if __name__ == '__main__':
    main()

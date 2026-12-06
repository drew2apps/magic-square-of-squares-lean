"""Written by an AI model (g1e), not read by a person.

generic_cert.py -- route (a): the rank locus over the GENERIC line of the pencil through O = (2, 5),
L_c : y = c (x - 2) + 5, over the field K = Q(c).  No degree bound for the curves is used.

Claim (Lemma GL of G1E.md).  Let R_0j^h(x, z; c) in Z[c][x, z] (j = 1, 2) be the homogenised resultants of the
three fixed integer combinations M_0, M_1, M_2 of the 3x3 minors of (N; a; b) restricted to L_c (same C_j as
line_cert.py), and G their gcd over K.  Then G = const * prod_s (x - s(c) z)^(mu_s) * z^(mu_inf) with s(c) the
12 affine special points of L_c.  Consequently Z over L_c (c generic) lies over the special points, and an
irreducible plane curve whose tangent lift lies in Z is one of the 13 special lines.

Proof by computation, in three exact steps:
 (A) UPPER bound: deg G <= D_p for any specialisation c -> c* and reduction mod p with R_0j^h(c*) != 0 mod p
     (Gauss's lemma over Z[c]; homogeneous forms keep their degree).  Mode 'modp'.
 (B) LOWER bounds: at each special point and fibre centre, the local support of M_j over K lies in the region
     R_{s,centre,j} = {(a, b): a >= cont_j, (a - cont_j, b) on or above the Newton polygon chain_j}.  Every local
     Taylor coefficient E(c) of M_j at (s(c), centre(c)), times the denominator power, is a polynomial in c of
     degree <= DEG (= 538, bound derived in G1E.md sec. 5: 234 from the minors, 233 from x = s(c), 71 from the
     centre), so it vanishes identically as soon as it vanishes at DEG + 1 specialisations.  Mode 'spec':
     exact local supports at the integer slopes c* of the pencil list (general position, so no denominator
     vanishes) -- every specialisation must give the SAME contents and chains.  Also the content is attained at
     c*, so the generic content is exactly cont_j.
 (C) the generic lower bounds (sec. 3 lemmas: resultant = sum of local lengths; length >= e(J)) sum to D_p.

usage:
  python3 generic_cert.py spec N OUTDIR [SHARD NSHARDS]   exact local data at the first N good slopes
  python3 generic_cert.py check N OUTDIR                   compare them and compute the generic bounds
  python3 generic_cert.py modp C OUTDIR                    the mod-p homogeneous gcd degree at c* = C
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g1e_lib as L  # noqa: E402
import line_cert as LC  # noqa: E402
import run_pencil as RP  # noqa: E402

DEG_BOUND = 538
MARGIN = 5


def deg_bound(nm):
    """Degree in c of the numerators of the local Taylor coefficients at special point nm (G1E.md sec. 5):
    234 from the minors; + 233 if the point x_s(c) is not constant; + 71 if the fibre centre depends on c."""
    if nm in ('x=0', 'x=1', 'x=-1'):
        return 234
    if nm in ('alpha=beta', 'alpha=-beta'):
        return 538
    if nm == 'inf':
        return 305
    return 467


def line_of(c):
    return c, RP.O[1] - c * RP.O[0]


def local_data(Ms, layout, include=None):
    """For every special point, centre and minor j: (content, chain of the Newton polygon of Mhat_j)."""
    mis = [L.ucoeff_polys(M) for M in Ms]
    data = {}
    for nm, pt, centres in layout:
        if include is not None and nm not in include:
            continue
        qxs = [L.shift_x(mi, pt) for mi in mis]
        conts = [min(a for row in qx for a, v in enumerate(row) if v) for qx in qxs]
        cen = []
        for ci, ce in enumerate(centres):
            per = []
            for j in range(3):
                if ce[0] == 'curve':
                    S = L.support_curve_inf(qxs[j], ce[1], ce[2])
                else:
                    S = L.support_at(qxs[j], ce)
                S = {(a - conts[j], b) for a, b in S}
                e, chain = L.newton_e(S)
                per.append({'e': None if e is None else int(e), 'chain': None if chain is None else [[int(a), int(b)] for a, b in chain]})
            cen.append({'centre_kind': ce[0], 'minors': per})
        data[nm] = {'content': conts, 'centres': cen}
    return data


def mode_spec(n, outdir, shard=0, nsh=1):
    os.makedirs(outdir, exist_ok=True)
    good, bad = RP.slopes(n)
    T = L.Tensors('pp')
    Cs = LC.make_Cs(T.nt, LC.SEED_DEFAULT)
    for idx, c in enumerate(good):
        if idx % nsh != shard:
            continue
        fn = os.path.join(outdir, 'spec_c%d.json' % c)
        if os.path.exists(fn):
            continue
        t0 = time.time()
        c1, c0 = line_of(c)
        lay = LC.special_layout(c1, c0)
        include = {nm for nm, pt, cs in lay if idx < deg_bound(nm) + 1 + MARGIN}
        if not include:
            continue
        rows = [[L.to_mpoly(d) for d in R] for R in L.rows_on_line(T, c1, c0)]
        Ms = L.minors_combos(rows, Cs)
        data = local_data(Ms, lay, include)
        out = {'note': 'Written by an AI model (g1e), not read by a person.', 'slope': c, 'line': [c1, c0],
               'data': data, 'time': round(time.time() - t0, 1)}
        with open(fn + '.tmp', 'w') as fh:
            json.dump(out, fh)
        os.replace(fn + '.tmp', fn)
        print('%4d c = %5d  %.1f s' % (idx, c, time.time() - t0), flush=True)


def in_region(pt, cont, chain):
    """Is the exponent pt = (a, b) (content not removed) in {a >= cont, (a - cont, b) on/above chain}?"""
    a, b = pt[0] - cont, pt[1]
    if a < 0:
        return False
    if b >= chain[0][1]:
        return True
    for (x1, y1), (x2, y2) in zip(chain, chain[1:]):
        if y2 <= b <= y1:
            # the chain edge from (x1, y1) to (x2, y2) (x increasing, y decreasing); need a >= x on the edge
            return (a - x1) * (y1 - y2) >= (x2 - x1) * (y1 - b)
    return True


def mode_check(n, outdir):
    """Per special point: the reference data = that of the first slope; every specialisation that contains the
    point must have contents >= the reference contents and all its chain vertices in the reference region (then
    its whole support lies in the region); the number of such specialisations must exceed deg_bound(point)."""
    good, bad = RP.slopes(n)
    ref = {}
    count = {}
    equal = {}
    for c in good:
        fn = os.path.join(outdir, 'spec_c%d.json' % c)
        if not os.path.exists(fn):
            continue
        d = json.load(open(fn))['data']
        for nm, dd in d.items():
            if nm not in ref:
                ref[nm] = dd
            rr = ref[nm]
            for j in range(3):
                if dd['content'][j] < rr['content'][j]:
                    raise SystemExit('c = %d, %s: content below the reference' % (c, nm))
                for ci, cen in enumerate(dd['centres']):
                    ch = cen['minors'][j]['chain']
                    tch = rr['centres'][ci]['minors'][j]['chain']
                    if ch is None or tch is None:
                        raise SystemExit('c = %d, %s: Newton polygon not convenient' % (c, nm))
                    for (a, b) in ch:
                        if not in_region((a + dd['content'][j], b), rr['content'][j], tch):
                            raise SystemExit('c = %d, %s: support NOT inside the reference region' % (c, nm))
            count[nm] = count.get(nm, 0) + 1
            equal[nm] = equal.get(nm, 0) + (dd == rr)
    total = 0
    enough = True
    for nm in ref:
        dd = ref[nm]
        cont = dd['content']
        lam = []
        for j in (1, 2):
            tot = L.DEGU * (cont[0] + cont[j])
            for cen in dd['centres']:
                pts = set(map(tuple, cen['minors'][0]['chain'])) | set(map(tuple, cen['minors'][j]['chain']))
                e, chain = L.newton_e(pts)
                tot += int(e)
            lam.append(tot)
        total += min(lam)
        ok = count[nm] > deg_bound(nm)
        enough &= ok
        print('  %-12s specialisations %4d (need > %d: %s; identical to the reference: %d), contents %s, '
              'generic lower bounds (R01, R02) = %s' % (nm, count[nm], deg_bound(nm), 'ok' if ok else 'NOT YET',
                                                          equal[nm], cont, lam))
    print('sum of generic lower bounds: %d; enough specialisations at every point: %s' % (total, enough))
    return enough, total


def mode_modp(c, outdir):
    os.makedirs(outdir, exist_ok=True)
    T = L.Tensors('pp')
    Cs = LC.make_Cs(T.nt, LC.SEED_DEFAULT)
    c1, c0 = line_of(c)
    rows = [[L.to_mpoly(d) for d in R] for R in L.rows_on_line(T, c1, c0)]
    Ms = L.minors_combos(rows, Cs)
    mp = LC.modp_part(Ms, LC.P_DEFAULT, LC.special_layout(c1, c0))
    print('c* = %d, p = %d: deg R01 = %s, deg R02 = %s, homogeneous gcd degree D_p = %s' % (
        c, LC.P_DEFAULT, mp['deg_R01'], mp['deg_R02'], mp['D_p']))
    with open(os.path.join(outdir, 'modp_c%d.json' % c), 'w') as fh:
        json.dump({'note': 'Written by an AI model (g1e), not read by a person.', 'slope': c, **mp}, fh,
                  default=str)
    return mp['D_p']


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'spec':
        sh = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
        mode_spec(int(sys.argv[2]), sys.argv[3], *sh)
    elif m == 'check':
        mode_check(int(sys.argv[2]), sys.argv[3])
    elif m == 'modp':
        mode_modp(int(sys.argv[2]), sys.argv[3])

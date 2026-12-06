"""Written by an AI model, not read by a person.

check_1_regularity.py (reviewer g1xcheck).  First-principles regularity test of eta_20 (new20_exact.json) on the
minimal resolution, exact over Q, with the reviewer's own engine check_common.py (no code of the reviewed folder).
Run:  python3 -I check_1_regularity.py <path to new20_exact.json>      (several minutes)
For each tensor and each chart: (a) the nine branch lines (w^2 = f; for eta20 in four charts, for the others in chart0), (b) every affine triple point of the chart
(chart (z, h) of the resolved node, two choices of the pair of lines A, B), (c) the line beta = 0 (exponent of
its equation in the denominator after the exact change of chart).  Orders >= 0 everywhere = regular at the general
point of each curve; the remaining points have codimension 2 on the smooth surface (Hartogs).
"""
import sys, time, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from check_common import *

path = sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parent.parent / 'tensor_scan_copy' / 'new20_exact.json')
t00 = time.time()
ok_all = True
nsec = [0]


def report(name, t, charts, rots=(0,), second=0, lines_in=('chart0',), expect=None):
    """returns the set of failures: ('line', equation in (E,alpha,beta)) / ('node', point) / ('beta=0',)."""
    fails = set()
    nline = nnode = 0
    seen_nodes = {}
    for cname, tt in charts:
        beta_exp = 0
        # which line of the chart is beta = 0?  the one on which orig W vanishes
        Wc = lin(tt.orig[2])
        for l, e in tt.lines:
            c = lin(l)
            isbeta = (Wc[1] * c[2] - Wc[2] * c[1] == 0 and Wc[0] * c[1] - Wc[1] * c[0] == 0 and Wc[0] * c[2] - Wc[2] * c[0] == 0) and not (Wc[1] == 0 and Wc[2] == 0)
            sfun = x if c[2] != 0 else y
            sfun2 = (x + 3 * y) if (c[1] * 3 - c[2] * 1) != 0 else (x - 2 * y)   # second transversal coordinate: control
            if isbeta:
                beta_exp = e
                o = line_orders(tt, l, sfun, branch=False)
                if min(o) < 0:
                    fails.add(('beta=0',))
                continue
            if not any(cname.startswith(q) for q in lines_in):
                continue
            o = line_orders(tt, l, sfun)
            nline += 1
            if second and cname.startswith('chart0') and nline % 4 == 1:
                o2 = line_orders(tt, l, sfun2)          # a second transversal coordinate (three of the nine lines)
                nsec[0] += 1
                if o != o2:
                    print('   !! transversal-coordinate dependence', cname, l)
                    fails.add(('line2', cname, str(l)))
            if min(o) < 0:
                fails.add(('line', cname, str(l)))
        for px, py, idx in triple_points(tt):
            idx3 = [i for i in idx]
            if len(idx3) != 3:
                # a triple point of the nine lines lying on beta = 0 as well: drop the line beta = 0
                idx3 = [i for i in idx if not (lin(tt.lines[i][0])[1] * Wc[2] - lin(tt.lines[i][0])[2] * Wc[1] == 0 and lin(tt.lines[i][0])[0] * Wc[1] - lin(tt.lines[i][0])[1] * Wc[0] == 0 and lin(tt.lines[i][0])[0] * Wc[2] - lin(tt.lines[i][0])[2] * Wc[0] == 0)]
            if len(idx3) != 3:
                print('   !! point with', len(idx), 'lines', px, py)
                continue
            P = orig_point(tt, (px, py))
            for r in rots:
                o = node_orders(tt, (px, py), idx3, rot=r)
                nnode += 1
                mn = min(v for v, ex in o)
                prof = [v for v, ex in o]
                seen_nodes.setdefault(P, []).append((cname.split(' ')[0], r, mn, prof))
                if mn < 0:
                    fails.add(('node', P))
        print('  %-48s beta=0 exponent in the denominator: %d ; lines so far %d ; node charts so far %d ; %.0fs'
              % (cname, beta_exp, nline, nnode, time.time() - t00), flush=True)
    print(' %s: failures: %s' % (name, sorted(fails) if fails else 'none'))
    for P in sorted(seen_nodes):
        profs = seen_nodes[P]
        same = all(pr[3] == profs[0][3] for pr in profs)
        print('   node over (E:alpha:beta) = %s: %d charts/parametrisations, min order %s, order profiles all equal: %s ; profile (dz^j dh^(m-j), j=0..m): %s'
              % (P, len(profs), sorted(set(pr[2] for pr in profs)), same, profs[0][3]))
    return fails, seen_nodes


def charts_of(t, with_generic=False):
    yield ('chart0 (x,y)', t)
    for nm, (L1, L2, L3) in SPECIAL.items():
        if nm.startswith('generic') and not with_generic:
            continue
        yield (nm, chg(t, L1, L2, L3))


eta = load_json_tensor(path, 'eta20')
row1 = load_json_tensor(path, 'row1')
w4 = to_chart0(omega_ab(4))
w32 = to_chart0(omega_ab(6))
den = chart0_lines(10)
w4_5 = w4.power(5).common_den(den)
r = None
for a, b in zip(w4_5.N, row1.N):
    if b != 0:
        r = a / b
        break
print('row1 * const == omega_4^5 built from the closed form of M3 10.4 (identity of the 21 numerators): %s, const = %s'
      % (all(a - r * b == 0 for a, b in zip(w4_5.N, row1.N)), r))
ok_all &= all(a - r * b == 0 for a, b in zip(w4_5.N, row1.N))
print('time %.0fs' % (time.time() - t00), flush=True)

print('== eta20 (chart0 and the three charts centred at P1, P2, P3; two parametrisations of each node)')
f, sn = report('eta20', eta, charts_of(eta), rots=(0, 1), second=1, lines_in=('chart0', 'P1chart', 'P2chart', 'P3chart'))
print(' lines of chart0 also tested with a second transversal coordinate: %d' % nsec[0])
ok_all &= (not f) and len(sn) == 8
print('== row1 = omega_4^5 (positive control)')
f, sn = report('row1', row1, charts_of(row1), rots=(0,))
ok_all &= (not f) and len(sn) == 8

print('== negative control 1: omega_3^2 (degree 6)')
f, sn = report('omega_3^2', w32, charts_of(w32, with_generic=True), rots=(0, 1))
ok_all &= {P for k, *rest in f if k == 'node' for P in rest} == {(0, 1, 1), (0, 1, -1)} and all(k == 'node' for k, *rest in f)

print('== negative control 2: eta20 + omega_4^2 * omega_3^4 (in H_20; poles expected exactly over (0:1:+-1))')
ctl = w4.power(2).mul(w32.power(2)).common_den(den)
c2 = eta.add(ctl)
f, sn = report('eta20 + omega_4^2 omega_3^4', c2, charts_of(c2), rots=(0,))
ok_all &= {P for k, *rest in f if k == 'node' for P in rest} == {(0, 1, 1), (0, 1, -1)} and all(k == 'node' for k, *rest in f)

print('== negative control 3: the same tensor, with the two bad nodes sent to infinity first (chart a = alpha/E, b = beta/E), then')
print('   brought back by the charts centred at (0:1:1) and (0:1:-1): tests the treatment of nodes at infinity')
ab = chg(c2, 1 - x, 1 + x, y)            # (x, y) = ((1-a)/b, (1+a)/b)
chA = chg(ab, pari(1) + 0 * x, 1 + y, x)  # a = 1/u, b = (1+v)/u : centre (0:1:1)
chB = chg(ab, pari(1) + 0 * x, -1 + y, x)  # a = 1/u, b = (v-1)/u : centre (0:1:-1)
f, sn = report('control 3', c2, [('abchart', ab), ('centred(0:1:1)', chA), ('centred(0:1:-1)', chB)], rots=(0,))
ok_all &= {P for k, *rest in f if k == 'node' for P in rest} == {(0, 1, 1), (0, 1, -1)} and all(k == 'node' for k, *rest in f)
for P in [(0, 1, 1), (0, 1, -1)]:
    ok_all &= len(sn[P]) >= 1 and all(pr[2] < 0 for pr in sn[P])
etaab = chg(eta, 1 - x, 1 + x, y)
f, sn = report('eta20 through the same three charts', eta,
               [('abchart', etaab), ('centred(0:1:1)', chg(etaab, pari(1) + 0 * x, 1 + y, x)), ('centred(0:1:-1)', chg(etaab, pari(1) + 0 * x, -1 + y, x))], rots=(0,))
ok_all &= not f

print('== negative control 4: eta20 with x^5 y^6 added to A_10 (the control of the reviewed script)')
c4 = eta.copy()
c4.N[10] = c4.N[10] + x**5 * y**6
f, sn = report('eta20 + x^5y^6 dx^10dy^10/Den', c4, charts_of(c4, with_generic=False), rots=(0,))
ok_all &= bool(f)

print('== negative control 5: eta20 + omega_4^5 * (x+y)/(x+y+1)  (pole along a line that is not a branch line) -- skipped: not in the ansatz')
print('brute-force comparison (no use of the homogeneous structure, h = 3/7 and h = -5/2): eta20 at the five affine nodes of chart0')
for px, py, idx in triple_points(eta):
    a = [v for v, e in node_orders(eta, (px, py), idx)]
    for h0 in ('3/7', '-5/2'):
        b = node_brute(eta, (px, py), idx, pari(h0))
        okb = all((u == v) or (u >= 0 and v >= u) for u, v in zip(a, b))
        ok_all &= okb and min(b) >= 0
        print('   node', orig_point(eta, (px, py)), 'h =', h0, 'orders >= 0:', min(b) >= 0, '; consistent with the symbolic-h orders:', okb)
print('total time %.0fs' % (time.time() - t00))
print('# matches' if ok_all else '# DIFFERS')

"""Written by an AI model, not read by a person.

Applies statement 7C-A (cyclotomic first step) with the second-step bounds of Theorem FC at both primes, and the
sweep (C2) (no configuration with min(p^k, q^l) <= 10^9), to the open sign patterns of the round-10 residual list
(as reduced in round 11 by hourglass_long_shots: 22 side supports closed there).  Exact rational certificates.
Run from the repository root:
    python3 -I experiments/research-pairing/seven_cyclotomic/update_residual.py
Writes residual_k6_l6_round12.txt next to this script (deterministic).

Run 16 (integrator I16a, review z41 text R14): normal_form (2a branch) and pinch.cof_bound (cap 60, a log line
when no bound is found) were corrected; the conductor reran the script after the fix (29 Nov 2026, about 75 min):
residual_k6_l6_round12.txt is byte-identical (86 supports), and closed_round12.txt now eliminates the true sign
patterns of the 2a pinch supports (all still closed). The two supports of review z41's F2 ((3,-5),(3,5),(2,-4) and
(5,-3),(5,3),(4,-2)) stay open in this script (system cap); z41's own engine and round 13b close them
(experiments/referee_z41/, ../seven_goal_eliminations/). Later rounds (13, 13b) read the 86-line file.
"""
import sys, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cyc7 import status
import pinch
FF_CLOSED = {(1, 5, (1, -3)), (2, 4, (2, -3)), (2, 5, (2, -3)), (3, 4, (3, -3)), (3, 5, (3, -3)), (4, 2, (3, -2)), (4, 3, (3, -3)), (4, 4, (3, -4)), (4, 4, (4, -3)), (4, 5, (3, -5)), (4, 5, (4, -3)), (4, 6, (3, -6)), (5, 1, (3, -1)), (5, 2, (3, -2)), (5, 3, (3, -3)), (5, 4, (3, -4)), (5, 4, (5, -3)), (5, 5, (3, -5)), (5, 5, (5, -3)), (5, 6, (3, -6)), (6, 4, (6, -3)), (6, 5, (6, -3))}
def normal_form(k, l, vecs, eps, fam):
    """-> (shape, data, eps) in the conventions of cyc7.constraints"""
    a, b, c = vecs; ea, eb, ec = eps
    if fam.startswith('2a'):
        # review z41 (F1, text R14): the third sign is not free for the relation; the earlier line
        # "return '2a', (c[0], abs(c[1])), (1, ea*eb, 1)" was right for the inequalities only.
        sg = {a: ea, b: eb}; e_up, e_dn = sg[(k, l)], sg[(k, -l)]; m, n = c
        if n >= 0: return '2a', (m, n), (1, e_up*e_dn, e_up*ec)
        return '2a', (m, -n), (1, e_up*e_dn, e_dn*ec)
    # 2b: a = corner, b = (k, n2), c = (m3, +-l)
    if a[1] == -l: a, b, c = (a[0], -a[1]), (b[0], -b[1]), (c[0], -c[1])
    assert a == (k, l) and b[0] == k and abs(c[1]) == l, (k, l, vecs)
    m3, e3 = (c[0], ec) if c[1] == l else (-c[0], -ec)
    return '2b', (b[1], m3), (1, ea*eb, ea*e3)
lines = (HERE.parent / 'seven_two_primes' / 'residual_k6_l6.txt').read_text().splitlines()
out = ["Written by an AI model, not read by a person.",
       "Residual supports, k <= 6, l <= 6, one representative per sigma <-> sigmabar class, after round 12 (seven_cyclotomic).",
       "Columns: k l | a b c | family | sign patterns: OPEN..., or how closed (r10 = round 10, r11 = hourglass_long_shots,",
       "  7C-proof = statement 7C-A with the second-step bounds, no computation; C2 = plus the sweep (C2);",
       "  pinch = statement 7C-P, exact elimination)"]
p4 = 0; cnt = {}; stillopen = {}; nsup = 0; closed_now = {}; pat_closed = {}; pat_open_before = 0; LOG = []; closed_list = []
for ln in lines:
    if '|' not in ln or not re.match(r'\s*\d', ln): continue
    f = [x.strip() for x in ln.split('|')]
    k, l = map(int, f[0].split()); vecs = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', f[1])]
    fam = f[2]; pats = [x.strip() for x in f[3].split(';')]
    if (k, l) in ((4, 1), (1, 4)): p4 += 1; continue          # closed by Theorem P4 of round 10 (listed as open in the file)
    nsup += 1; cnt[fam] = cnt.get(fam, 0) + 1
    newp = []; open_left = False
    ff = 'side' in fam and (k, l, vecs[2]) in FF_CLOSED
    for pt in pats:
        m = re.match(r'\(([-\d, ]+)\):(.*)', pt); eps = tuple(map(int, m.group(1).split(','))); st = m.group(2)
        if not st.startswith('OPEN'): newp.append(f"{eps}:r10 {st}"); continue
        if ff: newp.append(f"{eps}:r11 CLOSED (Theorem C)"); continue
        pat_open_before += 1
        shape, data, e = normal_form(k, l, vecs, eps, fam)
        s = pinch.analyse(shape, k, l, data, e, LOG) if 'side' not in fam else status(shape, k, l, data, e)[0]
        if s == 'open': newp.append(f"{eps}:{st}"); open_left = True
        else: newp.append(f"{eps}:7C-{s}"); pat_closed['7C-'+s] = pat_closed.get('7C-'+s, 0) + 1
    if ff: continue
    if open_left:
        stillopen[fam] = stillopen.get(fam, 0) + 1
        out.append(f"{k} {l} | {' '.join(str(v) for v in vecs)} | {fam} | " + '; '.join(newp))
    else:
        kinds = set()
        for x in newp:
            if ':7C-' in x: kinds |= set(x.split(':7C-')[1].split('+'))
        kind = 'pinch' if 'pinch' in kinds else ('C2' if 'C2' in kinds else 'proof')
        closed_now[kind] = closed_now.get(kind, 0) + 1
        closed_list.append(f"{k} {l} | {' '.join(str(v) for v in vecs)} | {fam} | " + '; '.join(newp))
(HERE / 'residual_k6_l6_round12.txt').write_text('\n'.join(out) + '\n')
(HERE / 'closed_round12.txt').write_text("Written by an AI model, not read by a person.\nSupports of the round-11 residual list closed in round 12, with the method per sign pattern.\n" + '\n'.join(closed_list) + "\n\nLog of the pinched cases:\n" + '\n'.join(LOG) + '\n')
print("lines in the round-10 file:", nsup + p4, " of which closed by Theorem P4 there:", p4, " supports:", nsup, cnt)
print("closed in round 11 (hourglass_long_shots):", len(FF_CLOSED))
print("open sign patterns examined here:", pat_open_before, " closed:", pat_closed)
print("supports closed here (all remaining patterns):", closed_now)
print("supports still open:", sum(stillopen.values()), stillopen)
print("# matches")

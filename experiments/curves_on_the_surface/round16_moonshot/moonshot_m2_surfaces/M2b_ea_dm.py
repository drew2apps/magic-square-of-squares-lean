"""Written by an AI model, not read by a person.

M2b_ea_dm.py (follow-up, method (a)): Demjanenko-Manin on E_a with its two maps, by the repository's own program
experiments/census/ea_dm/ea_dm.py (run 13; reviewed by z26), run as a subprocess on new ratios; nothing of the repository
is modified (ea_dm.py only prints when given ratios).  Run from the repository root:

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2b_ea_dm.py            the pair (56, 5)
    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2b_ea_dm.py twelve     the 12 residual pairs r <= 500
    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2b_ea_dm.py left       the 25 pairs r <= 120 left by the rank-0 routes

For each pair (r, s): the square-type ratio (m, n) and the twice-square partner; when PARI's proved upper bound
for the rank of E_a is 1, ea_dm.py is called on the ratio (time limit 600 s, in mode "twelve" 420 s; a ratio that
reaches the limit is reported as such, so that part of the output depends on the machine) and its lines (3), (6),
(7) and its conclusion are printed.  A ratio is "closed by
ea_dm.py" when its output ends with the line "=> every t with F0, F8, F4, L, U square at (m,n) is degenerate".
A pair is closed when one of its two ratios is (the partner step is Lean's partner_forms).
"# matches" iff the pair (56, 5) is closed at both ratios (default run), resp. iff the run completed (twelve, left).
"""
import sys
import subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
import cypari2
pari = cypari2.Pari()
pari.allocatemem(300 * 10 ** 6, silent=True)


def upper_bound(m, n):
    """PARI's proved upper bound for the rank of E_a(m, n) (2-descent and Cassels pairing)."""
    S = m * m + n * n; c = 2 * S * m * m * n * n
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    E = pari.ellinit([0, -(e[0] + e[1] + e[2]), 0, e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]])
    return int(pari.ellrank(pari.ellinit(pari.ellminimalmodel(E)))[1])


TWELVE = [(56, 5), (236, 55), (236, 95), (269, 100), (297, 32), (321, 64), (329, 16), (349, 116), (379, 108), (407, 126), (484, 105), (496, 79)]
mode12 = 'twelve' in sys.argv or 'left' in sys.argv
TL = 420 if mode12 else 600
pairs = TWELVE if 'twelve' in sys.argv else [(56, 5)]
if 'left' in sys.argv:          # the 25 pairs with r <= 120 that the rank-0 routes leave (M2_closure_r120.txt)
    import re
    txt = (HERE / 'M2_closure_r120.txt').read_text()
    line = [l for l in txt.splitlines() if 'least upper bound' in l][0]
    pairs = sorted(set([(int(a_), int(b_)) for a_, b_ in re.findall(r'\((\d+), (\d+), \d+\)', line)] + [(56, 5)]))
nclosed = 0; both = 0
for (r, s) in pairs:
    m, n = max(r * r - s * s, 2 * r * s), min(r * r - s * s, 2 * r * s)
    m2, n2 = r * r + 2 * r * s - s * s, abs(r * r - 2 * r * s - s * s)
    res = []
    for (mm, nn) in ((m, n), (m2, n2)):
        hi = upper_bound(mm, nn)
        if hi != 1:
            res.append(False)
            print('## (r, s) = (%d, %d), ratio (%d, %d): PARI upper bound for rank E_a is %d: ea_dm.py not called' % (r, s, mm, nn, hi))
            sys.stdout.flush()
            continue
        try:
            o = subprocess.run([sys.executable, '-I', 'ea_dm.py', '%d,%d' % (mm, nn)], cwd=str(ROOT / 'experiments' / 'census' / 'ea_dm'),
                               capture_output=True, text=True, timeout=TL)
            out = o.stdout + ('\n' + o.stderr.strip().splitlines()[-1] if o.returncode != 0 and o.stderr.strip() else '')
        except subprocess.TimeoutExpired:
            out = 'TIME LIMIT (%d s)' % TL
        lines = [l for l in out.splitlines() if l.strip()]
        closed = any(l.strip().startswith('=> every t with F0, F8, F4, L, U square at (%d,%d) is degenerate' % (mm, nn)) for l in lines)
        res.append(closed)
        print('## (r, s) = (%d, %d), ratio (%d, %d): %s' % (r, s, mm, nn, 'CLOSED by ea_dm.py' if closed else 'not closed by ea_dm.py'))
        show = [l for l in lines if any(l.strip().startswith(k) for k in ('(3)', '(6)', '(7)', 't with', 'five forms', '=>', 'refused', 'TIME', 'REFUSED'))] or lines[-3:]
        for l in show:
            print('   ' + l.strip()[:260])
        sys.stdout.flush()
    nclosed += any(res); both += all(res)
print('# pairs: %d; closed (at least one of the two ratios closed by ea_dm.py): %d; closed at both ratios: %d' % (len(pairs), nclosed, both))
print('# matches' if (mode12 or both == 1) else '# DIFFERS')

"""Written by an AI model (X7), not read by a person.

Rewrite the round-12 residual list (k, l <= 6) with Lemma X7-M8 and Theorem X7-C54 applied: a side sign pattern
'OPEN-side(mu in +-[3])' with e3 = -1 in its normal form becomes 'X7-M8 CLOSED'; one with e3 = +1 becomes
'X7-C54 CLOSED' if (K, m) = (5, 4), 'X7-C65 CLOSED' if (K, m) = (6, 5), 'OPEN-side(mu = +3)' otherwise (none).
Reads int16 (read-only); writes residual_k6_l6_x7.txt here.  Usage: python3 -I x7_update_residual.py > x7_update_residual.txt
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, os, re
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
from pathlib import Path
ROOT = Path(str(_I16A_ROOT)+'/experiments/research-pairing')
sys.path.insert(0, str(ROOT / 'hourglass_long_shots'))
import lslib
import sympy as sp

src = ROOT / 'seven_cyclotomic' / 'residual_k6_l6_round12.txt'
z = sp.Symbol('z')
out_lines = []
n_closed = n_open = 0
n_c54 = [0]
n_c65 = [0]
supports_open = 0
for line in src.read_text().splitlines():
    m = lslib.LINE.match(line)
    if not m:
        if line.startswith('Residual supports'):
            line = line.replace('after round 12 (seven_cyclotomic).', 'after round 12 (seven_cyclotomic) Lemma X7-M8 and Theorems X7-C54, X7-C65 (x7/X7_SIDE_MOD8.md).')
        out_lines.append(line)
        continue
    g = m.groups()
    k, l = int(g[0]), int(g[1])
    vecs = [(int(g[2]), int(g[3])), (int(g[4]), int(g[5])), (int(g[6]), int(g[7]))]
    def repl(mm):
        global n_closed, n_open
        eps = (int(mm.group(1)), int(mm.group(2)), int(mm.group(3)))
        s = mm.group(4)
        if not s.strip().startswith('OPEN-side'):
            return mm.group(0)
        which, K, AL, e1, e3, swap, cs = lslib.side_normal_form(k, l, vecs, list(eps))
        P = sp.Poly(e1 * z ** (2 * K) + e3 * z ** (K + AL) + 1, z)
        Ps = sp.Poly(z ** (2 * K) + e3 * z ** (K - AL) + e1, z)
        assert e1 == 1 and sp.gcd(P, Ps).degree() == 0
        if e3 == -1:
            n_closed += 1
            return '(%d, %d, %d):X7-M8 CLOSED' % eps
        if (K, AL) == (5, 4):
            n_c54[0] += 1
            return '(%d, %d, %d):X7-C54 CLOSED' % eps
        if (K, AL) == (6, 5):
            n_c65[0] += 1
            return '(%d, %d, %d):X7-C65 CLOSED' % eps
        n_open += 1
        return '(%d, %d, %d):OPEN-side(mu = +3)' % eps
    newline = lslib.PAT.sub(repl, line)
    if 'OPEN' in newline:
        supports_open += 1
    out_lines.append(newline)
(Path(HERE) / 'residual_k6_l6_x7.txt').write_text('\n'.join(out_lines) + '\n')
print('# Written by an AI model (X7), not read by a person.')
print('side sign patterns closed by X7-M8:', n_closed, '; by X7-C54 (family (5,4), e3 = +1):', n_c54[0],
      '; by X7-C65 (family (6,5), e3 = +1):', n_c65[0], '; side patterns left:', n_open)
print('supports with at least one open sign pattern:', supports_open, '(of 86 in the round-12 list)')

"""Written by an AI model (z28), not read by a person.

Review z28 of experiments/seven_squares/sunit_r2: an independent implementation (z28_rules.py, written from
SUNIT_R2.md's prose before s2_patterns.py was read) of the support enumeration, Step U, shapes 2a/2b/2c and rules
C, L, F, I, P, Q, E, compared support by support with s2_patterns.py's classify(), and the stated totals asserted.
Run from this directory:  python3 -I z28_patterns.py   (about 2 s).  Ends '# matches' or '# DIFFERS'.
"""
import sys
from pathlib import Path
from itertools import combinations_with_replacement
from collections import Counter
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import z28_rules as M  # noqa: E402
S2 = HERE.parent.parent.parent / 'experiments' / 'seven_squares' / 'sunit_r2'
sys.path.insert(0, str(S2))
src = (S2 / 's2_patterns.py').read_text()
ns = {'__file__': str(S2 / 's2_patterns.py'), '__name__': 's2p'}
exec(compile(src[:src.index('ok = True')], 's2_patterns.py', 'exec'), ns)   # functions only, not the main loop
T_classify = ns['classify']
ok = True
tot = Counter(); per_open = Counter(); ndiff = 0
for k in range(1, 7):
    for l in range(1, 7):
        for S in combinations_with_replacement(M.hp(k, l), 3):
            if max(v[0] for v in S) != k or max(abs(v[1]) for v in S) != l:
                continue
            ms, mr, _ = M.classify(S, k, l)
            ts, tr = T_classify(S, k, l)
            ts = 'U' if ts == '-' else ts
            topen = 'O' in tr
            if ts != ms or topen != (mr is None):
                ndiff += 1
                print('DIFF', k, l, S, ms, mr, ts, tr)
            elif mr is not None and mr not in ('U', 'C', 'L', 'F', 'I') and mr != tr[0] + '+' + tr[1]:
                ndiff += 1
                print('RULE DIFF', k, l, S, mr, tr)
            tot['all'] += 1
            tot[ms + ':' + (mr or 'open')] += 1
            if mr is None:
                per_open[(k, l)] += 1
print('supports', tot['all'], '; per shape:rule', sorted((x, y) for x, y in tot.items() if x != 'all'))
print('support-by-support differences with s2_patterns.classify:', ndiff)
n_open = sum(per_open.values())
claims = [(tot['all'], 102228), (tot['U:U'], 96306), (tot['2c:C'], 2268), (n_open, 1654), (per_open[(1, 1)], 0),
          (per_open[(2, 1)], 2), (per_open[(1, 2)], 2), (per_open[(3, 1)], 6), (per_open[(2, 2)], 8), (per_open[(6, 6)], 162)]
print('SUNIT_R2.md counts (computed, stated):', claims)
if ndiff or any(a != b for a, b in claims):
    ok = False
ex = min((k, a) for k in range(2, 60) for a in range(1, k) if M.P_exception(k, a))
print('smallest k with a rule-P exception:', ex)
if ex != (23, 18):
    ok = False
print('# matches' if ok else '# DIFFERS')

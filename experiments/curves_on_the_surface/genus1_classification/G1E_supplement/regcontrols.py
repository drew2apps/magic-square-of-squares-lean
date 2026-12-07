"""Negative controls for regtriple.py and reglines.py: change one coefficient of one tensor and report which
divisor conditions fail. Each criterion should fail for some change (otherwise it would test nothing).

    python3 -I regcontrols.py TENSORS
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io
import contextlib
import minors as MN
import regtriple as RT
import reglines as RL

names, T = MN.load_tensors(sys.argv[1])
CHANGES = [  # (k, monomial (a, b) of Q_k, added value)
    (0, (0, 0), 1), (12, (0, 0), 1), (24, (0, 0), 1), (5, (2, 1), 1),
    (0, (40, 0), 1), (24, (0, 40), 1), (10, (30, 10), 1), (12, (5, 5), 1),
]
orig = MN.load_tensors
for k, mon, val in CHANGES:
    T2 = [[dict(q) for q in qk] for qk in T]
    T2[1][k][mon] = T2[1][k].get(mon, 0) + val
    MN.load_tensors = lambda path, T2=T2: (names[:2], T2[:2])
    RT.MN.load_tensors = MN.load_tensors
    RL.MN.load_tensors = MN.load_tensors
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        sys.argv = ['x', 'unused']
        RT.main()
        RL.main()
    lines = out.getvalue().splitlines()
    fails = ['E' + l.split(' o=')[0][len('pp_2 p='):].replace(' ', '') for l in lines if l.startswith('pp_2 p=') and l.endswith('FAIL')]
    fails += [w.split(':')[0] for l in lines if l.startswith('pp_2 x=') for w in l.split()[1:] if w.endswith('FAIL')]
    p1 = [l for l in lines if l.startswith('pp_1') and 'FAIL' in l]
    print(f'Q_{k}{mon} += {val} in pp_2: failing divisors {fails if fails else "none"}'
          f'{"; pp_1 unchanged and passing" if not p1 else "; pp_1 FAILS (unexpected)"}', flush=True)

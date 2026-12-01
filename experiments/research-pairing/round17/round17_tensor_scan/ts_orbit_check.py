"""Written by an AI model, not read by a person.

Consistency check of ts_core.py (round 17, sub-agent g1x): for m = 7 and m = 8 each of the 256 characters is
computed separately, without any symmetry reduction.  The chart of ts_core.py treats the three pencils of lines
differently, and the symmetry (i,j) -> (j,i) of the arrangement is not affine in it, so the characters of one
orbit under the group of order 8 are different computations; dim H_m^T and the dimension of the tensors regular
on V~ must be constant on each orbit, and the sums over the 256 characters must be 1076 and 3626.
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_orbit_check.py
Needs numpy, python-flint, gcc.  About 6 minutes on a loaded machine.  Prime 67108763.
Last line: # matches / # DIFFERS against ts_orbit_check.txt.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402

out = []
ok = True
reps = ts.d4_orbits()
for m, expect in ((7, 1076), (8, 3626)):
    tot = totreg = nconst = nchar = 0
    for T0, orbit in reps:
        vals = set()
        for T in orbit:
            res, st, K, N = ts.analyse(m, T, ts.P1, None)
            vals.add((res['dimH'], res['dreg']))
            tot += res['dimH']
            totreg += res['dreg']
            nchar += 1
        nconst += len(vals) == 1
    good = nconst == len(reps) and tot == expect
    ok &= good
    out.append('m = %d: %d characters computed one by one; (dim H, regular dimension) constant on %d of %d orbits; '
               'sum of dim H = %d (expected %d); sum of the regular dimensions = %d'
               % (m, nchar, nconst, len(reps), tot, expect, totreg))
    print(out[-1], flush=True)
body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
txt = HERE / 'ts_orbit_check.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')

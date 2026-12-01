"""Written by an AI model, not read by a person.

Degree 26, trivial character, Klein eigenspace (+,+), prime 67108763: the basis modulo p of the regular space
saved by `ts_new20_compute.py 67108763 26 1 1` (new26_p67108763.npy) is tested with the independent chart test of
ts_direct.py (23 charts, one value of s), with a negative control.  One prime only; nothing is lifted to Q.
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_new26_direct.py
Needs numpy, python-flint, gcc.  Last line: # matches / # DIFFERS against ts_new26_direct.txt.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402
import ts_direct as td                                             # noqa: E402

M, p = 26, 67108763
R = np.load(HERE / ('new%d_p%d.npy' % (M, p)))
st = ts.Setup(M, (), p)
den, TT = td.den_of(st)
nbad = ntest = 0
for v in range(R.shape[0]):
    A = st.arrays(R[v:v + 1].T % p)[0]
    n, bad = td.violations(M, A, den, TT, 1234567, p)
    ntest += n
    nbad += len(bad)
    if v == 0:
        Ac = A.copy()
        Ac[3, 5, 6] = (Ac[3, 5, 6] + 1) % p
        nc, badc = td.violations(M, Ac, den, TT, 1234567, p)
piv = [int(np.nonzero(R[i])[0][0]) for i in range(R.shape[0])]
ok = nbad == 0 and len(badc) > 0
line = ('prime %d: dimension of the regular space (eigenspace (+,+), degree 26) %d; pivots %s; direct chart test of '
        'the %d basis tensors: %d conditions tested, %d violated; negative control violates %d'
        % (p, R.shape[0], piv, R.shape[0], ntest, nbad, len(badc)))
print(line)
body = 'Written by an AI model, not read by a person.\n' + line + '\n'
txt = HERE / 'ts_new26_direct.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')

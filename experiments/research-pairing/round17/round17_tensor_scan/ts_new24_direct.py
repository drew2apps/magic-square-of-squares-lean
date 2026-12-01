"""Written by an AI model, not read by a person.

Degree 24, trivial character, Klein eigenspace (+,+): the basis modulo p of the regular space saved by
`ts_new20_compute.py PRIME 24` (new24_p<prime>.npy) is tested with the independent chart test of ts_direct.py
(23 charts, one value of s), together with a negative control.  Then the rank of the differential of the map
(x, y, direction) -> P^(d-1) defined by the d basis tensors is computed at two points (modulo p).  The products
omega_4^6 and omega_4*eta_20 are not identified inside the space here (not done), and nothing is lifted to Q.
Last part: the bases of all four Klein eigenspaces (first prime; files new24_s<S><N>_p67108763.npy for the other
three) are tested at a second value of s.
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_new24_direct.py
Needs numpy, python-flint, gcc.  Last line: # matches / # DIFFERS against ts_new24_direct.txt.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402
import ts_direct as td                                             # noqa: E402

M = 24
out = []
ok = True
for p in (67108763, 67108859):
    f = HERE / ('new%d_p%d.npy' % (M, p))
    if not f.exists():
        out.append('prime %d: no data' % p)
        continue
    R = np.load(f)
    st = ts.Setup(M, (), p)
    den, TT = td.den_of(st)
    nbad = ntest = 0
    piv = [int(np.nonzero(R[i])[0][0]) for i in range(R.shape[0])]
    for v in range(R.shape[0]):
        A = st.arrays(R[v:v + 1].T % p)[0]
        n, bad = td.violations(M, A, den, TT, 7, p)
        ntest += n
        nbad += len(bad)
        if v == 0:
            Ac = A.copy()
            Ac[3, 5, 6] = (Ac[3, 5, 6] + 1) % p
            nc, badc = td.violations(M, Ac, den, TT, 7, p)
    good = nbad == 0 and len(badc) > 0
    ok &= good
    # rank of the map (x, y, direction) -> P^(d-1) given by the d tensors, at two points (x0, y0; dx : dy = u0 : 1):
    # rank of the d x 4 matrix (S_i, dS_i/dx, dS_i/dy, dS_i/du); 4 means that the map is an immersion there.
    Aall = st.arrays(R.T % p)
    ranks = []
    for (x0, y0, u0) in ((1234567, 7654321, 2223331), (31337, 424242, 99991)):
        Mx = st.M
        xp = np.array([pow(x0, a, p) for a in range(Mx + 1)], dtype=np.int64)
        yp = np.array([pow(y0, a, p) for a in range(Mx + 1)], dtype=np.int64)
        dxp = np.array([a * pow(x0, a - 1, p) % p if a else 0 for a in range(Mx + 1)], dtype=np.int64)
        dyp = np.array([a * pow(y0, a - 1, p) % p if a else 0 for a in range(Mx + 1)], dtype=np.int64)
        rowsJ = []
        for v in range(R.shape[0]):
            S = Sx = Sy = Su = 0
            for k in range(M + 1):
                Ak = Aall[v, k]
                V = int((xp * ((Ak @ yp) % p) % p).sum() % p)
                Vx = int((dxp * ((Ak @ yp) % p) % p).sum() % p)
                Vy = int((xp * ((Ak @ dyp) % p) % p).sum() % p)
                S = (S + V * pow(u0, k, p)) % p
                Sx = (Sx + Vx * pow(u0, k, p)) % p
                Sy = (Sy + Vy * pow(u0, k, p)) % p
                if k:
                    Su = (Su + k * V * pow(u0, k - 1, p)) % p
            rowsJ.append([S, Sx, Sy, Su])
        ranks.append(ts.to_flint(np.array(rowsJ, dtype=np.int64), p).rank())
    out.append('prime %d: rank of the matrix (S_i, dS_i/dx, dS_i/dy, dS_i/du) of the %d tensors at two points of '
               'the projectivised tangent bundle of the plane: %s (4 = the map to P^%d is an immersion there)'
               % (p, R.shape[0], ranks, R.shape[0] - 1))
    print(out[-1], flush=True)
    out.append('prime %d: dimension of the regular space (eigenspace (+,+), degree 24) %d; pivots %s; direct chart '
               'test of the %d basis tensors: %d conditions tested, %d violated; negative control violates %d'
               % (p, R.shape[0], piv, R.shape[0], ntest, nbad, len(badc)))
    print(out[-1], flush=True)
# the other three Klein eigenspaces (first prime only) and a second value of s for all of them
p = 67108763
st = ts.Setup(M, (), p)
den, TT = td.den_of(st)
tot = 0
for tag in ('', '_s1-1', '_s-11', '_s-1-1'):
    f = HERE / ('new%d%s_p%d.npy' % (M, tag, p))
    if not f.exists():
        out.append('eigenspace file %s: no data' % f.name)
        continue
    R = np.load(f)
    nbad = ntest = 0
    for v in range(R.shape[0]):
        A = st.arrays(R[v:v + 1].T % p)[0]
        n, bad = td.violations(M, A, den, TT, 1234567, p)
        ntest += n
        nbad += len(bad)
    tot += R.shape[0]
    ok &= nbad == 0
    out.append('prime %d, file %s: %d basis tensors; direct chart test at a second value of s: %d conditions '
               'tested, %d violated' % (p, f.name, R.shape[0], ntest, nbad))
    print(out[-1], flush=True)
out.append('prime %d: sum of the regular dimensions of the four eigenspaces in degree 24: %d' % (p, tot))

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
txt = HERE / 'ts_new24_direct.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')

# Written by an AI model (h1), not read by a person.
import sys
sys.path.insert(0, '.')
from p1lib import *
import json
from flint import fmpz_poly
print(fmpz_poly([1,2,3]).mul_low(fmpz_poly([1,1]), 2), fmpz_poly([1,2,3])*fmpz_poly([1,1]))
om = json.loads(open('omegas.json').read().split('\n', 1)[1])['omega_4']
A = []
for k in range(5):
    q = {}
    for key, c in om['A'].get(str(k), {}).items():
        i, j = (int(v) for v in key.split(','))
        q[(i, j)] = int(c)
    A.append(CXY.from_dict(q) if q else CXY.from_dict({}))
T = Tensor('w4', 4, A, [tuple(v) for v in om['den']])
print('dA', T.dA, 'wexp', T.wexp())
for seed in (1, 2):
    ch = [c for c in make_charts(seed) if c.name == 'line at infinity'][0]
    print(seed, 'thr', threshold(T, ch), ord_tensor(T, ch, margin=8))
    # direct (no packing): S for each test vector
    for (a, b) in TESTVECS[:3]:
        dX = a * ch.Xz.derivative('z') + b * ch.Xz.derivative('s')
        dY = a * ch.Yz.derivative('z') + b * ch.Yz.derivative('s')
        dW = a * ch.Wz.derivative('z') + b * ch.Wz.derivative('s')
        P = ch.Wz * dX - ch.Xz * dW
        Q = ch.Wz * dY - ch.Yz * dW
        S = CZS.from_dict({})
        for k in range(5):
            if T.Ah[k].is_zero():
                continue
            Ak = T.Ah[k].compose(ch.Xz, ch.Yz, ch.Wz, ctx=CZS)
            S += Ak * P**k * Q**(4 - k)
        print('   v', (a, b), 'ord_z S', ord_z_zs(S), 'max s-deg', max(m[1] for m in S.monoms()))

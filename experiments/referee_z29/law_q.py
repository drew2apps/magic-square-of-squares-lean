# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person. GOOD_PRIME.md s3.2 hand law: for q = 1 (mod 4), q || m, at
points with u, v units at q, the doc says (2 dL dU / q) = 1. Test: which products dL*dU admit a unit point with
dL*gammaL and dU*gammaU both squares in Q_q (x) Q(i)?"""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from propN_check import is_local_square, forms_at
allp = True
for q, m, n in ((13, 13*3, 7), (13, 13*2, 5), (29, 29*2, 3), (37, 37, 4), (17, 17*3, 2), (41, 41*2, 9)):
    ok_prod = set()
    for dL in range(1, q):
        for dU in range(1, q):
            for u in range(1, q):
                for v in range(1, q):
                    f = forms_at(m, n, u, v)
                    zL, zU = f[2], f[3]
                    if zL == (0, 0) or zU == (0, 0): continue
                    if is_local_square((dL*zL[0], dL*zL[1]), q) and is_local_square((dU*zU[0], dU*zU[1]), q):
                        ok_prod.add(pow(dL*dU, (q - 1)//2, q) == 1); break
                else: continue
                break
    print('q = %d (q mod 8 = %d), m = %d, n = %d: unit points exist for dL*dU with Legendre symbol %s; (2/q) = %d' % (
        q, q % 8, m, n, sorted({True: '+1', False: '-1'}[x] for x in ok_prod), 1 if pow(2, (q-1)//2, q) == 1 else -1))
    allp &= ok_prod == {True}
print('the law at unit points is (dL dU / q) = 1 in every case' if allp else 'law fails')
print('# matches' if allp else '# DIFFERS')

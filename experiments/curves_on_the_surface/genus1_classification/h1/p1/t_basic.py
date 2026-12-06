# Written by an AI model (h1), not read by a person.
# hand-computable controls for p1lib: forms like dx^2/x whose orders along each divisor are known by hand
import sys
sys.path.insert(0, '.')
from p1lib import *
ch = make_charts(1)
byname = {c.name: c for c in ch}
one = CXY.from_dict({(0, 0): 1})
zero = CXY.from_dict({})
def T(name, m, k, num, den):
    A = [zero] * (m + 1)
    A[k] = num
    return Tensor(name, m, A, den)
tests = [
  (T('dx^2/x', 2, 2, one, [(1,0,0,1)]), {'line x=0': 0, 'E(0,0)': 0, 'line at infinity': None}),
  (T('dx/x', 1, 1, one, [(1,0,0,1)]), {'line x=0': -1}),
  (T('dy^2/x', 2, 0, one, [(1,0,0,1)]), {'line x=0': -2}),
  (T('dx^2', 2, 2, one, []), {}),
  (T('dx dy/(x y)', 2, 1, one, [(1,0,0,1),(0,1,0,1)]), {}),
]
for (Tn, exp) in tests:
    res = {c.name: ord_tensor(Tn, c, margin=6)[0] for c in ch}
    print(Tn.name, res)

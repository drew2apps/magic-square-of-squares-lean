# reviewer r3: commutator form B(a,b) = 1 iff a != b lie on a common progression; rank over F2 and radical
import itertools
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def col(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) == 0
B = [[int(a != b and any(col(a, b, c) for c in CELLS if c not in (a, b))) for b in CELLS] for a in CELLS]
rows = [sum(B[a][b] << b for b in range(9)) for a in range(9)]
basis = []
for v in rows:
    for bv in basis: v = min(v, v ^ bv)
    if v: basis.append(v)
rad = [x for x in range(512) if all(bin(x & r).count('1') % 2 == 0 for r in rows)]
print("degrees (number of collinear partners):", [sum(r) for r in B])
print("rank over F2:", len(basis), "; radical:", rad, "(511 = all ones)")

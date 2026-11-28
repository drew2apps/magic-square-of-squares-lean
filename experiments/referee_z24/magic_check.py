"""Written by an AI model (z24), not read by a person.
Check that the five forms plus the four edge cells form a 3x3 magic square (so X5 maps to Auel-Singer's V in P^8),
and that the map X5 -> V is generically injective (inverse formula), hence birational onto V."""
import itertools, sympy as sp
m, n, a, b = sp.symbols('m n a b')
F0 = m**2*b**2 + n**2*a**2; F8 = n**2*b**2 + m**2*a**2
F4 = (m**2 + n**2)*(a**2 + b**2)/2
L = F4 - 2*m*n*a*b; U = F4 + 2*m*n*a*b
E = {'e1': (m*a + n*b)**2, 'e1p': (n*a - m*b)**2, 'e2': (m*a - n*b)**2, 'e2p': (n*a + m*b)**2}
cells = {'F0': F0, 'F8': F8, 'L': L, 'U': U, **E}
corners = ['F0', 'F8', 'L', 'U']; edges = list(E)
found = []
for c in itertools.permutations(corners):
    for e in itertools.permutations(edges):
        # positions: c0 e0 c1 / e1 F4 e2 / c2 e3 c3
        sq = [[cells[c[0]], cells[e[0]], cells[c[1]]], [cells[e[1]], F4, cells[e[2]]], [cells[c[2]], cells[e[3]], cells[c[3]]]]
        lines = [sq[i] for i in range(3)] + [[sq[i][j] for i in range(3)] for j in range(3)] + \
                [[sq[i][i] for i in range(3)], [sq[i][2 - i] for i in range(3)]]
        if all(sp.expand(sum(l) - 3*F4) == 0 for l in lines):
            found.append((c, e))
print('arrangements (corners, edges) giving a magic square with centre F4:', len(found))
print('example:', found[0])
# inverse: from the edge roots r1 = ma+nb, r2 = ma-nb, r3 = na+mb, r4 = na-mb (signs as on V up to a common scalar)
# m/n = (r1+r2)/(r3+r4), a/b = (r1+r2)/(r3-r4)
r1, r2, r3, r4 = m*a + n*b, m*a - n*b, n*a + m*b, n*a - m*b
print('m/n recovered:', sp.simplify((r1 + r2)/(r3 + r4) - m/n) == 0, '; a/b recovered:', sp.simplify((r1 + r2)/(r3 - r4) - a/b) == 0)
print('edge relation r1^2 - r2^2 = r3^2 - r4^2 holds identically:', sp.expand(r1**2 - r2**2 - (r3**2 - r4**2)) == 0)

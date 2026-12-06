# Written by an AI model (ms), not read by a person.
# Kill test for the candidate algebraic Brauer classes A_{g,g'} = (c, L_g/L_g') (c = 2 for g, g' among outer rows,
# outer columns, diagonals; c = -1 for middle row/col and diagonals; c = -2 for the two diagonals):
# are they constant on V(Q_p) for p = 2, 3 (the places where they can vary: at odd p != 3 of good reduction
# v_p(L_g/L_g') is even unless the point reduces to a node over p_g or p_g', which needs sqrt(c) in F_p)?
# Sample x = (E, alpha, beta) in Z, keep those where the nine cells are in one square class of Q_p, take the
# p-adic roots with random signs, evaluate L_g and the Hilbert symbols (c, L_g L_g')_p.
import random, sys, cypari2
pari = cypari2.Pari()
p = int(sys.argv[1]); N = int(sys.argv[2]); prec = 30
random.seed(int(sys.argv[3]))
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
GRID = {'col-1': [(-1,-1),(0,-1),(1,-1)], 'col0': [(-1,0),(0,0),(1,0)], 'col+1': [(-1,1),(0,1),(1,1)],
        'row-1': [(-1,-1),(-1,0),(-1,1)], 'row0': [(0,-1),(0,0),(0,1)], 'row+1': [(1,-1),(1,0),(1,1)],
        'diag': [(-1,-1),(0,0),(1,1)], 'anti': [(-1,1),(0,0),(1,-1)]}
ALG = {2: ['col-1', 'col+1', 'row-1', 'row+1', 'diag', 'anti'], -1: ['col0', 'row0', 'diag', 'anti'], -2: ['diag', 'anti']}
def issq(x):   # x nonzero integer: square in Q_p?
    return bool(pari.issquare(pari("%d + O(%d^%d)" % (x, p, prec))))
vals = {}
found = 0
for _ in range(N):
    E, a, b = (random.randint(-p**6, p**6) for _ in range(3))
    cells = {c: E + c[0]*a + c[1]*b for c in CELLS}
    if any(v == 0 for v in cells.values()): continue
    if not all(issq(cells[c] * E) for c in CELLS): continue
    found += 1
    for trial in range(4):
        z = {}
        for c in CELLS:
            r = pari.sqrt(pari("%d/%d + O(%d^%d)" % (cells[c], E, p, prec)))   # root of cell/E (E = centre scale)
            z[c] = r if random.random() < 0.5 else -r
        Lg = {g: z[cs[0]] + z[cs[2]] - 2*z[cs[1]] for g, cs in GRID.items()}
        for c0, lines in ALG.items():
            g0 = lines[0]
            for g in lines[1:]:
                f = Lg[g0] * Lg[g]
                if f == 0 or pari.valuation(f, p) > prec - 8: continue
                h = int(pari.hilbert(c0, f, p))
                vals.setdefault((c0, g0, g), set()).add(h)
print("p =", p, " points of V(Q_p) found:", found)
for k, s in sorted(vals.items(), key=str): print("  (%d, L_%s L_%s)_p takes values %s" % (k[0], k[1], k[2], sorted(s)))

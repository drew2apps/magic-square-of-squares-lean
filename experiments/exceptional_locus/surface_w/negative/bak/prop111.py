# Written with Claude (an AI model). BAK_W: re-check of Bak's Proposition 11.1 (computer-assisted in his paper):
# every squarefree n, 1 <= n < 1254, has rank E_n(Q) <= 2 (E_n: y^2 = x^3 - n^2 x), and n = 1254 has rank 3; and
# Heard's/Bak's "least squarefree n with rank >= 2 is 34".  Upper bounds: PARI ellrank (2-descent; full 2-torsion,
# so unconditional; with PARI's Cassels-Tate step); lower bounds: points found by ellrank.  For n whose bound stays > 2,
# the analytic rank (ellanalyticrank, a numerical check, not a proof) is printed.
import cypari2, time
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
t0 = time.time()
over2 = []; first_rank2 = None; rk3 = None
for n in range(1, 1255):
    if not pari.issquarefree(n): continue
    E = pari.ellinit([0, 0, 0, -n*n, 0])
    r = pari.ellrank(E, 2)
    lo, hi = int(r[0]), int(r[1])
    if lo >= 2 and first_rank2 is None: first_rank2 = n
    if n == 1254: rk3 = (lo, hi)
    elif hi > 2: over2.append((n, lo, hi, int(pari.ellanalyticrank(E)[0])))
print('least squarefree n with ellrank lower bound >= 2:', first_rank2)
print('n < 1254 with ellrank upper bound > 2 (n, lo, hi, analytic rank):', over2)
print('n = 1254: ellrank (lo, hi) =', rk3, '; time %.0f s' % (time.time() - t0))
# Bak's thirteen n whose bound before the Cassels-Tate step exceeds 2: PARI's full output and the analytic rank
for n in (205, 221, 438, 445, 582, 646, 791, 799, 901, 943, 959, 1158, 1205):
    E = pari.ellinit([0, 0, 0, -n*n, 0]); r = pari.ellrank(E)
    print(n, 'ellrank [r, R, s] =', [int(r[0]), int(r[1]), int(r[2])], 'root number', int(pari.ellrootno(E)), 'analytic rank', int(pari.ellanalyticrank(E)[0]))

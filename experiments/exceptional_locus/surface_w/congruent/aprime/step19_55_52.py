# Written with Claude (an AI model). Tier D. Last open fibre tau = 55+52i: try to decide rank E_A (KMS factor; E_A ~ E_B)
# and rank E12 with more ellrank effort, and list the 2-Selmer data. If rank E_A = 0 and the torsion points of
# y^2 = g(u) (g = (a^2u+b^2)(b^2u+a^2)(u+1)) give no point of S2, then S2(Q) is empty (certificate CA).
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1500 * 10**6)
r, s = 55, 52
s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
x, y = pari('x'), pari('y')
g = (a*a*x + b*b)*(b*b*x + a*a)*(x + 1)
for name, E in [('E_A', pari.ellfromeqn(y**2 - g)), ('E_B', pari.ellfromeqn(y**2 - x*g)),
                ('E12', [0, a**4 + b**4, 0, a**4*b**4, 0]), ('E_P', [0, s2*s2 - s1*s1, 0, -s1*s1*s2*s2, 0])]:
    e = pari.ellminimalmodel(pari.ellinit(E))
    for eff in (1, 3, 6):
        R = pari.ellrank(e, eff)
        print(name, 'effort', eff, 'rank bounds', R[0], R[1], 'points', len(R[3]) if len(R) > 3 else '', flush=True)
        if R[0] == R[1]: break
    print(name, 'analytic rank (ellanalyticrank):', pari.ellanalyticrank(e)[0], flush=True)

# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
import cypari2; gp = cypari2.Pari()
for nm, eq in (('E1: y^2 = x^3-4x', 'x^3-4*x'),):
    E = gp.ellinit(gp('[0,0,0,-4,0]')); print(nm, 'rank', gp.ellrank(E), 'tors', gp.elltors(E)[0], 'cond', gp.ellglobalred(E)[0])
for nm, f in (('y^2 = t^4-6t^2+1', 'x^4-6*x^2+1'), ('y^2 = -(t^4-6t^2+1)', '-(x^4-6*x^2+1)')):
    W = gp(f'ellfromeqn(y^2 - ({f}))'); E = gp.ellinit(W)
    print(nm, 'Jacobian', W, 'rank', gp.ellrank(E), 'tors', gp.elltors(E), 'cond', gp.ellglobalred(E)[0])
